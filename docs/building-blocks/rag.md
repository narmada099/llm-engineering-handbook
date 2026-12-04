# What is retrieval-augmented generation (RAG)?

**Retrieval-augmented generation (RAG)** means finding relevant information and giving it to a language model before it answers. The app finds the material. The model uses it to compose a response. This lets you answer from documents that change or belong to your organization.

## Beginner · Start with one article

A customer asks whether a doorbell feature is available in their country. With one relevant help article, you can send the whole thing. Now imagine the help centre has separate articles for several markets and versions of the device. The app needs a way to decide which passages to send.

```mermaid
flowchart LR
    Q["Customer question"] --> S["Search the help centre"]
    S --> P["Select passages and their sources"]
    Q --> M["Model writes an answer"]
    P --> M
    M --> A["Return an answer with citations"]
```

There are two paths to understand. When documents change, prepare the text and update the index. When a question arrives, search that index and prepare the model request. If a new article never made it into the index, a better prompt can't retrieve it.

## Senior · Decide how much search you need

A lookup by exact ID can answer a question about a device or account. Keyword search can find an error code in a large help centre. Embedding search can rank an article highly even when the customer uses different words. Start with the search you can inspect and measure. Add options when your test cases show where it falls short.

Return source IDs with the passages so the app can show links it can verify. If the evidence can't establish an answer, ask for the missing detail or explain what the available sources cover. Evaluate how often the app finds the right passage separately from how often it writes the right answer. A real citation can point to the wrong market or an expired rule.

## Staff · Decide what retrieval infrastructure is worth operating

Keep the questions and expected outcomes fixed across the full-document baseline, a custom retriever, and managed options. Compare evidence coverage, final answer quality, freshness, and cost. Include a source update and an access-revocation case. It matters whether you can observe which revision reached a request and how quickly an access change is enforced.

**Interview follow-up · Do you need a vector database for RAG?**

<details>
<summary>See a sample answer</summary>

RAG needs a way to select external evidence before generation. For versioned help pages I might use keyword search with metadata filters first. If evaluations show that paraphrased questions miss the right articles, I’d try vector or hybrid search and compare their ranking and cost.

</details>

**Further reading.** This architecture guide walks through data sources, retrieval, and generation as parts of one system. [AWS’s introduction to retrieval-augmented generation](https://docs.aws.amazon.com/prescriptive-guidance/latest/retrieval-augmented-generation-options/what-is-rag.html)

[Next · How do you find a passage when the words don’t match?](embeddings-and-search.md)
