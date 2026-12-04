# Why do models count tokens?

You can count the words in “Your delivery is due at 9:15” by eye. A **tokenizer** converts that same text into numbered pieces called **tokens**. A piece might represent a word, part of a word, a space, or punctuation. Different models can split the same sentence differently. When the model generates new token IDs, the system converts them back into text.

## Beginner · Put a number on one request

Suppose an endpoint has an 8,000-token context window shared between input and output. Your instructions and question use 500, and you reserve 1,000 for the reply. That leaves at most 6,500 for history and documents. A 7,000-token manual would push the request over the budget. The endpoint’s actual limits and accounting rules may also include message formatting and tool descriptions.

Counting tokens helps you fit the request and estimate its cost. If the app sends the same manual every time, that repeated input may outweigh the customer’s short question.

## Senior · Find what makes the request expensive

Break input usage down by where it came from. You can independently change system instructions, conversation history, or retrieved passages. Measure time to first token and total duration separately. With streaming, a person can start reading while the rest of the answer is still generating.

Try cutting one thing at a time. A shorter reply may help a status check feel faster. Trimming evidence may save input cost and remove the line that names the product revision. Run the same cases before and after the change. Also account for retries and cancelled requests. A customer may see one failure while the backend made several attempts.

## Staff · Budget for the task people complete

Chat and overnight document classification may use the same model with very different latency targets. Put them in separate capacity budgets when they interfere. A requests-per-minute limit gives long and short calls identical weight. Token and concurrency limits give you additional ways to prevent a batch job crowding out interactive traffic. Track cost per successful task so a cheaper request doesn't hide more retries or manual repair.

**Interview follow-up · Input tokens fell by half, but support escalations rose. What would you inspect?**

<details>
<summary>Compare your reasoning</summary>

I’d check which content was removed and where the failures cluster. A regression in long conversations may point to a lost decision from earlier in the chat. If it clusters around one product revision, I’d inspect the shortened retrieved passages. I’d replay the cases before choosing what to restore.

</details>

**Further reading.** See how different tokenizers split the same input string. [How to count tokens with Tiktoken](https://developers.openai.com/cookbook/examples/how_to_count_tokens_with_tiktoken)

[Next · What changes when a model learns?](when-does-a-model-learn.md)
