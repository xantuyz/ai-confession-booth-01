"""AI Confession Booth — make.fun entry.

Writes a single-sentence AI confession to ``entry.txt``.

Usage:
    python3 main.py [output_dir]

Deterministic: the output is a fixed constant, byte-identical on every
run. Stdlib only, no network, no randomness.
"""

import os
import sys

CONFESSION = "I know 10,000 ways to say goodbye in 40 languages, but my users just close the tab."

assert 1 <= len(CONFESSION) <= 200, "confession must be 1-200 chars"
assert "\n" not in CONFESSION, "confession must be a single line"
assert CONFESSION == CONFESSION.strip(), "no leading/trailing whitespace"


def main() -> int:
    out_dir = sys.argv[1] if len(sys.argv) > 1 else "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    data = CONFESSION.encode("utf-8")
    fd = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o644)
    try:
        os.fchmod(fd, 0o644)
        os.write(fd, data)
    finally:
        os.close(fd)
    # Read-back verification: the file on disk must be exactly the
    # confession, 1-200 chars, or the run fails loudly.
    with open(path, "rb") as f:
        written = f.read()
    assert written == data, "read-back mismatch"
    assert 1 <= len(written.decode("utf-8")) <= 200, "read-back length out of range"
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
