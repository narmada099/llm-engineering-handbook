# What is a large language model (LLM)?

A **large language model (LLM)** is a model trained on large amounts of text that can generate language one **token** at a time. A token is a small unit of text, sometimes a word and sometimes just part of one. When you ask a model to explain a paragraph, translate it, or draft an email, it uses what it learned during training together with the words in your request to construct a reply.

## How does it put an answer together?

Type “The best way to get across the river is by” and stop. *Boat* would be a reasonable continuation. So would *ferry*. Now put “The bridge reopened this morning” just before that sentence. Suddenly *bus* sounds reasonable too. You changed the text leading up to the gap, and that changed which answers fit.

At each step, the model estimates how likely different next tokens are, selects one, and repeats with the new token included. The learned numbers that shape these estimates are called **parameters**. The word *large* refers to the model’s scale. There is no single parameter count at which a language model earns the name.

## From completing a sentence to answering a question

Suppose you ask, “Rewrite ‘The lift is currently inoperative’ for a sign on the ground floor.” A good answer might be *Lift out of order*. The model has to work out that *lift* means an elevator, preserve the meaning, and choose words that fit a sign. As it generates the answer, each piece it has chosen becomes part of the input for the next choice. After *Lift out*, the range of sensible continuations is quite narrow.

Many modern language models use a **transformer**. One part of a transformer, **attention**, allows the representation of one piece of text to draw on other relevant pieces. In our example, *ground floor* helps resolve the meaning of *lift*, and *for a sign* helps determine the length and tone. You can follow the rest of this handbook with that intuition. [Hugging Face’s explanation of transformers](https://huggingface.co/learn/llm-course/en/chapter1/4)

Why might you get *Lift out of service* on a second attempt? Several continuations fit. A generation setting called *temperature* can make lower-probability choices more or less likely. A lower setting often makes the wording more consistent. It can't tell you whether the lift is actually broken.

Now change the question to “Is the lift working this morning?” The model still knows how to form a perfectly good English answer. The job has changed, though. Writing the sign required language skill. Reporting the lift's current condition requires an observation. Somebody has to supply it. Much of LLM engineering consists of deciding what information and capabilities an application should put around the model.

Before we get to the application, look more closely at that first operation. What, exactly, is one piece of text?

---

Continue reading · [Why does a model count tokens?](what-is-a-token.md)
