# What can the model see in a conversation?

> My train leaves at 8:10 from Central Station.
>
> How early should I get there?

You can answer the second question by looking at the first line. The model can use that line if the app or a conversation service includes it in the request. If the model only receives the follow-up, it can still give general advice. The departure time is missing.

## Beginner · Open the request

The **prompt** carries the question or instructions. The **context** is what the model can use on this call. That can include the prompt, earlier messages, examples, documents, and tool results. The **context window** limits how much the endpoint can handle in a request.

```mermaid
flowchart LR
    T["New message"] --> A["App assembles context"]
    H["Selected history and verified facts"] --> A
    A --> M["Model answers this request"]
```

When someone says “I already told it that,” compare the conversation they see with the input the model actually received.

## Senior · Decide what deserves to survive a long chat

Forty turns later, the user says, “Use the original station.” Keeping every message consumes space. Keeping only a few recent turns can drop the station. A summary can fit more in less space, but “the user is planning a trip” loses the very detail you need.

For an itinerary assistant, try keeping the station, journey date, and departure time in explicit fields. Put those fields in the request when they matter. Preserve their source and update them if the booking changes. A conversation summary can preserve what the user discussed. The booking service remains the source for what the user actually booked. A saved preference such as a usual departure station can help in a new conversation if the user has a way to change or remove it.

## Staff · Give context a data lifecycle

When teams share a context assembly service, agree on which sources are authoritative and how fresh their data needs to be. Capture the sources and relevant versions in a trace. Restrict who can see message content. Track where a saved value is copied, including summaries and caches, so a correction or deletion reaches the places the app reads.

**Interview follow-up · A user changed their booking, and the assistant keeps repeating the old station. Where would you look?**

<details>
<summary>Compare your reasoning</summary>

I’d inspect the failing request. If it contains only the old station, I’d follow that value back to its source, such as a cache or saved summary. If both versions arrived, I’d see whether the app identified the authoritative one. I’d add an evaluation case where a booking changes midway through the conversation.

</details>

**Further reading.** This article shows how applications select, summarize, and replenish context over longer runs. [Anthropic’s effective context engineering guide](https://www.anthropic.com/research/effective-context-engineering-for-ai-agents)

[Next · Why can a confident answer be wrong?](why-can-an-answer-be-wrong.md)
