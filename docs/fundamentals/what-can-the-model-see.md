# What can the model see?

Open a chat, type “I bought a clearance notebook,” and then ask “Can I return it?” You know what *it* refers to. The reader needs only two lines to work it out. Does the model get both lines?

Take the seat of the engineer who built the chat window. A customer clicks **Send**. Your app has to assemble a request for a large language model (LLM), a model that can generate text in response to input. Here are two things you could see at the same instant.

| On the customer's screen | In the request the app assembled |
| --- | --- |
| “I bought a clearance notebook.” | |
| “Can I return it?” | “Can I return it?” |

**Pause here.** Could you identify the item using only the right column? What would you ask the customer?

The app can store a conversation and still send just the newest message. For this call, the model has a pronoun and no item. “Which item did you buy?” is a reasonable answer. You can trace the gap all the way back to the request, before the model generates its first word.

## Make the follow-up understandable

Give the app a second try. Here is a simplified sketch of the input it can assemble for this example.

```text
Earlier customer message: I bought a clearance notebook.
Current customer message: Can I return it?
```

Now *it* has a referent. This supporting material is part of the model's **context** for the call. An app can send earlier messages directly. A service that manages conversations can also assemble earlier turns for the model. Either way, the debugging question is the same. Which information reached this particular call?

There is still a second gap. Read the input again. Which line tells you the shop's return window? Even a perfect reading of those two messages leaves that question open. Sending more chat history helps with the item. The shop's policy answers a different question.

## Try it on a fresh example

A customer writes “It arrived yesterday.” The app sends that message along with a page headed *Damaged deliveries*. What one detail would you ask for before applying that policy?

<details>
<summary>Compare your reasoning</summary>

Ask whether the item arrived damaged. The page explains what to do in that event. Its presence in the request tells you which page the app selected, while the customer's message establishes only when the parcel arrived.

</details>

Now give the model an actual receipt and a real passage from our fictional shop. [Continue to the policy desk](../guided-builds/the-missing-seven-days.md#give-the-assistant-a-desk-copy)
