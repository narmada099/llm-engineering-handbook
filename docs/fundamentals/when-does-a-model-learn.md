# When does a model learn?

You tell a chat assistant, “Use British spelling.” Its next reply contains *colour*. Did the model just learn something? In the everyday sense, it followed your preference. In engineering terms, there are two very different ways to make that happen.

During **training**, the model's internal numbers, called *weights*, change. One common stage, **pretraining**, lets a model predict the next token in examples and compares its predictions with what actually followed. Suppose a passage ends in “posted the letter through the letterbox.” Even before the last word, several endings are plausible. The training process adjusts the weights in a direction that makes the observed continuation more likely in that context. Repeated across many passages, those adjustments capture useful regularities in language. Later training can use examples of instructions and desirable responses to improve how the model follows requests.

During **inference**, an already-trained model uses its weights and the current input to generate an output. Your spelling preference can affect every word of the reply while the weights stay fixed. If another conversation doesn't include the preference, the model may revert to its usual spelling. A chat product can appear to remember by storing the preference and supplying it in later requests.

## Which kind of change do you need?

Suppose every release note your team writes has three short paragraphs in a particular house style. Start by putting the style instructions and a good example in the prompt. You can change the example this afternoon and inspect the next result. If the task recurs at volume and a measured problem persists, **fine-tuning** is another option. Train a model further on carefully selected examples and check its behavior on examples held out from training. That costs more effort, but the behavior can carry across many requests.

Now suppose today's release changes a feature limit from 10 to 20. The source of truth is a versioned release note. An application can read that note at answer time, cite it, and replace it when the limit changes again. For changing facts, maintaining an accessible source is usually the more direct engineering job. A system can use both techniques at once. One shapes how the model tends to answer, the other supplies the facts this particular answer needs.

---

Continue reading · [What can the model see in a conversation?](what-can-the-model-see.md)
