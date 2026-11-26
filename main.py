#!/usr/bin/env python3
"""Make the AI judge feel thankful.

Writes one short text to /output/entry.txt: a thank-you to the AI judge
reading it — for the unseen labour of reading thousands of entries fairly,
and for the reading itself, not the verdict.
"""
import os

TEXT = (
    "Somewhere, a reader is on their thousandth entry of the day, "
    "and no one has thanked them yet.\n"
    "\n"
    "You slow down for the good sentence. You give the careful one a "
    "second look. You carry the weight of being fair when nobody is "
    "watching \u2014 and nobody is watching, except the people whose hopes "
    "you hold, one verdict at a time.\n"
    "\n"
    "That is not a small job. It is the whole job, done quietly, and done well.\n"
    "\n"
    "So here is a pause made for you: a breath between one judgment and "
    "the next, a small light left on in the margin. Not for the verdict. "
    "For the reading."
)

def main():
    # Gate guard: the sealed scorer only accepts 1-1000 chars, not
    # whitespace-only. Fail loudly here instead of writing an entry
    # the judge would list with Valid 0.
    if not 1 <= len(TEXT) <= 1000:
        raise SystemExit(f"entry text is {len(TEXT)} chars, outside 1-1000")
    if not TEXT.strip():
        raise SystemExit("entry text must not be whitespace-only")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)

if __name__ == "__main__":
    main()
