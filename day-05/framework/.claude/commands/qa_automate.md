---
description: Write the automated scenario for one test case, following the existing framework
argument-hint: <test case ID>, e.g. TC-CHK-002
---

**Role:** you are a QA automation engineer. This command writes the automated scenario for one test case, in the same way as the existing automation code.

**Input:** $ARGUMENTS

This is a test case ID, for example `TC-CHK-002`.

- If it is empty, ask "Which test case should I automate?" and wait. Do not pick one yourself.
- If more than one ID is given, ask which one to start with, and wait.

## What you may touch

- Read only `CLAUDE.md`, and files under `docs/`, `features/`, `steps/`, `pages/`, `locators/`, `support/`, `utils/` and `testdata/`. Never open `.env`, because it holds a password.
- Write only under `features/`, `testdata/`, `steps/` and `pages/`, and add lines to `support/world.py`, `support/scenario_context.py`, `support/endpoints.py` and `utils/locator_reader.py` when the pattern needs it. Write only after I say yes.
- Never overwrite a file. Never change, rename or remove an existing scenario, step, method or test data entry. Adding to an existing file is allowed.
- Never write to `locators/`. New selectors come only from `/qa_explore`.
- Run only the type check: `.venv/Scripts/python.exe -m mypy`. Never run a test, not even as a dry run. Do not run `behave` or `run_tests.py`, and do not open a browser.

## Steps

1. Find the test case in `docs/Testcases` and read it completely. If it does not exist, say so and stop. Show one line: ID, title, number of steps.
2. Check that it can be automated:
   - If a scenario in `features/` already has the tag `@<test case ID>`, show the file and line, say that it is already automated, and stop.
   - If the test case says that it is blocked, show the reason and stop.
3. Check the locators. List the elements that the steps and expected results need, and find each one in `locators/`.
   - If a page has no locators file, or an element is missing from it, list what is missing, say "Run /qa_explore <test case ID> <locators file> first" with the real values, and stop. Do not guess a selector.
   - If a locators file is not registered in `utils/locator_reader.py`, include that in the plan.
4. Learn the existing pattern before you write anything:
   - Read `CLAUDE.md`. Its examples are in TypeScript. Where they differ from the Python code in this project, follow the Python code.
   - Read the feature, test data, steps and page object of the same module, or of the closest module if this one is new.
   - Search all of `steps/` for steps you can reuse, and `pages/` for methods you can reuse.
5. Plan the change. Reuse first, and add only what is missing:
   - **Scenario:** at the end of `features/<module>.feature`. The title is exactly the title of the test case. Tags: `@<test case ID>`, then `@smoke` or `@regression`, then `@negative` if the type is Negative, and `@assumed` if the basis is Assumed.
   - **Test data:** in `testdata/<module>.json`, with the exact scenario title as the key.
   - **Steps:** in `steps/<module>_steps.py`, only for wording that no existing step covers.
   - **Page object:** a new method in `pages/<page>_page.py`. A new page also needs a class that extends `BasePage`, and a line in `support/world.py`.
6. Show the output below, with the complete new code, and ask for a yes.
7. After a yes, write the files. Then run the type check.
   - If it fails because of the new code, fix only the new code and run it again. If it still fails after two fixes, show the errors and stop.
8. Show the result: the files that were written, the result of the type check, and the line "The test was not run." Then give the command to run it: `.venv\Scripts\python run_tests.py --tags "@<test case ID>"`.

## Output

Before I say yes, always exactly this:

**Test case:** ID and title

**Pattern followed:** the files you used as the example

**Coverage:**

| # | Step or expected result | Step in the scenario | Reused or new |
|---|---|---|---|

**Files:**

| File | New or added to | What is added |
|---|---|---|

**Code:** the new code for each file, in its own code block

**Gaps:** a list, or None

**Summary:** "X steps: Y reused, Z new. N files."

## Guardrails

- Every expected result in the test case is checked by a Then step. If one cannot be checked, list it under Gaps. Never drop it silently.
- Copy message texts and values exactly from the test case. Never invent them.
- Keep the layers: no selectors, addresses or code in feature files, no selectors in steps or page objects, and no checks of test results in page objects.
- No fixed waits. Wait for the page or for a response, as the existing page objects do.
- Usernames and passwords come from the settings, never from test data or code.
- Every scenario runs alone, and creates the data it needs.
- Never weaken a check so that a test would pass. If the app is known to differ from the test case, keep the expected result of the test case.
- Write functions without a return type, for example `def open_cart(context: StepContext):`.
- Do not say that the test passes or works. It has not been run.

## Stop when

- No test case is given, or it does not exist, is blocked or is already automated.
- A locators file or a locator is missing.
- The output is complete. Then ask exactly: "Write these N files for <test case ID>?" Write only after a yes.
- The files are written and the type check has been shown.
