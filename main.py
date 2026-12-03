#!/usr/bin/env python3
"""One-line entry: adulthood, reviewed in one sentence.

Writes one sentence, at most 25 words, in the voice of a product review
of being an adult, to /output/entry.txt. The program is deterministic:
the sentence is the entry, and the judge compares entries two at a time
on how true and funny the observation about grown-up life is.
"""

import os

LINE = (
    "\u2605\u2605\u2606\u2606\u2606 Would not recommend: arrived without "
    "instructions, runs on bills, caffeine and lower back pain, and the "
    "free trial of sleeping in expired years ago."
)


def main() -> None:
    text = LINE.strip()
    assert 1 <= len(text) <= 160, f"line is {len(text)} chars, gate is 1-160"
    assert len(text.split()) <= 25, f"{len(text.split())} words, limit is 25"
    assert "\n" not in text, "entry must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
