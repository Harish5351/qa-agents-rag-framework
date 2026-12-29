# Day 5: my own RAG and automation agents

The work was done with Claude Code on 28 December 2026. It uses the stories and test cases from [Day 4](../day-04/README.md).

## What was done

| Work | Result |
|---|---|
| RAG with ChromaDB | [ingest.py](framework/rag/ingest.py) stores the BRD, stories and test cases. [ask.py](framework/rag/ask.py) searches them |
| Two RAG agents | `qa_ingest` and `qa_ask` |
| UI test framework in Python, with Playwright and Behave | 68 of the 71 test cases are automated |
| Two automation agents | `qa_explore` and `qa_automate` |

Everything is in [framework](framework/README.md). It has its own copy of `docs`, because the RAG and the agents read from there.

## The RAG

| Part | How it works |
|---|---|
| Chunks | Each story, test case and requirement is its own chunk, or several if it is over 256 tokens |
| Metadata | Source file, document type, section, item ID and related IDs |
| Embeddings | ChromaDB's built-in model, on this computer. No API key is needed |
| Changes | Running it again adds no duplicates. It updates changed text and removes deleted text |

It holds 172 chunks from 13 files. The documents in `docs/reviews` are skipped.

| Question | Answer from `qa_ask` or closest match | Distance |
|---|---|---|
| What alert is shown for a wrong password? | "Wrong password.", from TC-ACC-008 and US-023 | 0.4986 and 0.5463 |
| Which payment gateway does the store use? | Only the search was run. The closest match does not answer it | 0.6242 |

A distance limit cannot decide what is relevant, because useful and useless matches can score about the same. `qa_ask` therefore judges the text, and replies "Not in RAG" when nothing fits.

### Set up

Run these in `day-05/framework`, with Python 3.13:

```powershell
py -3.13 -m venv rag\.venv
rag\.venv\Scripts\python -m pip install chromadb==1.5.9 "tokenizers<1"
rag\.venv\Scripts\python rag\ingest.py all
rag\.venv\Scripts\python rag\ask.py "What alert is shown for a wrong password?"
```

The database is not committed, so ingest first. The test framework has a separate setup in its [README](framework/README.md).

## The agents

To use them, open `day-05/framework` in Claude Code. They are in [.claude/commands](framework/.claude/commands).

| Agent | What it does | Tried on |
|---|---|---|
| `qa_ingest` | Ingests one file or all documents | All documents, and the Account stories |
| `qa_ask` | Answers from the RAG only, with sources | The wrong password question |
| `qa_explore` | Finds a selector for each element on the live site and checks that it matches exactly one | TC-CHK-002, stopped before the order was submitted. Nothing new to save |
| `qa_automate` | Writes the scenario for one test case in the style of the framework, and runs only the type check | TC-CHK-002. It stopped correctly, because the test case was already automated |

`qa_explore` needs the Playwright MCP server. `qa_automate` has not written a new scenario yet.

## Test results

Last full run, on 28 December 2026 in Chromium:

| Behaviour | Passed | Failed |
|---|---|---|
| Observed on the site | 59 | 0 |
| Assumed, not confirmed by the business | 3 | 15 |
| **Total: 77 scenarios** | **62** | **15** |

The failures show where the site differs from the assumed behaviour. The business has to decide which are defects:

| Test cases | What the site does |
|---|---|
| TC-CHK-009 | Shows the wrong month in the order date |
| TC-CHK-010 to 014 | Accepts an order with an empty cart, an invalid card number, an impossible or past expiry date, or a name made only of spaces |
| TC-CON-002, 003 | Accepts an empty message and an invalid email |
| TC-HOM-009 to 011 | Paging shows the wrong products and ignores the category |
| TC-PRD-003, 004 | Shows no message for an unknown product, and lets it be added to the cart |

After this run, the folders were moved out of `src` and the return types were removed. Since then, the type check passes and TC-CHK-002 passes, but the full suite has not been run again.

Three test cases are not automated: TC-ACC-015 and 016 need a password rule from the business, and TC-CON-004 needs the store owner.

## What was changed along the way

| Change | Why |
|---|---|
| Python 3.13 instead of 3.15 | `onnxruntime`, which ChromaDB needs, has no version for Python 3.15 |
| `ingest.py` accepts one file or `all` | `qa_ingest` needs to pass on the chosen document |
| Folders moved out of `src` | Simpler, and Behave finds the steps by itself |
| Return types removed from functions | Simpler code. The type check now catches less |

## Not finished

- **MCP server:** the RAG runs as scripts and commands. It is not wrapped in an MCP server.
- **Agents:** `qa_recommend_for_automation`, `qa_execute` and `qa_automation_review` are not written.
- **Comparison:** the answers were not compared with the course `qa_ask`.
- **Change log:** there is no log of where the agents drifted. The table above lists only the main changes.

The full session is in [session-export.md](session-export.md). Private details were removed and long results shortened.
