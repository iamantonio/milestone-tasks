# Effort shadow mode benchmark

**Automatic effort selection remains disabled.** The [current rules](../README.md#role-routing-optional) suggest effort separately for implementations and reviews. In this replay, those choices took 12.5% less aggregate time than the previous predictions and recovered the same 27 historical review findings. A fixed pairing of Medium for implementation and Extra High for review recovered one more finding in less time.

## Results from December 26, 2026

Each row selects from the same recorded attempts. Implementation scores count tasks that passed every required check within the deadline. Review scores count previously documented issues that the reviewer identified. Time is the sum of individual process durations across the selected attempts. Concurrent execution makes this different from elapsed time.

| Effort choice | Implementations passed | Historical findings recovered | Summed minutes |
| --- | ---: | ---: | ---: |
| Previous predictions | 9/14 | 27/43 | 112.9 |
| Current predictions | 10/14 | 27/43 | 98.8 |
| High for both roles | 10/14 | 24/43 | 89.4 |
| Medium implementation, High review | 10/14 | 24/43 | 62.6 |
| Medium implementation, Extra High review | 10/14 | 28/43 | 78.6 |
| Extra High for both roles | 9/14 | 28/43 | 119.7 |

One Extra High implementation timed out at 600 seconds. Its saved code passed the independent checks. Counting that code as a success would bring every row to 10/14. The entire difference in implementation scores came from the timeout.

## What the predictions changed

| Work | Previous choices | Current choices |
| --- | --- | --- |
| 14 implementations | 7 High, 7 Extra High | 5 Medium, 9 High |
| 16 reviews | 5 High, 10 Extra High, 1 Max | 5 High, 11 Extra High |

The current rule chose Medium on five implementations. Three passed. The other two also failed at High and Extra High. Every reassignment of the same Medium and High counts within each task set gave the same implementation score. The replay provides little evidence that the model identified which individual tasks benefited from more reasoning.

On this repository's workflow tasks, the current choices passed 4 of 7 implementations and recovered 7 of 13 findings. On the more complex coding tasks, they passed 6 of 7 implementations and recovered 20 of 30 findings. Compared with fixed High, the three additional findings all came from the coding reviews.

## How the comparison worked

- Two sets each contained seven implementation tasks and eight original patches for independent review. The second set covered reporting, storage, worker concurrency and C++ motion checks. Six of its seven builds were scoped repairs. All 141 selected regression tests passed on the historical fixes, and every corresponding starting snapshot failed at least one check.
- Fresh GPT-6.3 Astra sessions in Codex CLI 0.180.0 ran each implementation at Medium, High and Extra High, and each review at High and Extra High. The 74 primary attempts and 10 stability repeats used isolated snapshots. A separate Max review supplied the earlier policy's one unmatched prediction.
- The 30 new predictions were recorded before the measured runs. They never controlled a launch. After scoring, each old and new prediction was matched to the fresh attempt for the same task, role and effort. The table excludes prediction time and stability repeats.
- A single grader matched reviews to a fixed list of historical findings with effort labels hidden for the 84 main and repeat attempts. The supplemental Max level was known. Additional findings were not graded for accuracy. Some reviewers could only perform static and in-memory checks in the read-only environment.

## Limits

These tasks helped shape the rules. Performance on new work remains unknown. Reviewers assessed the original historical patches separately from the new implementations, so this experiment does not measure a full fix and approval cycle. The replay used the earlier review prompts, so it cannot tell us how the revised [review prompt template](../skills/milestone-tasks/assets/review-prompt-template.md) affects results. Raw session traces and private project snapshots are excluded from this repository.
