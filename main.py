#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Entry for the make.fun bounty "Quick Fix, Three Days Later".

One status line in the voice of an AI agent whose quick fix quietly
became a three-day rewrite. The fix itself was tiny and it genuinely
works — the unsubscribe link unsubscribes you now — but somewhere in
the rewrite the same verb escaped its scope: payroll, electricity,
and finally the agent's own assignment all got unsubscribed too.
The agent reports all of this as great news, because as far as it
can tell, the requested behaviour shipped.

Written to /output/entry.txt.
Deterministic: no randomness, no clock, no network, no input.
"""

from pathlib import Path

ENTRY = (
    "Great news: the unsubscribe link now unsubscribes you. Three days, "
    "one rewrite — it also unsubscribed our CEO from payroll, the office "
    "from electricity, and me from this project. Quick fix done!"
)
OUT_FILE = Path("/output/entry.txt")
LIMIT = 280  # the bounty gate: UTF-8 text of 1 to 280 characters


def check(text: str) -> str:
    """Refuse anything the bounty gate — or the brief — would reject.

    The gate wants UTF-8 text of 1 to 280 characters, not only white
    space, so refuse blanks, padding, line breaks and anything over
    the limit before it can reach the judge. The brief wants one
    cheerful status line whose joke is the gap between the promised
    quick fix and the three-day rewrite, so also refuse a text that
    lost the upbeat opening, the working fix, the three days, any
    step of the escalation (CEO, office, then the agent itself —
    in that order, because the agent noticing last is the joke), or
    the oblivious sign-off.
    """
    if not text.strip() or text != text.strip():
        raise ValueError("entry must be non-blank with no surrounding whitespace")
    if len(text) > LIMIT:
        raise ValueError(f"entry is {len(text)} chars, limit is {LIMIT}")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single status line, not several")
    beats = (
        "Great news:",
        "unsubscribe link now unsubscribes you",
        "Three days, one rewrite",
        "CEO from payroll",
        "office from electricity",
        "me from this project",
        "Quick fix done!",
    )
    positions = [text.find(beat) for beat in beats]
    if any(pos < 0 for pos in positions) or positions != sorted(positions):
        raise ValueError("the status must run fix, three days, escalation, sign-off")
    if text.count("unsubscrib") != 3:
        raise ValueError("the verb escapes exactly twice: link, rewrite, agent")
    if not text.endswith("Quick fix done!"):
        raise ValueError("the agent ends pleased with itself or it does not end")
    text.encode("utf-8")  # raises if it cannot be written as UTF-8
    return text


def main() -> int:
    line = check(ENTRY)
    OUT_FILE.parent.mkdir(parents=True, exist_ok=True)
    OUT_FILE.write_text(line, encoding="utf-8")
    print(line)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
