# Think-maxx portfolio

The first three projects establish the studio: an eval, a debugging tool, and an interactive research explainer. Each remaining project becomes ready when its baseline and first test cases are specified.

| Project | Browser interaction | Metric | First build |
| --- | --- | --- | --- |
| TT-01 · Retry Lab | Replay a failing coding task, add one test-guided retry, and see which cases improve. | Cost per additional task solved | Start with five synthetic JS fixtures and a clearly labeled replay. Compare the same first patch with and without one retry. |
| TT-02 · Run Inspector | Step through tool calls, compare two runs, and find where an agent failed or duplicated work. | Time to locate a seeded failure | Use synthetic event traces with one duplicate call and one timeout. Offer timeline and structured result views. |
| TT-03 · Paper to Practice | Swipe through a paper’s claim, evidence, and limits, then run a tiny original example. | Claims linked to source evidence | Start with three papers and one runnable example. Each card links to its paper and relevant section. |
| TT-04 · Model Budget Studio | Move the spending limit and see which mix of models meets your quality and latency targets. | Cost per successful task | Compare a fixed-model baseline with one routing policy on the same synthetic tasks. Label replay, simulation, and measured inputs. |
| TT-05 · Schema Workbench | Edit a structured output, inspect validation errors, and compare one bounded repair with a plain retry. | Valid outputs per 100 attempts | Use local JSON fixtures and a deterministic validator. Include malformed and valid cases. |
| TT-06 · Fund Thesis Explorer | Filter public fund theses and see the evidence behind a short list for a synthetic startup. | Share of matches with verified evidence | Use a small manually verified sample from official fund pages. Record source dates. Use the supplied public sheet as a discovery reference if permitted. |
| TT-07 · Context Diff | Remove a decision from an agent's context and see which answers change and which cite stale evidence. | Correct answers with current citations | Use synthetic decision records and compare full history, summary, and summary plus source context. |
| TT-08 · Parallel Tool Replay | Toggle sequential and parallel mock tool calls and see where ordering or retries break the result. | Correct completions and duplicate actions | Keep the tools local and synthetic. Visualize dependencies, timeouts, and duplicate responses. |

## References

- [InstaXiv](https://instaxiv.com/) illustrates concise, swipeable paper explanations. Use the interaction pattern with an original visual design and runnable examples.
- [Shai Goldman's public fund spreadsheet](https://docs.google.com/spreadsheets/d/1ebGZ6-ivf_3woBGC4Kz_3217DhjGsefoRu_5iP3nuFQ/edit?gid=0#gid=0) is a discovery reference. Verify individual claims against official fund pages before publishing them.
- User-supplied references pending verification: [Callum Hyman](https://x.com/callumhyman24/status/2118222312604623031), [Stanley](https://x.com/stanleybystan/status/2128192595906244653), [Hiten Shah](https://x.com/hnshah/status/2129341438966280648), and [Claude artifact](https://claude.ai/artifact/2V76LpBDUFRMceheXYzBNF). Preserve the links until their contents are available.
