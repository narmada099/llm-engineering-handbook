# How do you find a passage when the words don’t match?

The help centre has a page titled *Recover access to your account*. A customer writes “I can't sign in.” The words barely overlap. Another customer reports “I get error AC-417.” A match for that exact code could be all you need. These requests reward different kinds of search.

## Beginner · Understand what each search sees

**Keyword search** relies on terms, often weighing rare identifiers more heavily than common words. An **embedding** represents a query or passage as a list of numbers. An embedding model trained for retrieval tries to place relevant questions and passages together under a similarity measure. Encode your passages in advance and use a compatible encoder for the query.

A high score makes a passage a good candidate. The application still has to establish that the passage applies to this device or product and that this customer can see it.

## Senior · Retrieve candidates, then rank more carefully

**Hybrid search** combines the rankings from keyword and vector search. Compare exact codes and paraphrases separately so an improvement in one doesn't hide a regression in the other. A **reranker** looks more closely at a smaller set of candidates, often by scoring the question and each candidate together. It can move a specific fix ahead of a general setup guide. A passage absent from the candidate set cannot be reranked.

```mermaid
flowchart TD
    Q["Question and eligible source scope"] --> K["Keyword candidates"]
    Q --> V["Vector candidates"]
    K --> F["Combine rankings"]
    V --> F
    F --> R["Rerank selected candidates"]
    R --> P["Passages for the answer"]
```

Keep the intermediate stages inspectable. For each failed question, check whether the answer passage entered the candidate pool and how it ranked before and after reranking. Only add the reranker if the improvement warrants the latency.

## Staff · Migrate a search index safely

A different embedding model usually means rebuilding stored vectors and pairing them with the corresponding query encoder. Compare old and new indexes on the same requests. Track source updates, deletions, and permission changes for both while either can serve traffic. Evaluate low-volume languages and rare identifiers, alongside the traffic-heavy cases. Route a small share to the new index after the quality, eligibility, and latency checks pass.

**Interview follow-up · The right passage ranks twentieth and the model sees five. Would you send twenty?**

<details>
<summary>Compare your reasoning</summary>

I’d inspect why that passage ranked low. Sending twenty is one baseline, but extra text can introduce conflicting sources and cost more. I’d test reranking the top twenty into five spots. If the passage never entered the candidate set, I’d check ingestion, scope, and candidate retrieval first.

</details>

**Further reading.** This guide shows the difference between fast candidate search and precise reranking with concrete examples. [Sentence Transformers’ retrieve and rerank guide](https://sbert.net/examples/sentence_transformer/applications/retrieve_rerank/README.html)

[Next · What should a searchable passage contain?](rag-ingestion.md)
