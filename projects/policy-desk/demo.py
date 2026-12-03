"""Inspect the evidence a shop assistant would receive. Uses only the standard library."""

import argparse
from dataclasses import dataclass
import json
from pathlib import Path
import re


HERE = Path(__file__).resolve().parent
PAGE_BREAK = "<!-- page break -->"
STOP_WORDS = set(
    "a after and any are as at can do for from get have how i if in is it many "
    "my of on or should the to what when".split()
)


@dataclass
class Passage:
    label: str
    text: str


def split_policy(policy, strategy):
    if strategy == "page":
        return [
            Passage(f"page {number}", page.strip())
            for number, page in enumerate(policy.split(PAGE_BREAK), start=1)
            if page.strip()
        ]

    # A level-two heading owns all text up to the next such heading, even across pages.
    continuous = policy.replace(PAGE_BREAK, "")
    sections = re.findall(r"^## ([^\n]+)\n(.*?)(?=^## |\Z)", continuous, re.M | re.S)
    return [
        Passage(heading, f"## {heading}\n\n{body.strip()}")
        for heading, body in sections
    ]


def keywords(text):
    return set(re.findall(r"[a-z0-9]+", text.lower())) - STOP_WORDS


def retrieve(question, passages, top):
    query = keywords(question)
    scored = [(len(query & keywords(p.text)), p) for p in passages]
    # Stable sorting keeps policy order when two passages have the same score.
    scored.sort(key=lambda item: item[0], reverse=True)
    return [p for score, p in scored if score > 0][:top]


def model_prompt(case, passages):
    sources = "\n\n".join(f"[{p.label}]\n{p.text}" for p in passages)
    return (
        "Answer the customer using only the supplied policy and receipt. "
        "Cite the passage label for each policy claim. If the evidence is incomplete, "
        "say what is missing.\n\n"
        f"Receipt: {case['receipt']}\nQuestion: {case['question']}\n\n"
        f"Policy evidence:\n{sources or '(No matching passages.)'}"
    )


def evaluate(cases, passages, top):
    hits = 0
    scored = 0
    for name, case in cases.items():
        selected = retrieve(case["question"], passages, top)
        labels = ", ".join(p.label for p in selected) or "(none)"
        if case["evidence"]:
            context = "\n".join(p.text for p in selected).casefold()
            covered = all(fact.casefold() in context for fact in case["evidence"])
            hits += int(covered)
            scored += 1
            result = "HIT" if covered else "MISS"
        else:
            result = "MANUAL"
        print(f"{name:<10} {result:<6} {labels}")
    print(f"Complete evidence: {hits}/{scored} answerable cases.")


def positive_count(value):
    count = int(value)
    if count < 1:
        raise argparse.ArgumentTypeError("choose at least one passage")
    return count


def main():
    cases = json.loads((HERE / "desk-cases.json").read_text(encoding="utf-8"))
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--case", choices=cases, default="clearance")
    mode.add_argument("--evaluate", action="store_true", help="check evidence for all receipts")
    parser.add_argument("--split", choices=("page", "section"), default="page")
    parser.add_argument("--top", type=positive_count, default=1, help="maximum passages to return")
    args = parser.parse_args()
    policy = (HERE / "shop-policy.md").read_text(encoding="utf-8")
    passages = split_policy(policy, args.split)
    if args.evaluate:
        evaluate(cases, passages, args.top)
    else:
        case = cases[args.case]
        print(model_prompt(case, retrieve(case["question"], passages, args.top)))


if __name__ == "__main__":
    main()
