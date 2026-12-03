# How do you find a passage when the words don’t match?

Your help center has a page called *Recover access to your account*. A customer types “I can't sign in.” A search box that only counts matching words has very little to go on. Yet a human scanning the page titles would probably open the right one immediately.

An **embedding** is a representation of something, such as a sentence, as a list of numbers. An embedding model trained for retrieval tries to place relevant questions and passages near each other under a particular similarity measure. To use it, compute representations for your passages ahead of time. When somebody asks a question, embed the question with the compatible query encoder and search for nearby passages. The numbers represent learned features. A single coordinate rarely corresponds to a neat label like “password trouble.”

## What does “near” get you?

Imagine the help center has three titles, *Recover access to your account*, *Create a second account*, and *Change the email on your invoices*. You would hope the sign-in question lands close to the first. You can inspect the ranking directly. If a different model puts all account-related material close together, the second title might rise too high. Similarity generates candidates. It doesn't prove that a page contains the answer.

Now the same customer writes “I get error AC-417.” You have a troubleshooting page with that exact code. **Keyword search** is a strong baseline here because it can reward the rare, precise identifier. Embedding search is especially helpful for the earlier paraphrase. A **hybrid search** runs both and combines their rankings. If you add a **reranker**, a second model can examine the question and each of a small group of candidates together, at the cost of another step. [Sentence Transformers’ retrieval and reranking guide](https://www.sbert.net/examples/sentence_transformer/applications/retrieve_rerank/README.html)

## How small should a passage be?

Index an entire manual as one passage and its representation has to cover every subject in it. Index each sentence and “This setting takes effect on restart” might lose the heading that tells you *which* setting. Splitting by section, keeping the heading and a link to the original, is a sensible first design for well-structured manuals. Tables may need their column headers repeated. A paragraph that spans two pages should usually survive a page break.

You can try this with a handful of passages before choosing a database. Search a few exact IDs, a few paraphrases, and a few questions the manual never answers. Read the top three results for each. If the correct source rarely appears, changing the final answer prompt is unlikely to fix much.

---

Continue reading · [What makes a prompt useful to an application?](prompts-and-structured-outputs.md)
