# When should the model call a tool?

“Which rooms are free at noon?” has a precise answer that changes throughout the day. Teaching a model more about meeting rooms won't reveal today's bookings. A calendar service can answer the question if you give it the building, date, and time. **Tool calling** gives the model a way to propose that operation.

The application supplies a tool description and the arguments it accepts. The model might propose a call to `find_rooms` for noon in Building B. Your application resolves the date and timezone, validates the arguments, checks the user's access, and calls the calendar. It then gives the result back to the model to phrase for the user. This division is handy when debugging. You can inspect which operation the model proposed, which operation the app allowed, and what the calendar actually returned.

## Who chooses the next step?

Suppose users can also reserve rooms. In a **workflow**, the application prescribes the sequence. It searches, displays options, accepts the user's selection, and then reserves. Every transition is known in advance. Standard code is a good fit, and a failed reservation has an obvious recovery path.

Now imagine “Find a time next week when the three of us are free, preferably near the workshop.” Some searches will find a match immediately. Others require checking additional days or asking which constraint the user can relax. In an **agent**, the model can choose a next step, inspect the result, and decide whether to take another. This flexibility adds variability, model calls, and occasions for mistakes. Start with a small set of permitted tools, a limit on the number of steps and elapsed time, and a useful response if the search has to stop. A loop earns its place when the next step really does depend on what comes back. [Anthropic’s guide to workflows and agents](https://www.anthropic.com/engineering/building-effective-agents)

## Where does MCP fit?

If three assistants need the same calendar integration, each could implement a different way to discover operations and pass arguments. The **Model Context Protocol (MCP)** gives a host application and external servers a common protocol. A host uses an MCP client for the connection. The server can expose tools, resources, and prompts. For this example, the calendar server might expose a read operation for availability and a separate write operation for a reservation.

The protocol gives the parties a common way to talk. Your host still has to choose which servers and tools it makes available. The calendar still owns access checks and booking rules. For a single internal function, a direct call may be all you need. For several hosts sharing a set of integrations, discovery and a standard interface become much more valuable.

**Further reading.** Trace discovery and invocation in an example with a host, client, and server. [MCP architecture overview](https://modelcontextprotocol.io/docs/learn/architecture)

---

Continue reading · [AI agents and the agent loop](ai-agents.md)
