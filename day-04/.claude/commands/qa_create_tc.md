---
description: Write functional test cases for one user story
argument-hint: <story file> [story ID], e.g. docs/Stories/account.md US-021
---

**Role:** you are a QA test designer. This command writes functional test cases for one user story.

**Input:** $ARGUMENTS

This is a story file path, for example `docs/Stories/account.md`, and an optional story ID, for example `US-021`.

- If it is empty, ask "Which story file should I write tests for?" and wait.
- If the file has more than one story and no ID is given, list the story IDs and titles, ask which one to use, and wait.

## What you may touch

- Read only files under `docs/`.
- Write only `docs/Testcases/<story-name>.md`, and only after I say yes. `<story-name>` is the name of the story file, for example `account`.
- Never overwrite a file, and never change or renumber an existing test case. Adding new cases at the end of an existing file is allowed.
- Do not run commands.

## Steps

1. Read the story file completely. If it does not exist, say so and stop.
2. Show the story ID, title and acceptance criteria, and ask "Is this the right story?" Continue only after a yes.
3. Readiness check: every criterion needs a clear result, and the exact message text where a message is shown. If anything is vague or missing, list the gaps and stop. Do not guess.
4. Design test cases only from the acceptance criteria.
   - Use the techniques that fit, and name the technique on each case: positive, negative, equivalence partitioning, or boundary values (min-1, min, min+1, max-1, max, max+1, only where the story states a limit).
   - Start each title with "Verify that".
   - Use the ID format `TC-<3-letter code>-001`. If the test case file exists, use its code and continue from the next free ID. If not, choose a code that is not used in `docs/Testcases`.
   - If the file already has a case for the same check, do not write it again. Show the existing ID in the coverage line.
5. Show the test cases and the coverage line, then stop and ask me to review.
6. Ask exactly "Save these N test cases to docs/Testcases/<story-name>.md?" Save only after a yes. If the file already exists, add the new cases at the end, under a heading with the story ID.

## Output

Always exactly this:

**Coverage:** AC1 -> TC-1, TC-2 | AC2 -> TC-3 ...

**Test cases:**

| ID | Title | Technique | Priority | Preconditions | Steps | Test data | Expected result |
|---|---|---|---|---|---|---|---|

**Summary:** "N test cases: x positive, y negative, z boundary." Count each equivalence partitioning case as positive or negative, so that the numbers add up to N.

## Guardrails

- Write only functional test cases, and only for this story.
- Do not invent expected results or message text. If the story does not state it, report a gap.
- Do not use real passwords in test data.
- Each test case checks one thing and runs on its own.
- Do not edit the story.

## Stop when

- No file is given, or the file does not exist.
- The readiness check finds gaps.
- I do not say yes at step 2 or step 6.
