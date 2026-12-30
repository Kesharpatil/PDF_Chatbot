"""Compare two chunk sizes on questions whose answers you know.

    python evaluate.py sample_manual.pdf questions.json
    python evaluate.py notes.pdf my_questions.json --answers   # also run the model
"""
import argparse
import json
import re

import ragchat


def norm(text):
    return re.sub(r"\s+", " ", text.lower().replace(",", ""))


def has(text, phrase):
    """Whole-word match, so that '5' does not match inside '45'."""
    return re.search(rf"(?<!\w){re.escape(norm(phrase))}(?!\w)", norm(text)) is not None


parser = argparse.ArgumentParser()
parser.add_argument("pdf")
parser.add_argument("questions")
parser.add_argument("--sizes", type=int, nargs="+", default=[100, 400])
parser.add_argument("-k", type=int, default=3)
parser.add_argument("--embedder", choices=["bge", "hash"], default="bge")
parser.add_argument("--answers", action="store_true", help="also ask the model")
args = parser.parse_args()

with open(args.questions, encoding="utf-8") as f:
    questions = json.load(f)

summary = []
for size in args.sizes:
    index = ragchat.build_index(args.pdf, size, size // 6, args.embedder)
    found = correct = words = 0
    print(f"\n=== {size}-word chunks ({len(index['chunks'])} chunks) ===")
    for n, q in enumerate(questions, 1):
        hits = ragchat.retrieve(index, q["question"], args.k)
        context = " ".join(h["text"] for h in hits)
        words += len(context.split())
        ok = has(context, q["answer"])
        found += ok
        line = f"{n:>2}. retrieved {'yes' if ok else 'NO '}"
        if args.answers:
            reply = ragchat.answer(q["question"], hits)
            right = has(reply, q["answer"])
            correct += right
            line += f"  answered {'yes' if right else 'NO '}  {reply[:90]!r} {ragchat.sources(reply, hits)}"
        print(line + f"  | {q['question']}")
    row = (f"{size:>5} words: answer in top {args.k} for {found}/{len(questions)}, "
           f"{words // len(questions)} words sent per question")
    if args.answers:
        row += f", model correct {correct}/{len(questions)}"
    summary.append(row)

print("\n" + "\n".join(summary))
