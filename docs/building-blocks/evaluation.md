# How would you know the new version is better?

Two engineers try a new prompt. One asks a question it gets right and says the change is excellent. The other tries a different question and comes away unconvinced. Both observations can be true. What they lack is a shared set of tasks and a definition of success.

Start with a small **evaluation set** drawn from what your users actually ask, using examples you have permission to use. Put the expected behavior beside each input. “Give a correct answer” leaves too much room for interpretation. “Give the departure time from the ticket and say the platform is unknown” gives a reviewer two concrete checks. Include routine requests, ambiguous ones, and questions the system ought to decline. Hold some examples back while tuning so you can detect improvements that only work on familiar phrasing.

## Pick a measure that locates the failure

Imagine a document assistant and a toy set of ten answerable questions with labeled supporting passages. Its retriever returns a sufficient passage in its top three for eight of them. Its final answer is correct and supported for six of the ten. Looking only at the final six hides an important diagnostic question. For the two cases where the right evidence arrived but the answer still failed, inspect the prompt and the answer. For the two whose evidence never arrived, inspect search. Measure unsupported questions separately so an assistant can't improve its score just by answering everything.

Strict comparisons work for identifiers, required fields, or a known tool call. For a paragraph of prose, ask reviewers to check three things. Is it factually accurate? Is each material claim supported? Does it answer the user's question? A model grader can help triage large samples, but check its judgments against human reviewers and investigate disagreements. A polished wrong answer can impress a grader too. [Microsoft’s RAG evaluation guide](https://learn.microsoft.com/en-us/azure/foundry/concepts/evaluation-evaluators/rag-evaluators)

## Read one disagreement before celebrating an average

Suppose a prompt change fixes four paraphrases and starts giving unauthorized users a document title they previously couldn't see. A single average can conceal a serious regression. Break results out by intent, access level, source freshness, and any slice important to the product. Treat privacy failures as a release blocker even when answer quality rises elsewhere.

In production, a useful trace records the model and prompt versions, retrieval source IDs and versions, tool outcomes, latency, and token usage. Use access controls and a retention policy for traces that may contain user data. When a real failure appears, turn a suitably redacted version into an evaluation case. That's how the evaluation set starts telling you something demos never could.

---

Continue reading · [Design a document assistant that can show its sources](../system-design/a-document-assistant.md)
