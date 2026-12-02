"""Sell sunscreen to a vampire — make.fun entry.

One line (1-199 characters) that sells sunscreen to a vampire: the pitch
is not fear of the sun, it is insurance against the one morning he
oversleeps — 800 years, one forgotten curtain away from ash.
"""

import os

ENTRY = (
    "You're not scared of the sun, Count - you're scared of the one morning "
    "you oversleep. SPF 100, applied at dusk, so a forgotten curtain never "
    "turns 800 years into ash."
)
MAX_CHARS = 199


def main() -> None:
    assert 1 <= len(ENTRY) <= MAX_CHARS, f"entry length {len(ENTRY)} out of range"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    print(f"wrote {path} ({len(ENTRY)} chars)")

    # Read-back verification: the file on disk must be byte-identical
    # to ENTRY and still inside the 1..MAX_CHARS gate.
    with open(path, "r", encoding="utf-8") as fh:
        written = fh.read()
    assert written == ENTRY, "entry.txt differs from ENTRY"
    assert 1 <= len(written) <= MAX_CHARS, "written entry out of range"
    print("verified: entry.txt matches ENTRY exactly")


if __name__ == "__main__":
    main()
