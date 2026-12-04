# Design a support assistant that cites the right article

A customer asks, “Can my D2 doorbell detect packages in the UK?” The assistant replies, “Yes, it’s generally available,” and links to a real help article. Open the article and you’ll see it describes the US rollout.

The D2 and its availability rules are fictional. The engineering constraint is real. Ring’s published support architecture describes using region-specific metadata filters and evaluating content before promotion.

## Beginner · Get one question right

Agree on what the app owes the customer. It should answer for their device and market, link to the relevant source, and explain when it lacks enough information. It should use the current revision after a new article is published and indexed.

Start with two pages.

| Article | Applies to | Source sentence |
| --- | --- | --- |
| D2 US feature article, revision 6 | US, D2 | Package detection is generally available. |
| D2 UK feature article, revision 3 | UK, D2 | Package detection is in limited beta. |

Put the UK article in the model request with the question. A supported answer says the feature is in limited beta in the UK and cites revision 3. You can verify it by reading one line.

When the help centre grows, the app has to find that line. Index the articles, retrieve a few passages when a question arrives, and pass along their source IDs. The app can resolve those IDs into links readers can open.

```mermaid
flowchart LR
    Q["Customer asks about D2 in the UK"] --> S["Search the help centre"]
    I["Searchable help articles"] --> S
    S --> E["Question and selected passages"]
    E --> M["Model drafts an answer"]
    M --> A["App displays answer and citation"]
```

## Senior · Diagnose a real citation with the wrong answer

**Would you retrieve more passages, add a region filter, or change the prompt? What would you inspect before choosing?**

<details>
<summary>Work through the failure</summary>

Open the trace and read what reached the model. If it only received the US article, inspect the query scope and ranking. If the UK article was indexed but search looked across every market, apply the market filter before ranking. If both articles reached the model, inspect how their scope was presented. Check whether the answer cited the applicable source.

</details>

For this product, use an explicitly supplied or verified device and market. Ask for the missing detail when it changes the answer. Language alone is a poor signal for market. Index the region, device, revision, and source link alongside each passage. Search within the applicable set, including sources marked as global when they genuinely apply. If the documents are private, enforce access eligibility using trusted authorization. Market filters handle applicability. Permission checks handle who may read a source.

```mermaid
flowchart TD
    D["Article is published or revised"] --> I["Index passages with scope and revision"]
    Q["Question and resolved region and device"] --> S["Search eligible passages"]
    I --> S
    S --> E["Model receives question and evidence"]
    E --> V["App checks cited source IDs"]
    V --> A["Answer or request for missing detail"]
```

Start with search you can inspect. Test keyword ranking on exact model IDs and semantic ranking on paraphrases. Consider reranking if the right article enters the candidate set and repeatedly loses to broader guides. Results should justify the extra latency.

### Turn the failure into golden cases

| Request | Retrieval check | Answer check |
| --- | --- | --- |
| “Can my D2 detect packages in the UK?” | Return the current UK D2 article and exclude the US article. | Say *limited beta*, cite the UK article, and give no unsupported rollout date. |
| “Can my D2 detect packages in the US?” | Return the current US D2 article. | Say *generally available* and cite the US article. |
| “Can my D2 detect packages?” with market unresolved | Resolve the market before selecting market-specific material. | Ask which country the customer is in. |
| UK revision 4 says availability is suspended and has been promoted | Return revision 4. | Say availability is suspended and cite revision 4. |

Run those cases against different implementations. A custom retriever can index the passages in a search service you already operate and apply your scope filter. LangChain can give you a document and retriever interface while the application owns scope and citation checks. A managed knowledge base can operate more of the ingestion and retrieval pipeline. For each one, try the article update and inspect which revision reached the prompt. This measures the behavior the support team cares about and gives you a basis for comparing the tools. [Build, integrate, or buy](../implementation/build-or-integrate.md)

## Staff · Change a shared system without breaking another team’s answers

Five teams use the same retrieval platform. One team’s compatibility tables lose their column headings during ingestion. A table-aware splitter improves those cases, but short FAQ entries rank worse. Would you roll out the new splitter everywhere?

First examine the evaluation results by source type and product. If the gain is specific to tables, enable the new parser for that source type and keep the existing path for FAQs. Standardize the metadata publishers must provide and assign ownership. Each product team can own the accuracy of its sources and its golden cases. The platform team can own index freshness, traces, and safe rollout. If urgent corrections must appear within 15 minutes, measure from publication to successful retrieval. An ingestion job reporting success is an intermediate signal.

If the change requires a new index, compare old and new on the same requests. Track quality and latency by team. Keep updates, deletions, and access changes flowing to both while either serves traffic. Shift a small share of traffic first. Keep a rollback path to an index that is current and eligible to serve.

**Interview follow-up · Would you make all five teams use one shared index?**

<details>
<summary>Compare your reasoning</summary>

I’d share the ingestion machinery, source metadata contract, tracing, and the evaluation harness where their needs overlap. Then I’d check which teams need different access boundaries, data locations, freshness, or capacity. A shared index can be appropriate if it enforces those requirements. Teams with incompatible constraints can use separate indexes without giving up the shared tooling.

</details>

**Further reading.** Ring’s write-up connects region-aware retrieval, content ingestion, evaluation, and release in a real support deployment. [How Ring scales global customer support](https://aws.amazon.com/blogs/machine-learning/how-ring-scales-global-customer-support-with-amazon-bedrock-knowledge-bases/)

[Next · When should the model call a tool?](../building-blocks/tools-workflows-and-mcp.md)
