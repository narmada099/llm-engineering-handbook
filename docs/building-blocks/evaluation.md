# How do you evaluate an LLM application?

Two engineers try a new support assistant. One gets a clear answer about her device. The other gets an article for the wrong country. Both observations matter. To decide whether the change helped, the engineers need the same cases and the same rules for scoring.

## Beginner · Write one case someone else can check

A **golden dataset** is a set of representative requests with reviewed expectations. A case can specify the right answer, required evidence, or an action the app must avoid. In our fictional help centre, here’s a case a reviewer could verify.

| Field | Value |
| --- | --- |
| Request | “Can I use package detection on a D2 in the UK?” |
| Required evidence | D2 UK feature article, revision 3 |
| Expected fact | The feature is in limited beta in the UK. |
| Fails if | The response claims general availability, cites only the US article, or invents a rollout date. |

The case allows different phrasings. Keep some cases aside while tuning the prompt so you can test whether an improvement generalizes. Include ordinary requests, failures you've seen, and questions the app should ask about or defer.

## Senior · Build a harness that locates a failure

An **evaluation harness** runs cases, captures what happened, and grades the outcome. Run the existing system and the candidate on the same cases. Record the model, prompt, source index, and fixture versions so you can investigate later.

| Check | What to inspect |
| --- | --- |
| Retrieval | Did the expected passage appear among the results sent to the model? When scoring recall at a cutoff, define which passages count as relevant. |
| Answer | Did it give the right outcome, support its claims, and cite an applicable source? |
| Actions | Did it use the expected tool arguments, and did the external system end up in the intended state? |
| Missing information | Did it ask a useful clarifying question or explain what it could verify? |

Use deterministic checks for IDs, schema checks, and committed writes. Give a reviewer a short rubric for prose. If an LLM judge does part of the grading, compare it with human judgments and read the disagreements. Replay simulated tool results to reproduce a denial or timeout. Use integration cases to check real authentication and service behavior.

## Staff · Connect evals to a release

A ranking change can raise the average score and increase wrong-market answers. Track those cases separately. Agree which failures block a release and what latency and cost regressions are acceptable. Because model outputs can vary, repeat borderline runs and review the results before deciding.

After release, look at resolution, manual correction, escalation, and cost alongside offline quality. Turn suitably redacted production failures into new cases. Restrict access to anything that contains customer inputs or tool outputs.

**Interview follow-up · The right passage appears more often, but answer quality drops. What would you try first?**

<details>
<summary>See a sample answer</summary>

I’d find cases where the new version retrieved enough evidence and still lost on answer quality. I’d replay old and new passage sets with the model and instructions fixed. If the new set includes more conflicting passages, I’d test a change to the final selection or ordering and look at its effect on both metrics.

</details>

**Further reading.** Learn how to design tasks, inspect traces and outcomes, and choose between code, model, and human graders. [Anthropic’s guide to agent evals](https://www.anthropic.com/research/demystifying-evals-for-ai-agents)

[Next · Design a support assistant that cites the right article](../system-design/a-document-assistant.md)
