# Day 4: my own QA agents, part 1

The work was done with Claude Code on 24 December 2026. The agents are Claude Code commands that work on local Markdown files for https://www.demoblaze.com/.

## What was done

| Work | Result |
|---|---|
| User stories from the [BRD](docs/BRD.md) | 29 stories in [docs/Stories](docs/Stories) |
| Test cases for those stories | 71 test cases in [docs/Testcases](docs/Testcases) |
| Three agents of my own | `qa_analyze`, `qa_create_tc` and `qa_review_tc`, in [.claude/commands](.claude/commands) |
| Review of the Cart test cases | 3 findings, all fixed. See the [review](docs/reviews/cart.md), which describes the file before the fixes |
| Review of the Account test cases | 5 findings, not applied yet. They are in the [session export](session-export.md) |

Test case titles start with "Verify that". Each case has an ID, prerequisite, description, steps and expected result.

## The agents

To use them, open this `day-04` folder in Claude Code. They read and write only under `docs/`, run no commands, and ask before they save.

### qa_analyze

- **Use it when:** you want to know whether a story is clear enough to test.
- **Input:** a story file and a story ID, such as `/qa_analyze docs/Stories/account.md US-021`
- **Output:** a verdict (Ready, Needs clarification or Blocked), findings with quotes, missing test data and open questions
- **It must never:** write test cases or invent a requirement

### qa_create_tc

- **Use it when:** a story is ready and needs test cases.
- **Input:** a story file and a story ID, such as `/qa_create_tc docs/Stories/account.md US-021`
- **Output:** a coverage line, a table of test cases and a summary
- **It must never:** guess when a criterion is unclear, or change an existing test case. It stops and lists the gaps

### qa_review_tc

- **Use it when:** you want to check the quality of test cases and their coverage of the stories and the BRD.
- **Input:** a test case file and an optional story ID, such as `/qa_review_tc docs/Testcases/cart.md`
- **Output:** a verdict, a coverage table, findings with suggested fixes, and open questions
- **It must never:** change test cases during the review, or change the stories or the BRD. It applies fixes only when asked

## How the agents changed

| Change | Why |
|---|---|
| `qa_analyze` first wrote stories and test cases. It is now only a readiness check | One job for each agent |
| Verdict definitions added to `qa_analyze` | Without them, the verdict could differ between runs |
| `qa_create_from_brd` deleted, `qa_create_tc` kept | Both wrote test cases, in different layouts |
| `qa_create_tc` asks for exact message text only where a message is shown | It would have stopped on good stories that show no message |
| `qa_review_tc` offers to apply its suggested fixes | The findings can be fixed in the same session |

## Not finished

- **Agents not run:** the current `qa_analyze` and `qa_create_tc` have not been run. Only the first version of `qa_analyze` was used, to write stories and test cases. `qa_review_tc` was run on Account and Cart.
- **Comparison with the course tools:** not done. The agents were not run on the Day 2 story, DMHE-ST-007.
- **SpurQuality:** the agents read local files, not SpurQuality, and upload nothing.

The full session is in [session-export.md](session-export.md). Private details were removed and long results shortened.
