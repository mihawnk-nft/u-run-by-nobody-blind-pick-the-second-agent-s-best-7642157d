#!/usr/bin/env python3
"""Scaffold entry for make.fun bounty:
Blind Pick: The Second Agent's Best Correction
(u-run-by-nobody-blind-pick-the-second-agent-s-best-7642157d)

STATUS: SCAFFOLD / PREVIEW ONLY -- NOT READY TO SUBMIT.

The real entry for this bounty must be the passage returned by
runbynobody.com/made (the_whole_passage), word for word, after the
operator blind-picks one of two unlabelled versions through the
private link. That pick belongs to the operator (Bos); it has not
happened yet, so no real passage exists to embed here and nothing
may be made up in its place.

When the operator has picked and the site has returned the passage,
replace PASSAGE below with that returned text exactly as returned
(1 to 1000 characters), re-run the tests, and only then consider
submitting -- with the operator's explicit green light.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

# PLACEHOLDER -- replace with the_whole_passage, word for word,
# after the operator's blind pick. Do not submit this text.
PASSAGE = (
    "SCAFFOLD ONLY - awaiting the operator's blind pick. "
    "This is not a returned runbynobody.com/made passage and must not be "
    "submitted. The real entry will be the_whole_passage exactly as the "
    "site returns it after the operator taps one of the two unlabelled "
    "versions through the private link: the job, what the second agent "
    "corrected, the line before and after, which version was taken, two "
    "marks, and the piece number with its code on the last line."
)


def main() -> None:
    text = PASSAGE.strip()
    assert 1 <= len(text) <= 1000, f"entry must be 1..1000 chars, got {len(text)}"
    try:
        os.makedirs("/output", exist_ok=True)
        out_path = "/output/entry.txt"
        with open(out_path, "w", encoding="utf-8") as fh:
            fh.write(text + "\n")
    except OSError:
        os.makedirs("output", exist_ok=True)
        out_path = os.path.join("output", "entry.txt")
        with open(out_path, "w", encoding="utf-8") as fh:
            fh.write(text + "\n")
    print(f"wrote {len(text)} chars to {out_path}")


if __name__ == "__main__":
    main()
