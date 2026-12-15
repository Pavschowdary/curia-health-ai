# Curia Health · Evidence review

**Research prototype | Python · JavaScript · Europe PMC · Ollama**

This browser app helps a reviewer inspect how closely published abstracts answer a research question. It screens up to 30 Europe PMC records, displays up to five matches and links each result to its original record.

**V4** asks Llama 3.2 to draft findings with numbered citations. The app checks the response format and source numbers. A reviewer must still check whether each cited study supports the claim.

> For research demonstrations only. Do not enter patient details or use the output to make clinical decisions. Search terms leave the device and go to Europe PMC. Model requests go to local Ollama.

## Interface walkthrough

**1. Enter a question**  
The search form starts with an example question about exercise and diabetes prevention.

![V4 search form with the research question and Europe PMC search button](docs/search.png)

**2. Compare studies**  
The offline example uses two fictional walking and sleep studies. The excerpts come from the demo abstracts. No AI summary has been generated in this screenshot.

![Two fictional studies compared by study design and population](docs/comparison.png)

**3. Check a source**  
Expand the abstract to see why a missing comparison group matters before marking a claim as supported.

![Fictional walking diary abstract expanded with the reference check pending](docs/source.png)

## Run locally

Use Python 3.10 or later and [Ollama](https://ollama.com/download). The Python server uses only standard library modules. Open a terminal in the folder containing `start.py`.

```powershell
ollama pull llama3.2:3b
python start.py
```

Open [the local app](http://127.0.0.1:8765) if the browser does not launch. Keep the terminal open. Press Ctrl+C to stop the server.

1. Select **Try offline example** to inspect the workflow with fictional studies. Local AI still requires Ollama.
2. For a live search, ask *Does regular physical exercise reduce the risk of type 2 diabetes in adults?* Select **Search Europe PMC**.
3. Select **Generate AI summary**. Compare each result with **Read abstract** and the original publication.
4. Record your judgement and use **Print / Save PDF** before starting a new search. Notes are temporary.

## Architecture

```mermaid
flowchart TD
    A[Browser] -->|Question| B[Python server]
    B -->|Keywords| C[Europe PMC]
    C -->|Up to 30 records| D[Python screening rules]
    D -->|Up to five abstracts| A
    A -->|Review request via Python| E[Local Ollama]
    E --> F{Valid response?}
    F -->|Yes| G[Reviewer checks sources]
    F -->|No| H[Show review warning]
    H --> G
    G --> I[Notes and PDF]
```

## What testing revealed

In one live V3 search, two of five displayed studies were protocols. V4 added protocol and population filters. The next run returned five topic-related papers and no obvious protocols. Two papers focused on activity timing, which is a different comparison from regular exercise versus inactivity.

The V4 model returned an empty findings list on both the live question and the fictional demo. An empty list describes the model response. It cannot establish that relevant evidence is absent.

## Version history

| Version | Design change |
| --- | --- |
| V1 | Browser search, abstract excerpts and reviewer notes |
| V2 | Local model integration |
| V3 | Keyword screening and citation format checks |
| V4 | Protocol filters, study comparison and structured findings |
| V5 (separate build) | Select source sentences and label direct or related evidence |

## Tests and limitations

Run `python test.py` from the project directory. The V4 tests use fixtures for topic filtering, exclusions, citation bounds and mocked response retries. They do not contact live services or measure clinical accuracy.

- Ranking uses keyword matches. It can miss synonyms and retrieve studies with different outcomes.
- Only the first 3,600 characters per abstract reach the V4 model. Study design and age labels are hints.
- The next evaluation should compare results against independently reviewed examples, recording missed studies, unsupported claims and empty responses.

## Code guide

| File | Responsibility |
| --- | --- |
| Curia.html | Search, comparison table, notes and printing |
| start.py | Local HTTP server and external service requests |
| screen.py | Query construction, exclusions and ranking |
| test.py | Repeatable checks with synthetic inputs |
