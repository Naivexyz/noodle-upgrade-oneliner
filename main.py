#!/usr/bin/env python3
"""One-packet one-genius upgrade: the single best real upgrade for instant noodles.

Writes exactly one line (<= 180 chars) to $MAKEFUN_OUTPUT_DIR/entry.txt.
Deterministic, no network.
"""
import os
import sys

LINE = (
    "Fry the seasoning packet in chili oil with garlic, pour it over the noodles "
    "with a soft egg and scallions - that is the $18 restaurant bowl hiding "
    "inside your $1 packet."
)
MAX_CHARS = 180


def validate(line):
    """Self-check: non-empty, single line, within the char limit, and it must
    name a concrete technique (chili oil, garlic, egg, scallions) rather than
    generic enthusiasm. Returns an error string or None."""
    if not line:
        return "empty line"
    if len(line) > MAX_CHARS:
        return f"line is {len(line)} chars, exceeds {MAX_CHARS}"
    if "\n" in line:
        return "line must be a single line"
    for keyword in ("chili oil", "garlic", "egg"):
        if keyword not in line:
            return f"missing concrete technique detail: {keyword}"
    return None


def main():
    line = LINE.strip()
    err = validate(line)
    if err:
        print(f"error: {err}", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(line + "\n")
    try:
        os.chmod(path, 0o644)
    except OSError:
        pass
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
