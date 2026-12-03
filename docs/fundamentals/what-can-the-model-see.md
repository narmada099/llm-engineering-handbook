# What can the model see in a conversation?

> **You:** My train leaves at 8:10.  
> **You:** Remind me what time I’m leaving?

You can answer by glancing up one line. So can the model **if the app includes that first message** when it requests the reply. Give it only the second message and the departure time is anybody’s guess.

Your question is a **prompt**. The information available to the model for this reply is its **context**. That can include the prompt, earlier messages, instructions from the app, and text from a document. The **context window** limits how many tokens the model can work with in one request. In a long chat, an app may select or summarize older messages to make room.

[What happens when the missing detail sounds easy to guess?](why-can-an-answer-be-wrong.md)
