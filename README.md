# The LLM Engineering Handbook

A guide to building the software around language models. Follow a request from the screen to the model, then see what changes when the app needs current data, takes an action, or has to work in production.

Start with [What is an LLM?](docs/fundamentals/what-is-a-language-model.md), jump to [What is RAG?](docs/building-blocks/rag.md), or look up [What is an AI agent?](docs/building-blocks/ai-agents.md).

## LLM application fundamentals

1. [What is a large language model?](docs/fundamentals/what-is-a-language-model.md)
2. [How do you choose a model for an application?](docs/fundamentals/choosing-a-model.md)
3. [Why do models count tokens?](docs/fundamentals/what-is-a-token.md)
4. [What changes when a model learns?](docs/fundamentals/when-does-a-model-learn.md)
5. [What can the model see in a conversation?](docs/fundamentals/what-can-the-model-see.md)
6. [Why can a confident answer be wrong?](docs/fundamentals/why-can-an-answer-be-wrong.md)
7. [How do you make an LLM reply usable by software?](docs/building-blocks/prompts-and-structured-outputs.md)

## RAG and evaluation

1. [What is retrieval-augmented generation?](docs/building-blocks/rag.md)
2. [How do you find a passage when the words don’t match?](docs/building-blocks/embeddings-and-search.md)
3. [What should a searchable passage contain?](docs/building-blocks/rag-ingestion.md)
4. [How do you evaluate an LLM application?](docs/building-blocks/evaluation.md)
5. [Worked design · A support assistant that cites the right article](docs/system-design/a-document-assistant.md)

In these chapters, **Beginner** explains the idea, **Senior** works through a production failure or design choice, and **Staff** considers how the system changes as more users or teams rely on it. Try the interview follow-up before opening the sample answer. Each chapter recommends one further reading source.

## Tools, agents, and system design

- [Tool calling, workflows, and MCP](docs/building-blocks/tools-workflows-and-mcp.md)
- [AI agents and the agent loop](docs/building-blocks/ai-agents.md)
- [Design a booking assistant that can take action](docs/system-design/a-support-agent.md)
- [Design a model gateway](docs/system-design/a-model-gateway.md)
- [Build, integrate, or buy](docs/implementation/build-or-integrate.md)
- [Cloud releases and the decisions they affect](docs/implementation/cloud-changes.md)
- [Projects and interview practice](docs/practice/projects-and-interviews.md)
