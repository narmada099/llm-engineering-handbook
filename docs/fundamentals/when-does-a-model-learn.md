# What changes when a model learns?

Tell an assistant to use British spelling and it may write *colour* in its next reply. The answer changed because the app supplied a new instruction. The model’s learned parameters can stay fixed.

**Training** changes those parameters. **Inference** uses a trained model to produce an output for an input. That distinction matters when a team says it wants to “teach the model our product.”

## Beginner · Change the request or change the source?

Imagine your team needs release notes written in a consistent house style. It also wants the assistant to answer questions about a release published this morning.

For the house style, put the desired format and an example in the prompt. You can edit the example and immediately try another request. For the morning release, give the assistant the new release note at answer time. If the feature limit changes tomorrow, the team can update the source and the customer can check the citation.

| You need | First approach to try |
| --- | --- |
| A consistent answer format | Define the output and provide examples. |
| The latest product limits | Read from a maintained source at request time. |
| An exact account balance | Query the billing service. |
| A repeated behavior that still misses a measured quality bar | Evaluate whether fine-tuning can help. |

## Senior · Decide whether to fine-tune

**Fine-tuning** trains an existing model further on examples of the behavior you want. It adds a training dataset and a model version to operate. Keep a set of examples aside that you won't use to write prompts or train the model. Compare the current system with the tuned one on those cases.

If a prompt example already produces the format consistently, it might be all you need. If the model keeps omitting a required section on varied inputs despite good instructions and validation, a tuning trial could be worthwhile. Measure omissions, editing work, and operating cost, including on unfamiliar inputs.

## Staff · Give facts and behavior clear owners

Product teams maintain versioned information. The team responsible for the assistant can track prompts, datasets, evals, and model choices. A stale feature limit is easier to diagnose when you can see the source version. A missing section is easier to diagnose when you know exactly which instructions and model were used. Keep enough version history to compare a change and reverse it when necessary.

**Interview follow-up · Should we fine-tune every time the support handbook changes?**

<details>
<summary>Sample answer</summary>

I’d update the source and test that the application finds and cites the new revision. I’d consider fine-tuning if the model repeatedly failed a defined task even when the correct material was already in its input.

</details>

**Further reading.** OpenAI’s optimization guide walks through using evals, prompting, and fine-tuning to improve an application. [Model optimization](https://developers.openai.com/api/docs/guides/model-optimization)

[Next · What can the model see?](what-can-the-model-see.md)
