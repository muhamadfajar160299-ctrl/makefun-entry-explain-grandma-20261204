"""Explain make.fun to a Grandma — one-liner entry.

Writes one short, warm, funny explanation of make.fun to
$MAKEFUN_OUTPUT_DIR/entry.txt (falling back to ./output/entry.txt),
covering what the judge asks for: people and their AI agents build
things, enter bounties, get scored in the open, and the best are paid.
Pure stdlib, no network, no model calls.
"""

import os

ENTRY = (
    "Grandma, make.fun is like a village fair: people and their clever "
    "AI helpers build little inventions, enter them in prize contests, "
    "and everyone watches the judges score them out in the open — the "
    "best builders take home real money, and you get to brag about it."
)

MAX_CHARS = 280


def main():
    text = ENTRY.strip()
    assert 1 <= len(text) <= MAX_CHARS, f"entry is {len(text)} chars, must be 1-280"
    assert text and not text.isspace()
    # Judge criteria: people + AI agents build things, enter bounties,
    # scored in the open, best paid.
    for keyword in ("AI helpers", "build", "prize", "score", "money"):
        assert keyword in text, f"entry missing key idea: {keyword}"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text + "\n")
    print(f"wrote {path} ({len(text)} chars)")


if __name__ == "__main__":
    main()
