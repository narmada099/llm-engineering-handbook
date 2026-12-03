# The LLM Engineering Handbook

Someone brings a clearance notebook back to a paper shop twelve days after buying it. The assistant finds the return policy, quotes the thirty-day window, and offers a refund. The quote is genuine. Can you find where the assistant went wrong?

This handbook follows questions like that one from the customer's screen into the code. The opening path needs only a browser. If you have Python, you can sit at the same desk, inspect what the assistant sees, and try a different design.

## Start with the fundamentals

| Lesson | Question | What you get to try |
| --- | --- | --- |
| 1 | [What can the model see?](docs/fundamentals/what-can-the-model-see.md) | Look at a conversation from both sides of a model call. Predict which detail disappears on the second turn. |
| 2 | [How do we give it evidence?](docs/guided-builds/the-missing-seven-days.md#give-the-assistant-a-desk-copy) | Answer a customer first with a receipt, then with a receipt and a policy. |
| 3 | [How does it find the right passage?](docs/guided-builds/the-missing-seven-days.md#follow-the-page-break) | Watch a page break separate a rule from the heading that gives it meaning. Change one line of the command and compare the evidence. |
| 4 | [Did the fix help?](docs/guided-builds/the-missing-seven-days.md#try-the-next-customer) | Try a second customer's question. See how two designs earn the same score while failing different people. |

**Prefer to build?** The complete worked design is [The missing seven days](docs/guided-builds/the-missing-seven-days.md). Its [Python project](projects/policy-desk/README.md) runs locally with the standard library.

**Preparing for an interview?** Start at the [design prompt](docs/guided-builds/the-missing-seven-days.md#take-it-to-the-whiteboard). Try answering out loud before revealing the follow-ups.

## Where the handbook goes next

The next planned build follows this customer from asking about a refund to requesting one. That opens up tool calls, permissions, and what to do if a refund request is retried. Later builds will take up model choice, serving costs, and evaluating changes in production. As each design grows, we'll compare what you can build, what a framework can supply, and what a cloud service can operate. Dated service notes belong alongside the decision they affect.
