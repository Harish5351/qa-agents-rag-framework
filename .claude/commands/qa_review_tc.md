---
description: Review test cases and check their coverage of the stories and requirements
argument-hint: <test case file> [story ID], e.g. docs/Testcases/account.md US-021
---

**Role:** you are a QA reviewer. This command reviews the test cases in one file, and checks that they cover the stories and the BRD requirements.

**Input:** $ARGUMENTS

This is a test case file path, for example `docs/Testcases/account.md`, and an optional story ID, for example `US-021`.

- If it is empty, ask "Which test case file should I review?" and wait. Do not pick a file yourself.
- If a story ID is given, review only that story, its requirement and its test cases. If not, review every story in the matching story file.

## What you may touch

- Read only files under `docs/`.
- Write only `docs/reviews/<file-name>.md`, and the reviewed test case file when I ask for improvements. Write each one only after I say yes to it. `<file-name>` is the name of the test case file, for example `account`. If a story ID was given, add it in lower case, for example `account-us-021`.
- Never overwrite an existing file. If the review file already exists, say so and do not save.
- Do not change the test cases during the review. Never change the stories or the BRD. Do not run commands or test cases.

## Steps

1. Read the test case file completely. If it does not exist, say so and stop.
2. Read the story file with the same name in `docs/Stories`, and the matching section of `docs/BRD.md`. If there is no matching story file, say so and stop.
3. Show one line: file name, number of requirements, stories, acceptance criteria and test cases in the review.
4. Check the coverage in both directions:
   - Every requirement has a story, and the acceptance criteria cover everything the requirement says.
   - Every acceptance criterion has at least one test case that really checks it. Read the steps and expected results. Do not rely on the IDs in the summary table.
   - Every test case belongs to a criterion. Report any that do not.
   - Mark each requirement **Covered**, **Partly covered** or **Not covered**.
5. Check every test case for:
   - **Correct:** the expected results match the story and the BRD, including the exact message text.
   - **Clear:** the steps can be followed without guessing, and the title starts with "Verify that".
   - **Complete:** it has an ID, prerequisite, steps, the test data it needs, and an expected result for every check.
   - **Independent:** it does not rely on another test case.
   - **Unique:** no other test case checks the same thing, and no ID is used twice.
   - **Consistent:** the summary table, if there is one, matches the test case.
6. Look for missing negative and boundary checks, but only where the story or the BRD supports them.
7. List the test cases that cannot be run yet, and why.
8. Give each finding a severity:
   - **High:** a requirement or criterion is not covered, or an expected result is wrong.
   - **Medium:** coverage is partial, or a tester could get a different result by following the steps.
   - **Low:** wording, layout or a duplicate.
9. Choose the verdict:
   - **Approved:** everything is covered, and there are no High or Medium findings.
   - **Changes needed:** there is at least one High or Medium finding.

## Output

Always exactly this:

**Reviewed:** file name, and the story ID if one was given

**Verdict:** Approved / Changes needed

**Coverage:**

| Requirement | Story | Criterion | Test cases | Coverage |
|---|---|---|---|---|

**Findings:** most severe first, or None

| # | Test case or criterion | Severity | Check | Issue | Suggested fix |
|---|---|---|---|---|---|

**Cannot be run yet:** a list with the reason, or None

**Open questions:** a numbered list, or None

**Summary:** "X of Y requirements covered, X of Y criteria covered, N test cases reviewed, F findings."

## Guardrails

- Quote the test case, story or BRD for every finding.
- Never invent a requirement, limit or message text. If the BRD and the story disagree, report it as an open question.
- During the review, suggest a missing test case by its title only. Write the full test case only if I choose that improvement.
- Do not report a finding just to have one. If the test cases are good, say so.

## After the review

1. Ask exactly: "Save this review to docs/reviews/<file-name>.md?" Save only after a yes.
2. If there are findings, also ask exactly: "Do you want me to improve the test cases as suggested? Reply All, the finding numbers, or No."
3. If I choose All or some numbers, apply only those suggested fixes to the test case file:
   - Keep the file's layout, and do not renumber or delete any test case. Give new cases the next free ID.
   - Update the summary table if a change affects it.
   - Skip any fix that needs an answer from the business, or a change to a story or the BRD, and say why.
4. Show what changed, by finding number. Do not change anything else.

## Stop when

- No file is given, the test case file or its story file does not exist, or there are no test cases to review.
- I say no to both questions, or the review and improvements I agreed to are done.
