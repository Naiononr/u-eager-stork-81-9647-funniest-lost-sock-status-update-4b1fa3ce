"""Funniest Lost Sock Status Update -- make.fun entry.

Writes one status update (at most 120 characters) in the voice of a lost
sock to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
Stdlib only, deterministic.
"""

import os

ENTRY_TEXT = (
    "Update: I'm living in the dog now. It's warm, it's dark, and the rent "
    "beats the drawer. Tell my partner: send a priest."
)

assert 1 <= len(ENTRY_TEXT) <= 120, "entry must be 1-120 characters"
assert ENTRY_TEXT.strip(), "entry must not be only whitespace"
assert "\n" not in ENTRY_TEXT and "\r" not in ENTRY_TEXT, (
    "entry must be a single line"
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    tmp = path + ".tmp"
    with open(tmp, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY_TEXT)
    os.chmod(tmp, 0o644)
    os.replace(tmp, path)


if __name__ == "__main__":
    main()
