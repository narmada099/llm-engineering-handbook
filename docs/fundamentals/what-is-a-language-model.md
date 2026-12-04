# What is a large language model (LLM)?

A **large language model** generates text from the information you give it and patterns it learned during training. In an application, you usually call it through an API. Your app decides what to send, what to do with the reply, and when to call another system.

Take a support ticket that says “charged twice after renewing.” An LLM can recognize that the customer is disputing a charge and draft an explanation in ordinary language. If you ask whether the second charge cleared, you need information from your billing service. Interpreting the complaint and verifying the transaction are two separate jobs.

## Beginner · Follow one model call

A teammate clicks **Suggest a reply**. The backend sends instructions and the customer’s message to the model endpoint. The model generates one small piece of text at a time. Those pieces are called **tokens**. The app displays the draft for a human to review.

```mermaid
sequenceDiagram
    actor U as Support teammate
    participant A as Support app
    participant M as Model endpoint
    U->>A: Request a draft
    A->>M: Send instructions and ticket
    M-->>A: Return suggested reply
    A-->>U: Show draft for review
```

Change the instructions and the same model could summarize the complaint or propose a queue. To draft a reply about what the customer owes, the app can fetch the verified transaction status and include it in the request.

## Senior · Choose the simplest system that can do the job

If you only need to know whether the ticket contains a valid invoice ID, ordinary parsing gives you a repeatable answer. To classify thousands of messages into stable categories, a trained classifier can be a reasonable candidate when you have good labels. If you need to interpret a variety of open-ended descriptions and draft a response, try an LLM. Compare them on what the workflow actually needs.

For ticket routing, test a true billing dispute, a request for a receipt, and a message mentioning an invoice that mainly asks for help signing in. A fluent paragraph is irrelevant if the product needs only a queue and evidence. Request a structured result and send ambiguous cases for review.

## Staff · Work out where an error lands

A support team may be happy with a draft it has to edit. A billing team might require a verified transaction before an action. Both can use the same model service and still have different acceptance criteria. The people who own each workflow should decide when an answer is usable. The team operating the shared endpoint should expose enough usage, latency, and error data for them to verify that the service meets those needs.

**Interview follow-up · How much control would you give the model in this support flow?**

<details>
<summary>Compare your reasoning</summary>

I’d give it the language task of interpreting the ticket and proposing a reply. I’d ask the billing service for the facts, using the account the caller may access. The app can display the draft for review, and any action would go through the billing service’s own checks.

</details>

**Further reading.** See what a real request looks like, including where the app puts instructions. [OpenAI’s text generation guide](https://developers.openai.com/api/docs/guides/text)

[Next · How do you choose a model?](choosing-a-model.md)
