# The LLM Engineering Handbook

## Start with three core concepts

1. **[What is an LLM?](docs/fundamentals/what-is-a-language-model.md)** How a model uses patterns learned in training to generate a reply, one token at a time.
2. **[What is RAG?](docs/building-blocks/rag.md)** How an application finds relevant evidence and gives it to the model to answer a question.
3. **[What is an AI agent?](docs/building-blocks/ai-agents.md)** How a model chooses a next step, uses a tool, and adapts to the result.

## Full reading path

### Fundamentals

- [Large language models (LLMs)](docs/fundamentals/what-is-a-language-model.md)
- [Tokens and tokenization](docs/fundamentals/what-is-a-token.md)
- [Training, inference, and fine-tuning](docs/fundamentals/when-does-a-model-learn.md)
- [Prompts and the context window](docs/fundamentals/what-can-the-model-see.md)
- [Hallucinations and grounding](docs/fundamentals/why-can-an-answer-be-wrong.md)

### Building blocks

- [Embeddings and search](docs/building-blocks/embeddings-and-search.md)
- [Retrieval-augmented generation (RAG)](docs/building-blocks/rag.md)
- [Prompting and structured outputs](docs/building-blocks/prompts-and-structured-outputs.md)
- [Tool calling, workflows, and MCP](docs/building-blocks/tools-workflows-and-mcp.md)
- [AI agents and the agent loop](docs/building-blocks/ai-agents.md)
- [Evaluation](docs/building-blocks/evaluation.md)

### Worked system designs

- [Design a document assistant with citations](docs/system-design/a-document-assistant.md)
- [Design an assistant that can change a booking](docs/system-design/a-support-agent.md)
- [Design a model gateway](docs/system-design/a-model-gateway.md)

### Implementation choices

- [Build your own, use a framework, or use a managed service](docs/implementation/build-or-integrate.md)
- [Cloud releases and the design choices they affect](docs/implementation/cloud-changes.md)

### Practice

- [Sample projects and interview practice](docs/practice/projects-and-interviews.md)
