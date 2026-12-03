# What is a token?

You see the word *raincoat*. A model might receive it as one piece or as two pieces, *rain* and *coat*. Each piece is called a **token**. The exact split depends on the model’s tokenizer, the component that turns text into a sequence of numbered pieces.

Why bother with pieces? A vocabulary can reuse *rain* across words such as *raincoat* and *rainfall*. It can also represent an unfamiliar name by breaking it into smaller parts. Spaces and punctuation can be part of tokens, too.

When a model produces an answer, each prediction adds one token. Even a single printed word can take more than one prediction.

[When did it learn which token might come next?](when-does-a-model-learn.md)
