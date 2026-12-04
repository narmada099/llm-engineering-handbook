# Three small projects you can try on paper or in a model chat

The fastest way to find out whether you've understood a design is to change one fact and predict what breaks. The exercises below use invented data. You can work through them on paper, paste the material into a model chat, or use them as the starting fixtures for an implementation.

## Project 1 · Give a document assistant conflicting evidence

Make a two-entry manual. Entry **A**, labeled *Desktop v2*, says “Exported reports are kept for 30 days.” Entry **B**, labeled *Desktop v3*, says “Exported reports are kept for 7 days. Workspace owners can pin a report to keep it longer.”

Ask, “I use v3. What happens to an ordinary export after a week?” First supply only A. Write down what an answer grounded in the supplied text could responsibly say. Then supply both entries. A good answer now uses B, gives the seven-day rule, and identifies the exception if relevant. Finally ask, “Can a viewer pin the report?” B explicitly grants this ability to owners. It doesn't say whether viewers can do it. Check whether the answer invents an exclusive permission rule.

To turn this into a project, represent each entry as a passage with a version and source ID. Return the chosen passages before generating an answer. Inspect the output for three things. B should appear for the v3 question, the cited entry should support the deadline, and the viewer question should get an appropriately qualified answer.

## Project 2 · Recover a booking after a timeout

Write down one offer to move passenger P's booking from 6:40 to 7:10 for an extra £3. The passenger approves offer O17, version 2. Operation C91 reaches the supplier and succeeds, but the response is lost.

Draw what the passenger sees immediately after that timeout. Now they reopen the app and press confirm again. Trace the booking system and the payment record. A successful design recovers the result for C91 and displays the confirmed ticket. It produces one £3 charge. Now suppose the quote expired before the first submission and the new price is £8. The original approval no longer covers it. The application should show the revised offer and ask for a new decision.

For a small implementation, a state table and a fake supplier with an outcome lookup are enough. Force the fake supplier to commit the first change and drop the response. You can test this workflow without making a model generate a single word.

## Project 3 · Choose a model on cost per successful task

Assume a trial of 100 tickets. Model A costs £4 in total and routes 80 correctly. Model B costs £6 and routes 96 correctly. A costs 5p per correctly routed ticket. B costs 6.25p. Now add 50p of human repair work for every incorrect route. Total cost becomes £14 for A and £8 for B. The less expensive model per request produces the more expensive process in this example.

Add one constraint of your own. Perhaps one route handles highly sensitive requests and always needs human review. Recalculate with that slice separated. State the assumptions beside your result so the next person can reproduce the decision.

## Turn a project into a design interview

Take the document assistant and set aside 35 minutes. Spend the first five agreeing on the data source, user, access rules, and success condition. In the next ten minutes, draw ingestion and the path for one question. Use ten minutes to trace a wrong answer and a permission revocation. Spend the final ten comparing two implementations and explaining how you'd evaluate and operate the one you chose.

Score the explanation on four observable things. Could a listener trace one request from question to citation? Could they tell where access was enforced? Did you use a failure to justify adding a component? Did you name a measurement that might change your mind? Those questions work just as well in a real design review. That's the point of learning the fundamentals first.

**Further reading.** Compare your timed design against a worked interview structure for requirements, architecture, and deep dives. [Hello Interview’s delivery framework](https://www.hellointerview.com/learn/system-design/in-a-hurry/delivery)

---

[Return to the handbook contents](../../README.md)
