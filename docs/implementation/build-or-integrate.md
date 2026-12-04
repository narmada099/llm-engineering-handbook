# Build it yourself, use a framework, or use a managed service?

These choices get easier once you can name the piece you're replacing. In the document assistant, search takes a question and a reader's authorized scope and returns passages with source IDs and revisions. In the booking assistant, orchestration takes a recorded state and an event and decides the next allowed step. A model API does a third job entirely. You can buy one piece, build another, and still understand the whole request.

## Three ways to supply passages

**Build the first retriever.** For a small collection of Markdown pages, split at headings, keep each heading with its text, and store the document ID and revision. Restrict the candidates to pages this reader may open. Rank them with the search engine you already have, then print the top passages beside the original question. Your first useful output is a list of passages you can inspect. You can judge the search long before choosing a generator. Owning this step is valuable when your documents have unusual structure, such as tables whose units are declared several rows above the values.

**Integrate LangChain.** Represent each passage as a document with text and metadata. Add those documents to a supported store, taking care of your own permissions boundary. A vector store's `as_retriever` interface lets your application ask for candidates and pass their text and source labels into the same answer prompt. Your experiment now changes one component at a time. Keep the encoder compatible with the indexed vectors, record the splitting settings, and check what filtering your selected store supports. LangChain supplies interfaces and integrations. The store, model, and hosting still have to come from somewhere.

**Integrate a managed retriever.** With Amazon Bedrock Knowledge Bases, configure a knowledge base and source, sync a small document collection, then call `Retrieve` with the question and inspect the returned content and locations. Add appropriate filters and enforce the same authorization rules as the custom path. Azure AI Search lets you index your passages and run text and vector searches together. Google Cloud RAG Engine lets you import material into a corpus and retrieve contexts for generation. These offerings cover different portions of the pipeline, so line them up by what the application receives and what your team has to operate. [AWS Retrieve API](https://docs.aws.amazon.com/bedrock/latest/APIReference/API_agent-runtime_Retrieve.html) · [Azure hybrid search](https://learn.microsoft.com/en-us/azure/search/hybrid-search-overview) · [Google Cloud RAG Engine](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/rag-engine/rag-overview)

Run the same exact-code query, paraphrase, revoked-access case, and source-update case on each path. Check citation quality, cost per useful answer, and how long it takes for a change to become visible. If your hardest requirement is access revocation within a minute, a beautiful answer from stale permissions is a failed trial.

## What would LangGraph replace?

Look at the booking diagram. A hand-written workflow could store one row per change with its state, approved offer version, and operation ID. Transitions validate the current state before changing it. A worker reconciles incomplete operations after a restart. That's a reasonable design for a few stable workflows, especially when the team already operates reliable workers.

In LangGraph, represent the stages as nodes, connect them with transitions, and compile the graph with a durable checkpointer. At the review node, pause with `interrupt()` and show its payload to the passenger. Resume the same thread with a `Command` carrying the user's decision. Revalidate the approved offer before writing. The test that matters is closing the app after approval, reopening it, and checking the result in the booking system. A smooth demo in a single process tells you little about recovery. [LangGraph pause and resume](https://docs.langchain.com/oss/python/langgraph/interrupts)

## How do we choose the model underneath?

Give each candidate model the same task set, permissions, token budget, and output contract. A hosted GPT, Claude, or Gemini model and a self-hosted open-weight model can each be a candidate if they meet the application's requirements. Compare task success, tool-call accuracy, actual request cost, and latency at your traffic level. Verify deployment-region availability, data handling, and support for any required schema or modalities on the exact endpoint you would use. Model names and leaderboards cannot settle those questions for your workload.

One practical combination for a small team is a hosted model, an existing search service, and ordinary application code. Keep it until you can point to a specific failing requirement. An inability to resume a pending approval is a reason to revisit orchestration. A confusing answer caused by an obsolete document is a reason to revisit ingestion.

**Further reading.** Follow a search implementation through document preparation, indexing, and retrieval to see the framework boundary. [LangChain’s semantic search tutorial](https://docs.langchain.com/oss/python/langchain/knowledge-base)

---

Continue reading · [Which cloud announcements should change your design?](cloud-changes.md)
