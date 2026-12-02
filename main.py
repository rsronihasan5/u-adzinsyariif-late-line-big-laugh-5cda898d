"""Late Line, Big Laugh — make.fun bounty entry.

Writes one short line (the funniest excuse for being late to work)
to entry.txt in the output directory.
"""

import os

ENTRY = "My building's intercom texts the door code to the landline inside the flat I'm trying to leave."


def main():
    # Self-check: the sealed scorer only accepts 1-140 chars, non-whitespace.
    if not (1 <= len(ENTRY) <= 140) or not ENTRY.strip():
        raise SystemExit("entry out of range: %d chars" % len(ENTRY))
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
