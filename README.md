# The LLM Engineering Handbook

If you’ve ever changed a prompt three times and still wondered why the answer was wrong, this handbook starts one step earlier. What did the model learn? What did your application actually send? What would count as evidence that the answer improved?

Read from the beginning for a guided introduction, or open a worked design and follow one request from start to finish. The exercises use small invented inputs you can inspect by hand.

## Fundamentals

Begin here if you’ve used a chat assistant and want to understand what happens inside one request.

1. [What does a language model actually do?](docs/fundamentals/what-is-a-language-model.md)
2. [Why does a model count tokens?](docs/fundamentals/what-is-a-token.md)
3. [When does a model learn?](docs/fundamentals/when-does-a-model-learn.md)
4. [What can the model see in a conversation?](docs/fundamentals/what-can-the-model-see.md)
5. [Why can a confident answer be wrong?](docs/fundamentals/why-can-an-answer-be-wrong.md)

## Building blocks

Give the model a source, an output format, a tool, and a way to tell whether the result is any good.

6. [How do you find a passage when the words don’t match?](docs/building-blocks/embeddings-and-search.md)
7. [What makes a prompt useful to an application?](docs/building-blocks/prompts-and-structured-outputs.md)
8. [When should the model call a tool?](docs/building-blocks/tools-workflows-and-mcp.md)
9. [How would you know the new version is better?](docs/building-blocks/evaluation.md)

## Worked system designs

Trace one request through a complete system. Each design starts small and follows a failure that changes the architecture.

10. [Design a document assistant that can show its sources](docs/system-design/a-document-assistant.md)
11. [Design a support assistant that can change a booking](docs/system-design/a-support-agent.md)
12. [Design a model gateway for an application with a latency budget](docs/system-design/a-model-gateway.md)

## Implementation choices

Compare the pieces you could own with frameworks and managed services that can take over part of the work.

13. [Build it yourself, use a framework, or use a managed service?](docs/implementation/build-or-integrate.md)
14. [Which cloud announcements should change your design?](docs/implementation/cloud-changes.md)

## Practice

Try three small projects and a timed design exercise. Each includes enough material to check your own reasoning.

15. [Three small projects you can try on paper or in a model chat](docs/practice/projects-and-interviews.md)
