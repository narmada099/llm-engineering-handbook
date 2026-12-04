# Design a model gateway for an application with a latency budget

Three product teams call a model API. One streams short suggestions, one writes long reports, and one classifies documents overnight. They share a provider quota. On Monday, report generation slows the suggestions to a crawl. A gateway is worth building if it gives these teams a common place to enforce budgets, isolate workloads, and see why a request waited.

Before drawing the gateway, separate the user experiences. Someone waiting for a suggestion cares about **time to first token** and whether the suggestion finishes while it is still useful. A report reader may care about total completion time. A nightly batch job can queue for minutes. Measure a percentile such as p95 for the interactive path so a fast average can't hide a poor experience for one in twenty requests.

## Put numbers on the queue

For an illustrative workload, suppose 100 interactive requests arrive per minute and each uses 1,000 input tokens and 200 output tokens. That's 100,000 input and 20,000 output tokens per minute before retries. A batch of 100 long reports could consume far more capacity than 100 suggestions. A requests-per-minute counter alone won't reserve enough capacity. Budget tokens as well, put background work in a separate queue, and cap per-tenant concurrency.

A simple first path is application → authenticated gateway → approved model endpoint. On arrival, the gateway records the task type and remaining deadline, checks quota, applies the task's model policy, and forwards the request. The app receives a stream when its endpoint supports streaming. Log queue time, time to first token, final latency, input and output usage, model version, and outcome. A slow first token with a fast generation rate points to a different investigation than a quick first token followed by a very long answer.

## What can a fallback safely do?

If the first endpoint is unavailable before output begins, a fallback can help. Confirm that the second endpoint is allowed to handle this tenant's data, supports the required output format or tools, and has passed the same task evaluations. Budget any retry inside the original deadline. Once you've streamed half a sentence, silently appending text from another model can produce a misleading answer. End that stream explicitly and let the caller request a fresh response.

Exact-response caching helps for repeated, stable requests that are safe to reuse. A cache key needs everything that can change the answer, including model and prompt versions, permission scope, source revision, and generation settings. For private or rapidly changing tasks, disabling shared response caching can be the simplest correct choice. Provider prefix caching is a different mechanism. It can reuse work on a shared input prefix while generating a fresh answer.

## When would you serve a model yourself?

A hosted endpoint is a practical first choice for uneven traffic and a small team. A self-hosted open-weight model can make sense for deployment constraints or sustained use that supports the operating cost. Understand the serving work you take on. The runtime processes input tokens, then produces output tokens incrementally. Batching requests can improve throughput while increasing wait time. Lower-precision weights can reduce memory use, with quality and performance that need measuring on the target hardware. A serving engine such as vLLM provides an API endpoint for supported models. Your team still owns capacity, upgrades, health checks, and failure recovery. [vLLM serving documentation](https://docs.vllm.ai/en/latest/serving/online_serving/)

Roll out a new model on a small traffic slice after offline evaluation. Compare quality, tail latency, cost per successful task, and errors against the current path. Keep a versioned route you can switch back to. A cheaper model that needs two retries for routine requests may cost more per usable answer.

**Interview follow-up.** The dashboard shows average latency improved while users report more timeouts. Break the results down by workload and percentile, then separate queue wait from model processing. You may have improved the batch average by taking capacity away from the people typing.

**Further reading.** See how a real gateway represents model backends, request routing, and token-based rate limiting. [Agent Router concepts](https://theagentrouter.ai/docs/concepts/)

---

Continue reading · [Build it yourself, use a framework, or use a managed service?](../implementation/build-or-integrate.md)
