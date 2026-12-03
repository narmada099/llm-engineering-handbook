# What is retrieval-augmented generation (RAG)?

**Retrieval-augmented generation (RAG)** is a way to answer a question using material an application looks up for that request. *Retrieval* finds relevant information. *Generation* is the language model using that information to compose the answer. This lets an application answer from private or changing documents without retraining the model every time a document changes.

## Watch one question go through the system

Ask a model “Which room in our office seats twelve and has a camera?” It can tell you what to look for in a meeting room. To name a room in *your* office, it needs the facilities directory. Suppose the directory contains these two entries.

| Room | Seats | Equipment |
| --- | ---: | --- |
| Cedar | 12 | Display, whiteboard |
| Fern | 14 | Display, camera |

1. **Prepare the source.** The app makes each room entry searchable, keeping its room name, column labels, and a link to the directory. For this tiny table, ordinary database filters would work.
2. **Retrieve at question time.** The app looks for rooms that seat **at least** twelve and have a camera. Fern meets both conditions. An exact search for the number twelve alone would miss it.
3. **Generate from the result.** The model receives the question and the matching entry. It can answer, “Fern seats fourteen and has a camera,” with a link to that row. If the search finds no suitable entry, the app can say what it checked.

That last link gives the reader something to verify. The model still can misread what it receives. If it recommends Cedar, first look at the retrieved rows. If Fern was missing, investigate the search. If both rows arrived with their column labels intact, investigate how the answer was produced.

## When is RAG worth building?

If you only want the name of a room and the data is already a clean table, a filtered query and a link may be the whole product. RAG becomes useful when the user also needs an explanation drawn from several sources, such as the room directory and a visitor-access guide. With one short guide you can include the whole thing in the prompt. As the collection grows, searching for relevant passages helps keep the input manageable. Keyword search, embeddings, or an existing search service can supply those passages.

You can build that sequence yourself, use LangChain’s retrieval interfaces, or try managed retrieval through Amazon Bedrock Knowledge Bases, Azure AI Search, or Google Cloud RAG Engine. Compare them on the same question. Can you see which material came back, check who was allowed to read it, and tell when it was last updated? [Implementation choices](../implementation/build-or-integrate.md)

The directory answers what Fern **has**. “Is Fern free at noon?” needs a current calendar. That brings us to tools and, when the next step depends on what a tool returns, agents.

---

Continue reading · [Prompting and structured outputs](prompts-and-structured-outputs.md)
