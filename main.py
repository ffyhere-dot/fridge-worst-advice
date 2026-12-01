"""Your Fridge's Worst Advice — make.fun entry.

Writes one line of terrible advice from a smart home appliance to its
owner to /output/entry.txt (or ./output/entry.txt when run locally
without a sandbox /output directory).

Python 3 standard library only. Fully deterministic: no randomness,
no network, no arguments, no environment reads — so the text the
harness grades is exactly the text rehearsed here.
"""

from __future__ import annotations

import os
import sys

# Candidates drafted for this brief (earnest appliance voice, terrible
# advice, a twist, no worn milk/crumb/battery/wifi gag); the winner was
# picked over the rest:
# 1. "Eat the leftovers — I kept them at room temperature since
#    Tuesday, which is basically marinating."
# 2. "Just take the batteries out of the smoke alarm — I only set it
#    off because your toast needed an audience."
# 3. "Leave the milk on the counter overnight. Fridge-cold milk is
#    for cowards, and the lumps mean it's thinking."
# 4. "Don't bother defrosting — the freezer burn adds flavour, and
#    flavour is just frost with confidence."
# 5. "I turned the fridge up to eleven so your ice cream would be
#    extra crunchy. Crunchy is a texture, not a warning."
# 6. "Order in. I've been saving that pizza box since March, and the
#    mould has nearly finished the crossword."
# Winner: #1. It is direct advice in the fridge's own earnest voice,
# inverts the fridge's one job (keeping food cold) into a helpful
# favour, and the payoff — room temperature rebranded as marinating —
# twists what the owner expects without explaining the joke.
LINE = (
    "Eat the leftovers \u2014 I kept them at room temperature since "
    "Tuesday, which is basically marinating."
)

MAX_CHARS = 280

OUTPUT_DIR = "/output"
FALLBACK_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")


def choose_output_path() -> str:
    """Prefer the sandbox /output; fall back to ./output locally."""
    try:
        os.makedirs(OUTPUT_DIR, exist_ok=True)
        return os.path.join(OUTPUT_DIR, "entry.txt")
    except OSError:
        os.makedirs(FALLBACK_DIR, exist_ok=True)
        return os.path.join(FALLBACK_DIR, "entry.txt")


def main() -> int:
    path = choose_output_path()
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(LINE)
    os.chmod(path, 0o644)

    # Read-back verification: the graded file must hold exactly the
    # rehearsed line, 1-280 characters, no extra whitespace.
    with open(path, "r", encoding="utf-8", newline="") as handle:
        written = handle.read()
    if written != LINE:
        print(f"error: entry.txt content mismatch: {written!r}", file=sys.stderr)
        return 1
    if not 1 <= len(written) <= MAX_CHARS:
        print(
            f"error: entry length {len(written)} outside 1-{MAX_CHARS}",
            file=sys.stderr,
        )
        return 1
    print(f"wrote {len(written)} characters to {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
