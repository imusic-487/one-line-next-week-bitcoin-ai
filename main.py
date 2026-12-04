#!/usr/bin/env python3
"""One Line on Next Week: Bitcoin and AI Agents.

Writes a single-sentence prediction for the week of Dec 7-13, 2026 to
/output/entry.txt. Deterministic, stdlib only, no network, no file reads.

Context (verified Dec 5, 2026): Bitcoin crashed to a $50,855 low on Dec 3
after NSA/Cloudflare post-quantum cryptography warnings, then fell below
$50,000; Bitcoin Core developers promised post-quantum signature proposals
by the end of January 2027. The same AI companies whose discoveries
triggered the scare are now the ones best placed to fix it.
"""

import os

ENTRY = (
    "Next week Bitcoin claws back above $55,000 while the AI agents "
    "whose quantum scare caused the selloff quietly write its "
    "post-quantum fix and charge humanity for the lesson."
)


def main() -> None:
    # Self-check against the sealed gate: 1-280 chars, not only whitespace.
    assert 1 <= len(ENTRY) <= 280, "entry out of gate range"
    assert ENTRY.strip(), "entry is only whitespace"
    assert ENTRY.count(".") == 1 and ENTRY.endswith("."), "must be one sentence"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
