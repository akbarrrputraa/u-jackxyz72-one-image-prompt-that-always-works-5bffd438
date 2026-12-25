"""One Image Prompt That Always Works.

make.fun bounty entry: writes a two-line text to /output/entry.txt.
Line one is a reusable image-generation prompt (a [subject] slot in a
fixed, believable scene); line two names the one concrete visual
detail the prompt forces. The whole file stays within the gate's
140 characters. Stdlib only, fully deterministic.
"""

import os

PROMPT = (
    "[subject] at a scarred wood table by a rain-streaked window, "
    "soft dawn side light, one chipped enamel mug beside it"
)
DETAIL = "a chipped enamel mug"


def main():
    text = PROMPT + "\n" + DETAIL
    if not 1 <= len(text) <= 140:
        raise ValueError("entry must be 1-140 characters, got %d" % len(text))
    if text.count("\n") != 1:
        raise ValueError("entry must be exactly two lines")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(text)


if __name__ == "__main__":
    main()
