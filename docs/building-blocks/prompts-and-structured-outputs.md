# What makes a prompt useful to an application?

“Summarize this ticket” is enough if a teammate wants the gist. It is a poor specification for software that has to decide which queue gets the ticket. One summary might say “charged twice,” another “billing issue,” and a third might open with an apology. All three could be good summaries.

Decide what your application needs next. Suppose a triage screen displays a proposed queue and the exact text that supports the choice. Give the model the allowed queue names, a rule for ambiguous cases, and a short example. For a ticket saying “My card was charged twice for invoice 731,” a useful result looks like this.

```json
{"queue": "billing", "evidence": "charged twice for invoice 731"}
```

The point of the example is to settle two choices people often leave implicit. *Billing* is one of the values your router understands. The evidence is a span a reviewer can find in the original ticket. Try a ticket that says “I can't sign in to pay my invoice.” You now have to decide whether the immediate blocker or the word *invoice* determines the queue. Writing that rule can improve the prompt more than adding another paragraph of encouragement.

## What does a schema buy you?

A schema can require both fields and restrict the queue to a known set. Some model APIs support constrained structured output. In either case the application should handle missing, refused, or incomplete responses before routing anything. A syntactically valid response can still send an account problem to billing. Validate the shape, verify that the quoted text appears in the ticket, and evaluate the routing decision on labeled examples. Each check answers a different question.

It's tempting to make the model do the whole job. If all the app needs is a flag indicating that an invoice ID matches a known format, ordinary parsing is simpler and easier to test. Reserve the model for interpreting wording that actually varies. You can combine the two. Let code extract the ID, let the model suggest a queue, and show a human the original message when the distinction matters.

Once an application can consume a reliable description of what a user wants, a larger question appears. Who gets to carry it out?

---

Continue reading · [When should the model call a tool?](tools-workflows-and-mcp.md)
