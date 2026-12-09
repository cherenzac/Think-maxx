# Think-maxx backlog

TT-01 is ready. The other entries are candidates. Add an ID, a primary metric, an acceptance check, and an evidence link when promoting a candidate to ready.

| Order | Experiment or feature | Check in | Decision it supports |
| --- | --- | --- | --- |
| 01 | Test-guided retry | Bug fixtures, baseline and retry runner, scorer, replay | When is a second attempt worth paying for? |
| 02 | Context selection | Full-repo, targeted-file, and targeted-file-plus-tests configs on a small fixture repo | How much context does a task actually need? |
| 03 | Tool selection | Fixed toy tasks, tool registry, and filtered-vs-full tool traces | When does a shorter tool list reduce errors and calls? |
| 04 | Stop rules | Fixed attempt cap versus stop-on-no-progress, with termination tests | When should an agent give up or ask for help? |
| 05 | Deterministic routing | One-path model baseline versus rule-first classification on synthetic support tickets | Which steps need model judgment? |
| 06 | Structured output | JSON schema, validators, bounded correction path, and invalid-output fixtures | Which output constraints reduce downstream repair? |
| 07 | OpenAI and Anthropic comparison | Two small provider adapters and a versioned, shared task manifest. Report common-tool comparisons and provider-specific features separately | How do quality, latency, and cost change under matched settings? |
| 08 | Human approval gate | Mock calendar or ticketing tool and tests asserting that an outward action waits for approval | Which decisions need a human checkpoint? |
| 09 | Context provenance | Synthetic company policy docs with version and date metadata, cited answers, and source freshness scoring | Can a reader trace the answer to the right source and revision? |
| 10 | Context compaction | Full transcript, rolling summary, and summary plus original decision records | What information gets lost as conversations grow? |
| 11 | Abstention and clarification | Ambiguous cases and a rubric for answer, ask, or defer | When does asking one question improve the result? |
| 12 | Model routing | Small-model-first versus single-model baseline with the escalation rule recorded before the run | Where does escalation buy enough quality to justify spend? |
| 13 | Eval calibration | Human-reviewed labels, deterministic checks, and comparison against model graders | Where can a grader be trusted and where is manual review needed? |
| 14 | Tool resilience | Mock timeouts and duplicate responses plus state and recovery tests | Can the agent recover without applying a state change twice? |
| 15 | Benchmark release dashboard | Versioned manifests, history charts, and per-experiment regression tests | Which outcomes hold up across releases? |

## Replenish the backlog

At the start of each week, inspect the latest results, failure clusters, open issues and review feedback, and source material approved for this project. If online retrieval is available, check current primary technical docs or release notes for changes relevant to an existing experiment. Capture the source and date for each externally inspired candidate. Offline, use saved traces and issue history.

Generate and deduplicate ideas using these questions.

- **Failure:** Which observed failure recurs? Can it become a new fixture with a crisp scoring rule?
- **Trade-off:** Which result might change if the budget, task complexity, available context, or number of tools changes? Change one variable in the next study.
- **Evidence:** Which promising result needs a rerun, a harder case, a larger sample, or a second scorer?
- **Reliability:** Which timeout, ambiguous instruction, or partial failure needs a recovery check?
- **Portfolio:** Which result would be clearer with a trace animation, a better quickstart, or a shorter decision note tied to actual evidence?
- **New capability:** Which documented feature is testable on an existing task set? Reuse the task set and baseline so the comparison remains interpretable.

Keep roughly 8–12 scoped candidates while meaningful evidence supports them. Every candidate should contain an ID, source or observation, question, baseline, single change, primary metric, expected effort and cost, dependency, and concrete deliverable. Consolidate duplicates. Park ideas that lack an observable outcome. Rank **decision value**, **strength of the proposed evaluation**, and **portfolio relevance** from 0 to 3, and **effort and cost** from 0 to 3. Sum the first three and subtract effort and cost. Break ties using the smallest experiment that resolves an open uncertainty. Replenish the queue from completed work. Every measured experiment should suggest a follow-up, a justified closeout, or a condition that would make revisiting it valuable.

