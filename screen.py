import re,json
def groups(q):
    patterns=[(r'\b(type[ -]?2 diabetes|t2d[m]?)\b',['type 2 diabetes','T2DM','T2D']),(r'\b(exercise|physical activity|physical exercise)\b',['exercise','physical activity']),(r'\b(prevent\w*|risk|incidence|onset)\b',['prevention','prevent','risk','incidence','incident','onset','developing'])]
    terms=[]
    for pattern,options in patterns:
        if re.search(pattern,q,re.I):
            terms.append(options)
            q=re.sub(pattern,' ',q,flags=re.I)
    stop='the and for are does can will how what which with from this that regular reduce reduces reducing adults adult among effect effects improve improves impact compared lower prevent'.split()
    return terms+[[w] for w in dict.fromkeys(re.findall(r'\b\w{3,}\b',q.lower())) if w not in stop][:6]
def query(g):
    if not g: raise ValueError()
    return ' AND '.join('('+' OR '.join('TITLE_ABS:"'+w+'"' for w in group)+')' for group in g)+' AND HAS_ABSTRACT:Y'
def rank(g,rows,q=""):
    def hits(t):
        return sum(any(re.search(r'\b'+re.escape(w)+r's?\b',t,re.I) for w in group) for group in g)
    found={}
    for r in rows:
        t=r.get('title') or ''
        a=r.get('abstractText') or ''
        if exclude(t,a,r,q):continue
        if not g or not a or hits(t+' '+a)!=len(g): continue
        if 'T2DM' in g[0] and len(g)>2 and 'prevention' in g[2]:
            if not re.search(r'(?i)\b(incident|incidence|prevention|preventing|onset|developing|risk of (?:developing )?)(?:\W+\w+){0,4}\W+(?:type[ -]?2 diabetes|t2dm?)\b|\b(?:type[ -]?2 diabetes|t2dm?) (?:incidence|risk|prevention|onset)\b',t+' '+a+' '): continue
        found.setdefault((r.get('doi') or t).lower(),(hits(t),r))
    return [r for _,r in sorted(found.values(),key=lambda x:-x[0])][:5]
def exclude(t,a,r,q):
    types=' '.join((r.get('pubTypeList') or {}).get('pubType',[]))
    if re.search(r'\bprotocols?\b|retracted publication',t+' '+types,re.I):return True
    if re.search(r'\bthis (study |trial )?protocol\b',a,re.I):return True
    youth=r'\b(adolescents?|children|teens?|youth|pediatric|paediatric|infants?)\b'
    if re.search(r'\badults?\b',q,re.I) and not re.search(youth,q,re.I):
        return bool(re.search(youth,t,re.I) or (re.search(youth,a,re.I) and not re.search(r'\badults?\b',a,re.I)))
    return False

def decode(raw,ids):
    try: obj=json.loads(raw)
    except ValueError: return '', 'Invalid JSON from Ollama.'
    items=obj.get('findings') if isinstance(obj,dict) else None
    if not isinstance(items,list) or len(items)>5:return '', 'Expected a findings list of up to five items.'
    if not items:return '', 'Model found no direct evidence.'
    lines=[]
    for item in items:
        if not isinstance(item,dict):return '', 'Invalid finding format.'
        i=item.get('source')
        if type(i)!=int or i not in ids:return '', 'Missing or unknown source number.'
        s=item.get('finding')
        if not isinstance(s,str) or not s.strip().endswith(('.','!','?')) or len(s)>550:return '', 'Incomplete or oversized finding.'
        if re.search(r'[\[\]\n]|\(\d+(?:, *\d+)*\)|NCT\d+|trial registration',s,re.I):return '', 'Embedded citation or registration text.'
        lines.append(f'{s.strip()} [{i}]')
    return '\n'.join(lines),''
