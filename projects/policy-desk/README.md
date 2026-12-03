# Run the Folio Lane policy desk

You are at the returns counter of a fictional paper shop. A receipt gives you the facts about a purchase. A two-page policy gives you the rules. This lab lets you inspect exactly which rules a small search program puts in a model's input.

Use Python 3.8 or newer. The commands run from the root of this repository, using only Python's standard library and the included files. On Windows, you can substitute `py` for `python3`.

1. **Read the first request.** Run `python3 projects/policy-desk/demo.py`. Find the clearance heading at the bottom. Can you determine the deadline from this passage?
2. **Keep each heading with its rule.** Run `python3 projects/policy-desk/demo.py --split section`. The receipt and question stay the same. The selected passage now includes “7 days from purchase.”
3. **Try the gift receipt.** Run `python3 projects/policy-desk/demo.py --case gift --split section`. Then add `--top 2`. Check which passage supplies the deadline and which one establishes that a gift receipt is accepted.
4. **Check all five receipts.** Run the three commands below. Four questions have answers in the policy. The fifth asks about an engraving fee and needs a human check for an unsupported answer.

```sh
python3 projects/policy-desk/demo.py --evaluate
python3 projects/policy-desk/demo.py --evaluate --split section
python3 projects/policy-desk/demo.py --evaluate --split section --top 2
```

Expect complete evidence for **3/4**, **3/4**, and **4/4** answerable cases, respectively. The output also names the receipt that failed. The checker looks for short, hand-picked pieces of evidence in the returned text. It measures retrieval on this desk copy. Changing the wording of a rule can require updating the fixture.

**To try generation**, run a single case, then paste its full printed prompt into a fresh chat with a model of your choice. Inspect the answer and its cited passage. Repeat in another fresh chat after changing the split. The local script prints the prompt without making a network call. Generated answers will vary. For the `engraving` case, check whether the model tells the customer that the policy gives no rule about the fee.

## Change the experiment

- Edit the boundary or wording in the [shop policy](shop-policy.md). The HTML comment marks the physical page break.
- Read the [receipts and answer key](desk-cases.json). The search code sees the question. Only the evaluation step reads the expected evidence, and the answer key is for human review.
- Inspect [the search program](demo.py). It ranks passages by shared keywords and keeps ties in document order. There are no embeddings, hosted indexes, or model credentials to configure.

[Read the design walkthrough](../../docs/guided-builds/the-missing-seven-days.md)
