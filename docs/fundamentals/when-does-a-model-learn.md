# When does a model learn?

Imagine a training text that reads “She opened the umbrella as the rain began to fall.” Hide the ending. A model estimates what comes next, and the actual text gives it something to check its prediction against.

During **training**, errors like that guide small adjustments to the model’s internal numbers, called *weights*. Across many examples, those adjustments make some continuations more likely and others less likely. Predicting the next token is a common early stage of training. Later training can teach a model to follow instructions.

When you ask the trained model a question, it uses those learned weights to produce a reply. That step is **inference**. The weights can stay fixed while the reply changes with every new message.

[How can it use something you told it a moment ago?](what-can-the-model-see.md)
