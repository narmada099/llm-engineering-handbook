# What does a language model actually do?

Type “The best way to get across the river is by” and stop. *Boat* would be a reasonable next word. So would *ferry*. Now put “The bridge reopened this morning” just before that sentence. Suddenly *bus* sounds reasonable too. You changed what came before the gap, and that changed what would make sense after it.

A **language model** learns to estimate which pieces of text are likely to come next. A **large language model**, or **LLM**, does this with many learned numerical values called parameters. The word *large* refers to the scale of the model. There is no single parameter count at which a language model earns the name. A model used for chat can use the instructions, question, and text already generated to produce a reply, one small piece at a time. That's how the same basic operation can produce a translation, a summary, or a line of dialogue. The text leading into the answer sets a different task in each case.

## From completing a sentence to answering a question

Suppose you ask, “Rewrite ‘The lift is currently inoperative’ for a sign on the ground floor.” A good answer might be *Lift out of order*. The model has to work out that *lift* means an elevator, preserve the meaning, and choose words that fit a sign. As it generates the answer, each piece it has chosen becomes part of the input for the next choice. After *Lift out*, the range of sensible continuations is quite narrow.

Many modern language models use a **transformer**. One part of a transformer, **attention**, allows the representation of one piece of text to draw on other relevant pieces. In our example, *ground floor* helps resolve the meaning of *lift*, and *for a sign* helps determine the length and tone. You can follow the rest of this handbook with that intuition. [Hugging Face’s explanation of transformers](https://huggingface.co/learn/llm-course/en/chapter1/4)

Why might you get *Lift out of service* on a second attempt? Several continuations fit. A generation setting called *temperature* can make lower-probability choices more or less likely. A lower setting often makes the wording more consistent. It can't tell you whether the lift is actually broken.

Now change the question to “Is the lift working this morning?” The model still knows how to form a perfectly good English answer. The job has changed, though. Writing the sign required language skill. Reporting the lift's current condition requires an observation. Somebody has to supply it. Much of LLM engineering consists of deciding what information and capabilities an application should put around the model.

Before we get to the application, look more closely at that first operation. What, exactly, is one piece of text?

---

Continue reading · [Why does a model count tokens?](what-is-a-token.md)
