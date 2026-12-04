# How do you make an LLM reply usable by software?

“Summarize this ticket” is enough if a teammate needs the gist. If the response will feed a ticket router, the app needs a contract it can check. A reply like “The customer was probably charged twice” leaves the router guessing what to do.

## Beginner · Give the model a clear job

Suppose the allowed queues are billing, account access, and human review. Ask the model for a queue and a short quote from the ticket that supports its choice. For “My card was charged twice for invoice 731,” such a response could look like this.

```json
{"queue": "billing", "evidence": "charged twice"}
```

Now try “I can't sign in to pay my invoice.” Which queue handles it? Write the intended rule down. If the immediate blocker determines the queue, include an example showing that rule in the instructions.

## Senior · Validate what the router receives

A **schema** defines which fields and values your software accepts. It can restrict the queue to a set of known values. Some model endpoints enforce a supplied schema when generating. Handle refused or incomplete replies at the application boundary and validate any data the app will act on.

You can check whether the quote appears in the ticket. To check whether it supports the chosen queue, use labeled cases and review the disagreements. Provide a review path for ambiguous cases. If the endpoint is unavailable, a ticket can go into the ordinary queue and get routed later.

## Staff · Change the contract without breaking consumers

Today the output feeds one router. Later it may feed reporting and several support teams. If you rename a queue or change a field's meaning, a response can still parse while a consumer makes the wrong decision. Version the contract, evaluate affected routes, and coordinate rollout with consumers that can handle the new values.

**Interview follow-up · The responses pass schema validation, but billing gets more account-access tickets. What would you check?**

<details>
<summary>Compare your reasoning</summary>

I’d inspect the labels and supporting quotes on affected tickets. Did the prompt change the priority rule? Did we remove representative examples? Is the application mapping a valid queue value to the wrong destination? I’d verify the actual ticket assignment as well as the model output.

</details>

**Further reading.** See how an API enforces structured output and what clients should do when the model refuses or the response is incomplete. [OpenAI’s Structured Outputs guide](https://developers.openai.com/api/docs/guides/structured-outputs)

[Next · What is RAG?](rag.md)
