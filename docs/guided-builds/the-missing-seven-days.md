# How does the app choose which part to send?

If the shop’s policy is two lines long, the app can send both. What if the policy fills a binder?

Picture a colleague at the returns desk. You ask, “Can I return a clearance notebook after twelve days?” She looks up *clearance returns*, puts her finger on the seven-day rule, and hands you the open binder. You use that passage to answer the customer.

An app can divide the work the same way. First it searches the policy for a passage that fits the question. Then it gives the model the question and that passage so the model can write an answer. That’s **retrieval-augmented generation**, usually shortened to **RAG**.

If the assistant promises thirty days again, you have somewhere to look. Did the search bring back the clearance rule? If it did, how did the assistant use it?

[Back to the seven-day return](../fundamentals/what-can-the-model-see.md)
