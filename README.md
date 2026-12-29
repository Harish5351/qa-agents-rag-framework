# UI tests for Product Store

Automated browser tests for [Product Store](https://www.demoblaze.com/), written in Python with Playwright and Behave. Behave runs Cucumber-style `.feature` files; Cucumber itself has no official Python version.

The scenarios come from the test cases in `docs/Testcases`, and each one has the ID of its test case as a tag.

## Prerequisites

- Windows, macOS or Linux with Python 3.13
- Internet access, because the tests run against the live site
- Node.js 22.18 or later, only for the Allure report

## Install

```powershell
py -3.13 -m venv .venv
.venv\Scripts\python -m pip install -r requirements.txt
.venv\Scripts\python -m playwright install chromium
```

`rag\.venv` is a separate environment for the document search. Do not use it for the tests.

## Set up .env

```powershell
Copy-Item .env.example .env
```

| Setting | Meaning |
|---|---|
| `BASE_URL` | Address of the site |
| `BROWSER` | `chromium`, `firefox` or `webkit` (install the browser first) |
| `HEADLESS` | `false` shows the browser |
| `OPEN_REPORT` | Optional. `true` opens the Allure report after a run that does not use `run_tests.py` |
| `TIMEOUT` | Longest wait for one action or check, in milliseconds |
| `VIEWPORT_WIDTH`, `VIEWPORT_HEIGHT` | Size of the page |
| `RETRY_COUNT` | Extra attempts for a failed scenario |
| `TEST_USER` | Start of every test username. A unique suffix is added. Use upper and lower case letters |
| `TEST_PASSWORD` | Password for the test accounts. Never use a real one |

## Run

| What | Command |
|---|---|
| Everything | `.venv\Scripts\python run_tests.py` |
| Smoke tests | `.venv\Scripts\python run_tests.py smoke` |
| Regression or negative tests | `.venv\Scripts\python run_tests.py regression` (or `negative`) |
| One test case | `.venv\Scripts\python run_tests.py --tags "@TC-CRT-001"` |
| One module | `.venv\Scripts\python run_tests.py --feature cart` |
| One test case, then open its Allure report | `.venv\Scripts\python run_tests.py --feature checkout --tags "@TC-CHK-002" --report` |
| Only confirmed behaviour | `.venv\Scripts\python run_tests.py --tags "not @assumed"` |
| Type check | `.venv\Scripts\python -m mypy` |

`--report` works with every `run_tests.py` command. It builds the Allure report and opens it in the browser. The first time, it downloads Allure.

To watch the browser, run `$env:HEADLESS="false"` in the same terminal first.

To run a scenario from its feature file, install the VS Code extension Behave VSC (`jimasp.behave-vsc`, pre-release) and click the run icon. `.vscode/settings.json` makes these runs show the browser and open the Allure report.

Three features run at the same time. Change that with `--workers`, but keep it low, because the site is a shared public demo.

## Results

- `reports/cucumber-report.html`: every scenario, with the error, page address, last alert and screenshot of each failure
- `reports/cucumber-report.json`: the same results as data
- `reports/parts`: the console output of each feature
- `reports/allure-results`: the Allure results, in a new folder for each run
- `reports/allure-report/index.html`: the Allure report of the last run that opened one, as one file that you can share. A failed step has the page address, last alert and screenshot

### Tags

| Tag | Meaning |
|---|---|
| `@TC-...` | ID of the test case |
| `@smoke`, `@regression` | Critical paths, and everything else |
| `@negative` | Checks that something is refused |
| `@assumed` | Expected behaviour that the business has not confirmed (see `docs/BRD.md`). A failure needs a decision, and may not be a defect |
| `@wip` | Work in progress. Never run by `run_tests.py` |

### Test cases that are not automated

| Test case | Reason |
|---|---|
| TC-ACC-015, TC-ACC-016 | The business has not defined the password standard |
| TC-CON-004 | Only the store owner can look up received messages |

Every run creates new accounts on the public demo site, and they cannot be deleted. Use only made-up details.

## Folder structure

```
features/                 one .feature file per module
steps/                    step definitions, one file per module
pages/                    page objects, one class per page
locators/                 selectors only, one file per page
support/                  settings, World, scenario context, site addresses, report
utils/                    readers for test data and locators, credentials, logger
testdata/                 one JSON file per module, keyed by scenario title
environment.py            Before / After hooks, loaded by Behave
run_tests.py              runs the features in parallel and writes the reports
day-04/                   Day 4 submission: stories, test cases and three QA agents
day-05/                   Day 5 submission: RAG, test framework and automation agents
```

A feature file calls steps, steps call page objects, and page objects read selectors through `utils/locator_reader.py`.

## Add a new feature

1. **Feature:** add `features/<module>.feature`. Give each scenario its `@TC-...` tag and `@smoke` or `@regression`.
2. **Test data:** add `testdata/<module>.json`. Each key is the exact scenario title.
3. **Locators:** add `locators/<page>_locators.py`, and register it in `utils/locator_reader.py`.
4. **Page object:** add `pages/<page>_page.py` with a class that extends `BasePage`, and create it in `support/world.py`.
5. **Steps:** search `steps` for a step you can reuse. Add new ones to `steps/<module>_steps.py`.
6. **Check:** run the type check and the new scenario.
