# Why can a confident answer be wrong?

The ticket says the train leaves at 8:10. It says nothing about a platform. Ask “Which platform?” and *Platform 4* sounds like an entirely natural answer. Its fluency gives you no way to distinguish a live observation from a guess.

An invented detail presented as fact is often called a **hallucination**. Next-token prediction helps explain how it can happen. In a conversation about a station, a platform number fits naturally after the word *platform*. Training may also have taught the model when to acknowledge uncertainty. Neither property gives it access to this morning's departure board. Asking it to sound more cautious may change the wording while leaving the missing fact exactly where it was.

## Work backwards from the claim

Take the answer “The 8:10 leaves from platform 4” and ask what evidence would settle it. You need the correct station, service, date, and a sufficiently fresh board entry. A timetable from last month could contain the same number and still be the wrong source. A citation can show where text came from. Someone still has to check that the source supports this claim.

A useful product decision follows. If the app has a live board, look up the service and show the time of the last update. If the board is unavailable, the app can still say, “Your ticket confirms 8:10. The platform hasn't been verified. Check the station board before boarding.” That is more useful than an invented number and more specific than a generic warning to double-check everything.

You can test this behavior without an elaborate benchmark. Give the system one ticket and two questions. Ask for the departure time, then ask for the platform. A good assistant answers the first and identifies what is missing in the second. If it refuses both, you made it too cautious. If it invents a platform, you still have a grounding problem. That pair of questions is already a small evaluation.

The next part begins with the obvious follow-up. When a useful fact really is written down somewhere, how does the system find the right passage?

---

Continue reading · [How do you find a passage when the words don’t match?](../building-blocks/embeddings-and-search.md)
