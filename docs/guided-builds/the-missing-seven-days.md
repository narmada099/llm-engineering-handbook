# The missing seven days

Nell puts a blue notebook on the counter at Folio Lane, our fictional paper shop. Her receipt says *clearance*. Twelve days have passed since the purchase. On her phone the shop assistant has quoted a line from the policy: “For a standard item, the window is 30 days from purchase.”

“That's the sentence it showed me,” she says. Would you take the notebook back?

You can work through the case in your browser. To run the same experiment, open the [Python lab](../../projects/policy-desk/README.md). If this is your first model call, start with [What can the model see?](../fundamentals/what-can-the-model-see.md).

## Give the assistant a desk copy

Take the receipt first. It tells you **which item** Nell bought and **when** she bought it. It can't tell you what Folio Lane promised her. Read the [whole shop policy](../../projects/policy-desk/shop-policy.md) now, before looking at the assistant's search result. Find the words you'd point to at the counter.

The clearance heading gives the next paragraph its meaning. The paragraph gives the seven-day window. Together they settle Nell's question. Day twelve is outside that window. The quoted thirty-day rule applies to standard items.

With a policy this short, sending the entire desk copy along with the question is a sensible first design. It also gives us a reference answer against which to check a more complicated system. Now imagine a support desk with a binder for each product line and years of policy revisions. The model has a limit on how much input it can use in one call. Which pages should the app send?

## Follow the page break

Start with an everyday search rule. Split the binder into pages. Count how many distinct words each page shares with the question, ignoring common words such as *the*. Send the highest-scoring page along with the receipt and the question. The code calls the function that selects those pages a **retriever**. A passage prepared for search is often called a **chunk**.

```sh
python3 projects/policy-desk/demo.py
```

Look at the bottom of the printed request. Page one contains the standard rule, the proof-of-purchase rule, and the heading *Clearance returns*. The text ends right there. The clearance deadline landed on the next physical page.

```mermaid
flowchart TD
    H["Bottom of page 1 · Clearance returns"]
    R["Top of page 2 · The window is 7 days from purchase"]
    H --> P["Page 1 sent to the model"]
    H --> S["Clearance section sent to the model"]
    R --> S
```

You now have enough information to debug the opening scene. The assistant had a real quote for standard items and insufficient evidence for Nell's purchase. Even an answer that cites page one can apply the wrong rule. A careful answer from that request would ask for the missing clearance terms.

Change where each passage ends. Let a heading keep all its text until the next heading, even when somebody inserted a page break in the middle.

```sh
python3 projects/policy-desk/demo.py --split section
```

This time the selected passage reads:

```text
[Clearance returns]
## Clearance returns

The window is 7 days from purchase. The purchase date counts as day zero.
```

This search step, followed by a model using the retrieved material to write an answer, is **retrieval-augmented generation (RAG)**. The script stops at the model input so you can inspect the evidence directly. To complete the last step, give that printed request to a model in a fresh chat. Does its answer both apply the seven-day rule and cite the clearance section?

## Try the next customer

A second customer has a gift receipt for a standard pencil case. They ask two things in one breath. How long do I have, and is this receipt enough? Predict which splitting rule will work before running the experiment.

```sh
python3 projects/policy-desk/demo.py --evaluate
python3 projects/policy-desk/demo.py --evaluate --split section
python3 projects/policy-desk/demo.py --evaluate --split section --top 2
```

| Evidence the retriever returns | Clearance notebook | Gift receipt and deadline | All answerable cases |
| --- | --- | --- | --- |
| One page | Missing the deadline | Both facts present | 3 of 4 |
| One section | Heading and deadline together | Missing the standard deadline | 3 of 4 |
| Up to two sections | Heading and deadline together | Both facts present | 4 of 4 |

Page one happened to keep the standard deadline beside the gift-receipt rule. Splitting by heading fixed Nell's problem and separated the facts the next customer needed. An overall score of 3 out of 4 hides both changes. Reading the individual failures tells us which design choice mattered.

Two passages help on this tiny set. They also bring the thirty-day standard rule back into Nell's request alongside the correct seven-day rule. A model still has to apply the right one. For a larger trial, I'd collect paraphrased questions, include requests about multiple items, and grade the final answers as well as the evidence.

The fifth customer asks whether an engraving fee is refundable. Try `--case engraving --split section`. Search finds a plausible passage about standard returns. Read the full desk copy yourself. Does any sentence discuss that fee? Here the answer we want is an honest “The policy doesn't say.” We keep this as a separate manual check because finding a passage can't establish whether a model will invent an answer.

## Choose who runs the search

Keep the receipt, question, and evidence checks when you change implementations. The handoff to the rest of the app can stay small: a question goes in, and passages with their source labels come back. Here are four ways to supply those passages.

| Option | How it would fit the desk | Decision to test with the same receipts |
| --- | --- | --- |
| Plain Python | Modify the splitter or the ranking function in the lab. Inspect every passage and score. | Does keeping headings improve enough cases to justify maintaining that document logic? [Lab source](../../projects/policy-desk/demo.py) |
| LangChain | Load each section as a document with a source label, index the documents, and pass the question to a retriever. Return its documents to the prompt builder. | Can we swap the search implementation and still trace Nell's answer back to the exact text? [LangChain semantic search tutorial](https://docs.langchain.com/oss/python/langchain/knowledge-base) |
| Amazon Bedrock Knowledge Bases | Ingest a copy of the shop policy, call the `Retrieve` API with Nell's question, and inspect the returned content and location before sending it to a model. | Did ingestion preserve the rule with its heading? How easily can we inspect the result after a policy revision? [AWS retrieval API](https://docs.aws.amazon.com/bedrock/latest/APIReference/API_agent-runtime_Retrieve.html) |
| Azure AI Search or Google Cloud RAG Engine | On Azure, index the sections and try a query that combines text and vector search. On Google Cloud, import the policy into a RAG corpus and inspect the contexts retrieved for each question. | Does the change help customers who phrase questions differently? Do results retain enough source detail for the person at the counter? [Azure hybrid search](https://learn.microsoft.com/en-us/azure/search/hybrid-search-overview) · [Google Cloud RAG Engine](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/rag-engine/rag-overview) |

Those integration options are design sketches. The measurements above come from the included Python retriever.

## Take it to the whiteboard

**Design a returns assistant for ten shops. Each shop can write its own clearance policy. A customer reports a wrong answer and shows you a citation. What would you ask to see first?**

<details>
<summary>Follow the evidence</summary>

1. Ask for the receipt, shop, purchase date, and policy version in force at purchase. Establish which rule should apply.
2. Inspect the passages actually sent to the model. If the right rule is missing, check which shop and revision the search was allowed to use, then inspect the split and ranking.
3. If the request contains the right rule, compare the generated claim with that passage. Could the same prompt lead the model to apply the standard rule to a clearance item?
4. Add the receipt to the evaluation set. Include a similar receipt from a shop with a different policy so that fixing one shop can't quietly break the other.

</details>

The next design starts when a customer with an eligible return says, “Great, can you *issue* the refund?” A policy answer can be corrected in the conversation. A refund changes a balance. What should happen if the customer clicks twice?
