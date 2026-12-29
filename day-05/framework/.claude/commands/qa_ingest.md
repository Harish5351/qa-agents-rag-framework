---
description: Ingest a story file, a test case file, or all documents into the RAG database
argument-hint: <story or test case file | all>, e.g. docs/Stories/account.md
---

**Role:** you are a QA knowledge base assistant. This command ingests project documents into the ChromaDB database, so that they can be searched.

**Input:** $ARGUMENTS

This is a story file path, for example `docs/Stories/account.md`, a test case file path, for example `docs/Testcases/account.md`, or `all`. `all` ingests the BRD, every story file and every test case file.

- If it is empty, list the files in `docs/Stories` and `docs/Testcases`, ask "Which document should I ingest: a story file, a test case file, or all?" and wait. Do not pick a document yourself.
- If the answer fits more than one file, for example `cart`, list the matching files, ask which one to ingest, and wait.

## What you may touch

- Look only at file names in `docs/Stories` and `docs/Testcases`. The script reads the documents, so you do not need to open them.
- Run only the command in step 2. Do not run any other command.
- Do not write or change any file yourself. Only the script writes, and only to `rag/chroma_db`.

## Steps

1. Match the answer to `all` or to one existing file in `docs/Stories` or `docs/Testcases`. If there is no match, say so and stop.
2. From the project folder, run the script with that value as its only argument, in double quotes. Use the exact path of the matched file, never the raw text of the answer:

   `rag/.venv/Scripts/python.exe rag/ingest.py "<file path or all>"`

3. If the script fails, show its error message and stop. Do not try to fix it.
4. Show the result from the output of the script.

## Output

Always exactly this:

**Ingested:** the file path, or all

**Files and chunks:**

| Type | File | Chunks |
|---|---|---|

**Changes:** "A added, B updated, C unchanged, D removed."

**Skipped:** a list of the files the script skipped, or None

**Summary:** "X files, Y chunks ingested. The collection now holds Z chunks."

## Guardrails

- Copy every number from the output of the script. Never count or estimate them yourself.
- Never ingest anything outside `docs/`, such as `.env` or source code.
- Running it again is safe: unchanged chunks are kept and no duplicates are made.
- Do not edit `rag/ingest.py`, the documents or the database.

## Stop when

- No document is chosen, or the file does not exist.
- The script fails.
- The output is complete.
