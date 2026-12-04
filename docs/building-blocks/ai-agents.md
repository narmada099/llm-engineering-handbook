# What is an AI agent?

An **LLM agent** is a system in which a language model can choose the next step toward a goal, use an available tool through the application, and decide what to do after seeing the result. The model might answer, ask the user for clarification, or request another action. The application defines which actions are available and when the run must stop.

## What makes it an agent?

Consider “Find a room for twelve people to join a video call at noon. If none is free, suggest the nearest available time.” The room directory tells us Fern has the equipment. It tells us nothing about today's bookings. The app gives the model access to two read operations, one for matching rooms and one for calendar availability.

| Step | What comes back | What the agent can decide |
| --- | --- | --- |
| Look up rooms with enough seats and a camera. | Fern and Oak qualify. | Check those calendars for noon. |
| Check noon availability. | Both rooms are busy. | Look for the nearest opening, as the user requested. |
| Check nearby times. | Fern is free at 12:30. | Offer Fern at 12:30 and stop. |

The interesting moment is the second row. If Oak had been free, the model could have answered immediately. The tool result changes what it does next. In a **fixed workflow**, the developer can write those branches explicitly. That's often simpler for a stable rule like “try noon, then find the next opening.” An agent earns its extra complexity when requests vary enough that the app benefits from choosing different tools or different sequences at runtime. One model call that always invokes the same lookup can be implemented as a workflow.

## Who actually takes the action?

A tool call is a proposal with arguments. The application checks the arguments and the user's permissions, executes the operation, and supplies the result. “Suggest a room” ends with a suggestion. Booking it would require a request or approval that covers the room and time. If availability can't be verified within the run's time or step limit, the agent can report what it found and what is still unknown.

You can implement the loop with a set of permitted functions, a record of the results, and a stopping rule. A framework such as LangGraph helps when a run needs persistent state or must pause for approval and resume later. Evaluate the sequence as well as the prose. Did the system check a live calendar, respect the user’s request, and stop after it had an answer? [LangGraph’s pause and resume guide](https://docs.langchain.com/oss/python/langgraph/interrupts)

An agent can use retrieval as one of its tools. A document assistant that always retrieves passages and then writes an answer is doing RAG. Giving the model responsibility for choosing its next step introduces the agent loop. The two ideas can be used together. [Worked design for an assistant that takes action](../system-design/a-support-agent.md)

**Further reading.** Compare workflows with agents using graduated patterns, from routing and parallel work to tool-driven loops. [Anthropic’s Building effective AI agents](https://www.anthropic.com/research/building-effective-agents)

---

Continue reading · [Design a booking assistant that can take action](../system-design/a-support-agent.md)
