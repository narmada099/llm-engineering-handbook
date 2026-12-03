# Design a document assistant that can show its sources

An engineer asks, “How do I rotate the signing certificate for version 3?” Your company already has a search engine. It returns a release announcement, an obsolete runbook, and a current guide whose relevant paragraph is on page nine. The engineer wants a short answer for the right version and a link they can open to verify it.

Start by agreeing on the contract. An answer should cite the exact revision it used. A reader should only receive information they can access in the source system. If the available text doesn't cover version 3, the assistant should say what is missing. These decisions determine how you build the system.

## First, get one question right

With a single guide, you could send the relevant section and the question to a model and ask for an answer with citations. Try this by hand first. It tells you whether the source actually contains an answer and gives you a reference result. Once there are thousands of guides, the missing component is a way to select the right section for each question.

Prepare the documents before anyone asks. Parse each guide into sections, keep its title and heading, and retain the document ID, revision, product version, and access information. Make those sections searchable. At query time, authenticate the reader, determine the accessible sources, and search within that scope. Pass the selected text to the model with stable source labels. The interface resolves the labels to the original documents. This pattern is called **retrieval-augmented generation (RAG)**.

```mermaid
flowchart TD
    D["Versioned guides and access rules"] --> I["Index sections with source IDs"]
    Q["Question and verified reader identity"] --> S["Search within permitted sources"]
    I --> S
    S --> P["Selected passages and question"]
    P --> M["Model drafts a cited answer"]
    M --> U["Answer and links to source revisions"]
```

Trace the certificate question. A keyword search for *signing certificate* may find several product versions. Apply an explicit version filter when the catalog supports it, then rank the remaining passages. If an answer uses a label outside the selected set, the app can catch that before display. A valid label still needs to support the claim. Keep that check in your evaluation set.

## What changes when the source changes?

An updated guide should eventually replace its old sections. Index a new revision alongside the old one, check that parsing finished, and switch the active revision together. Otherwise a query during ingestion can see half of each version. For a permission revocation, the acceptable delay may be much shorter. Verify authorization against current policy before supplying candidate text to the model, especially when indexed permissions can lag. Apply the same rule to snippets, caches, and logs.

What would you do if retrieval were fast but the answers were poor? First open a trace. If a correct passage appears at rank twelve, a ranking change or reranker is worth trying. If the passage is missing entirely, inspect ingestion and filters. If the first result already answers the question, try the same generator with only that passage. Sending more candidates can make the answer worse by reintroducing obsolete instructions.

## What would you ship first?

For one team's versioned Markdown, start with a local keyword index or an existing search service, one model, and a small labeled set. For a design trial, include an exact error code, a paraphrase, an outdated revision, a restricted guide, and an unanswerable question. Record whether the right passage reached the prompt and whether each claim followed from it. This gives you a cheap way to test a managed retriever against your own. Both get the same questions and the same access constraints.

**Interview follow-up.** The assistant shows a correct quotation from the wrong product version. What would you inspect first? Follow the revision from the source into the index, trace the query filter, then inspect the chosen passage. Rewriting the prompt is a reasonable experiment only after you know which revision the model saw.

---

Continue reading · [Design a support assistant that can change a booking](a-support-agent.md)
