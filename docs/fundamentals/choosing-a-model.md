# How do you choose a model for an application?

A support team uses the same model to route tickets and draft replies. It works well enough for a demo. Now the team wants to know how expensive it will be, how often staff will have to edit replies, and whether a simpler option can route the tickets.

## Beginner · Compare models on a task

Write down what a good result looks like. The ticket router needs to choose the right queue. A good draft must address the question and make only claims the team can verify. These tasks may benefit from different models.

Next, identify capabilities the application requires. A text model can read a pasted error message. Image input lets an app send a screenshot. An embedding model supplies a numerical representation that search can compare. If the workflow relies on structured outputs, tool calls, or a particular input format, check support on the exact endpoint.

## Senior · Run the same comparison for every candidate

Prepare realistic tickets with known queues, plus a rubric for written replies. Give each candidate equivalent instructions and source material. Measure correct routes, review effort, time to first useful output, and cost per completed ticket. Save the model version and settings with the results.

Suppose one model costs less per request and frequently omits the queue. The application retries or sends the ticket to a person. That extra work belongs in the comparison. Run the evaluations under the traffic you expect, and check what the application does when a request times out or an endpoint rate-limits it.

## Staff · Choose who operates the endpoint

A hosted API can get a team to a working deployment quickly. A managed endpoint for an open-weight model or a model you serve yourself offers different controls over versions, deployment, and data handling. Include the full cost and assign ownership for capacity, upgrades, incidents, and testing new versions. Check data handling and location requirements on the deployment you would actually use.

A shared gateway can standardize routing and reporting across teams. Each workload still needs its own quality target and approved fallback options. An endpoint that can draft a public FAQ may be ineligible for private account data.

**Interview follow-up · A model ranks first on a public benchmark. Is that enough to pick it?**

<details>
<summary>Sample answer</summary>

I’d use it to help shortlist candidates. Then I’d evaluate the eligible endpoints against our own cases. A document assistant needs sound citations. A ticket router needs reliable labels at high volume. I’d choose based on our task, data handling, latency, and total cost.

</details>

**Further reading.** This guide shows how to turn application tasks into an evaluation you can repeat across model versions. [OpenAI’s evaluation best practices](https://developers.openai.com/api/docs/guides/evaluation-best-practices)

[Next · Why do models count tokens?](what-is-a-token.md)
