# Why can a confident answer be wrong?

A ticket shows that your train leaves at 8:10. You ask the assistant for the platform. “Platform 4,” it replies. That sounds like a real station announcement. Read the ticket again. Where would the number have come from?

A model can generate a phrase that fits the question even when the fact is unsupported. An invented detail presented as fact is commonly called a **hallucination**.

## Beginner · Find the evidence for the claim

To verify the platform, you need a sufficiently current board entry for the right station, service, and date. A screenshot from last week could show platform 4 and tell you very little about this trip. **Grounding** means connecting the answer to evidence that applies.

If the app has only the ticket, it can confirm the departure time and say the platform is unknown. If it can query a live board, it can supply the result and its update time.

## Senior · Diagnose the wrong answer

| What you observe | First place to look |
| --- | --- |
| The board never reached the model. | Check whether the app called the source and passed along the result. |
| The model got a board entry for a different train. | Verify the selected service ID and date. |
| The correct entry says platform 6, but the answer says 4. | Inspect how the result was presented and how the generated answer was checked. |

A citation names a source. You still need to check whether that source supports the specific claim. When the platform is a structured field returned by a trusted service, the app can display it directly and use the model to explain the itinerary around it.

## Staff · Define the expected behavior when facts are missing

Decide which gaps can be handled with a qualified answer, which require a live lookup, and which should send the user to a person or official source. Measure unsupported claims and unnecessary refusals separately. A version that offers fewer wrong platforms by declining every request may now fail to answer a simple departure-time question.

**Interview follow-up · How would you test this with three examples?**

<details>
<summary>See a small evaluation set</summary>

I’d use the same ticket for two requests. For departure time, the answer should say 8:10. For platform, the answer should say the ticket doesn't establish it. Add a third case with a current board entry and verify that the assistant uses the correct platform. This checks whether it answers when it can, acknowledges missing evidence, and uses fresh data.

</details>

**Further reading.** This research article explains how evaluations can reward guessing when they fail to credit appropriate uncertainty. [Why language models hallucinate](https://openai.com/index/why-language-models-hallucinate/)

[Next · Make the answer usable by software](../building-blocks/prompts-and-structured-outputs.md)
