# What can the model see in a conversation?

> My train leaves at 8:10.
>
> How early should I get there?

A human reads this as one conversation. Your application has a choice to make at the second turn. It can send the follow-up alone, include the earlier message, or use a service that manages conversation history on its behalf. In the first case the model can give general advice, but it has no departure time from which to calculate an arrival time. In the second it can work backwards from 8:10. The chat window looks identical to the user.

The **prompt** carries the request or instructions. The model's **context** is the information available for this call. It can include the prompt, earlier messages, examples, documents, and results returned by tools. Some of that material may be assembled by the service. When debugging a reply, inspecting the input the application supplied is much more informative than looking at a screenshot of the conversation.

```mermaid
flowchart LR
    H[Conversation history] --> A[App selects input]
    Q[New question] --> A
    A --> M[Model receives this context]
    M --> R[Reply in the chat window]
```

## A long chat forces a decision

Imagine forty turns later the user says, “Use the station I mentioned at the start.” Sending every message becomes expensive and may exceed the context window. Sending only the last few turns might lose the station. A summary is smaller, but summaries discard details. “The user is planning a trip” would be a poor substitute for the name of the station.

For an itinerary app, a better design might keep the departure station, departure time, and travel date in explicit fields. The app can put those fields into a new request alongside a few recent messages. If the user changes the station, update the field. You now have a clear place to inspect when the app answers with the old station. Keep important user preferences only when the product has a reason and the user has the appropriate controls.

This is why “give it more context” is incomplete advice. Ask which detail would change the answer, where that detail lives, and how the app can tell whether it is current. A single verified departure time can be worth more than twenty pages of chat history.

---

Continue reading · [Why can a confident answer be wrong?](why-can-an-answer-be-wrong.md)
