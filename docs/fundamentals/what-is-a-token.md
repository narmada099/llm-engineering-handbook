# Why does a model count tokens?

You can count the words in *We’ll meet at 9:15* by eye. A model needs a repeatable way to turn the same text into numbers. A **tokenizer** does that by breaking the text into units from a vocabulary and assigning each unit an ID. A token can represent a whole word, part of a word, punctuation, or other parts of the text. Spaces can affect the split. Different tokenizers can divide the same sentence differently.

Imagine a small vocabulary that already contains *rain* and *coat*. It can represent *raincoat* with those two pieces. A different vocabulary might contain *raincoat* as one piece. Both can reconstruct the original word. The difference matters to the model because it processes one sequence of IDs and generates new IDs from its own vocabulary. The split here is illustrative. To measure a real request you need the tokenizer or usage information for the model you're using.

## Why engineers care

A model has a **context window**, a limit on how much information it can work with in one request. Think of a hypothetical model with room for 8,000 tokens shared between input and output. Say the instructions and question use 500, and you reserve 1,000 for the reply. That leaves at most 6,500 for documents and conversation history. A 7,000-token document already puts you over budget. Shortening the user's ten-word question will barely help. Real APIs can impose additional output limits and count message formatting or tool descriptions too.

Tokens also help explain why a long answer can feel slow. The service first processes the input. Then it generates the answer a little at a time. Streaming lets a reader start reading while this is happening. It doesn't remove the remaining work. If your user wants a three-word status, asking for a detailed explanation and hiding most of it in the interface still makes the system generate that explanation.

Here's a budgeting habit worth keeping. Before increasing the context window, look at what is consuming it. In a chat that includes the same manual on every turn, the expensive part might be your app quietly sending the manual again.

---

Continue reading · [When does a model learn?](when-does-a-model-learn.md)
