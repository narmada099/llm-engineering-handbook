# Which cloud announcements should change your design?

A launch deserves space in an engineering handbook when it changes a decision. Keep the date and primary announcement beside the design it affects. That way someone preparing an architecture six months later can see both what became possible and what they still need to verify.

**April 6, 2026 · Metadata search in Google Cloud RAG Engine.** Google documented support for defining a metadata schema, attaching metadata to files in a corpus, and filtering retrieved contexts. For the versioned document assistant, that gives the prototype a concrete experiment. Tag two revisions with their product version, ask the same question with a version filter, and inspect the passages returned. A version tag can narrow the search. Authorization still needs a trusted decision about which files this reader may see. [Google Cloud release notes](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/release-notes#April_06_2026)

**June 17, 2026 · Amazon Bedrock Managed Knowledge Base.** AWS announced general availability of a fully managed option covering ingestion, storage, and retrieval. For the document assistant, this can move the connectors, storage, and retrieval infrastructure into the service. That changes the prototype you should run. Import a current and superseded document, change one, and time how long the intended revision takes to appear in search. Also test a reader whose access was revoked. Those observations tell you more about fit than a checklist of supported connectors. [AWS launch announcement](https://aws.amazon.com/about-aws/whats-new/2026/06/amazon-bedrock-managed-knowledge-base/)

**November 10, 2026 · Amazon Bedrock AgentCore Web Search API.** AWS announced general availability of a direct web search API. Web search had already been available through an MCP tool on AgentCore Gateway. The direct API gives an app with an existing workflow another way to get results. For an assistant answering questions about public software releases, you could call search from your service, restrict the sources you trust, and inspect the results before generating the answer. For an assistant answering questions about an unpublished internal runbook, the missing source is still the internal repository. [AWS launch announcement](https://aws.amazon.com/about-aws/whats-new/2026/11/amazon-bedrock-agentcore-web-search-api/)

**A question to carry into the next launch.** Draw a line around the box that the service would take over in your architecture. Write down the input you would give it, the output you need back, and the failure case you'll test. Check current regional availability, limits, pricing, and release status when you actually select a service. A dated announcement records what changed. A trial with your own questions shows whether the change helps.

**Further reading.** See how a primary release log records availability and the components affected by a change. [Amazon Bedrock AgentCore release notes](https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/release-notes.html)

---

Continue reading · [Three small projects you can try on paper or in a model chat](../practice/projects-and-interviews.md)
