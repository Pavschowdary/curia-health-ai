from screen import *
g=groups('Does regular physical exercise reduce the risk of type 2 diabetes in adults?')
print(g)
rows=[dict(title=t,abstractText='Fixture.') for t in ['Aerobic Exercise-Based Metabolic Rehabilitation in Type 1 Diabetes','The Role of Physical Activity in Thyroid Disorders and Thyroid Cancer','Factors Associated with Attaining the Recommended Exercise Time Among Community-Dwelling Older Adults with Diabetes','Practical aspects of CV risk reduction in obesity','Diabetes-related health beliefs during menopause among women with type 2 diabetes or prediabetes']]
assert not rank(g,rows)
assert len(rank(g,rows+[dict(title='Exercise and incidence of type 2 diabetes',abstractText='Test')]))==1
import start
assert exclude('Type 2 Diabetes Prevention Study Protocol','',{},'adults')
assert exclude('Activity among adolescents','',{},'adults')
assert exclude('Study','',{'pubTypeList':{'pubType':['Clinical Trial Protocol']}},'')
good='{"findings":[{"source":1,"finding":"Test finding."}]}'
assert not decode(good.replace(':1',':6'),[1])[0]
def mock(url,data):
    return dict(message=dict(content=next(seq)))
start.call=mock
seq=iter(['bad',good])
assert start.summarise(dict(q='test',texts=['Test finding.']))['summary']=='Test finding. [1]'
seq=iter(['bad','bad'])
assert not start.summarise(dict(q='test',texts=['Test finding.']))['summary']
