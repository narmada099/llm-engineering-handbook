# Design a support assistant that can change a booking

A passenger asks, “Can I move my 6:40 coach to the 7:10?” A reply describing the rules might be helpful. The passenger will still be standing at the wrong gate unless the booking actually changes. Design the application around that distinction.

Agree on a narrow first version. The user can inspect available departures, see any fare difference, and approve one change. A replacement can't be promised until the booking service confirms it. The passenger must be able to return to the conversation after losing the connection and see what happened.

## Give the model a small job

Let the model interpret “move me to the later coach” and help ask for missing details. Give the application direct access to the authenticated passenger's booking and the inventory service. A booking ID typed into chat is a search hint. The booking service still checks ownership. Query available replacements, then present the exact trip, fare difference, and expiry of the offer. Store that offer server-side with a stable ID.

A user confirmation should authorize this specific offer. “Yes” for a zero-cost transfer to the 7:10 can't authorize a more expensive 7:40 if inventory changes. Bind the confirmation to the passenger, itinerary, price, and offer version. If the offer expires, obtain a fresh quote and present it again.

```mermaid
flowchart LR
    A["Understand request"] --> B["Get current offer"]
    B --> C["Wait for user"]
    C -->|Approve this offer| D["Submit change with operation ID"]
    C -->|Decline| E["Keep booking"]
    D -->|Confirmed| F["Show new ticket"]
    D -->|Timeout| G["Look up operation status"]
```

## The awkward minute after a timeout

Suppose the booking service commits the change and the network drops before your assistant receives the response. The passenger clicks again. A naive implementation creates a second change request and could charge twice.

Create a durable operation ID for the approved offer. Have the booking service honor that ID as an **idempotency key**, returning the recorded result for repeat submissions. Persist the operation state in your application and look it up after a timeout. While the result is uncertain, show “Checking the booking” and reconcile with the service. If a supplier cannot deduplicate writes or look up an operation, automatic retries after an ambiguous timeout can be dangerous. Route that case to a human with the original request and timestamps.

This is also where conversational **memory** becomes concrete. The thread can carry the passenger's wording. A durable record carries the quote, approval, operation ID, and outcome. A nice summary of the conversation is a poor source of truth for whether money moved.

## Is an agent framework worth it here?

The first version has a fairly fixed path. A state field, a database, and a few explicit transitions are enough to implement it. A runtime such as LangGraph becomes interesting when many flows need to pause for user input, retain state, and resume in a later process. Give each workflow a stable thread identifier and persist checkpoints. A resumed node can run from its beginning, so isolate or deduplicate side effects around the pause. The booking service still enforces the once-per-operation behavior. [LangGraph interrupts and resumption](https://docs.langchain.com/oss/python/langgraph/interrupts)

An agent that chooses the next *read* operation could help with open-ended rebooking requests. Keep the final write behind the same explicit approval. Test the common path, a sold-out seat after quoting, a duplicated confirmation, and a committed write with a lost response. For each one, inspect both the passenger-facing message and the actual booking state.

**Interview follow-up.** The assistant says “All set,” but the ticket still lists 6:40. Which event permits that message? A confirmed result from the booking service does. The model's proposed tool call or a successful network connection alone doesn't establish that the change happened.

**Further reading.** Follow the different ways a network call can fail and see how idempotency keys make retries safer. [Stripe’s Designing robust and predictable APIs with idempotency](https://stripe.com/blog/idempotency)

---

Continue reading · [Design a model gateway for an application with a latency budget](a-model-gateway.md)
