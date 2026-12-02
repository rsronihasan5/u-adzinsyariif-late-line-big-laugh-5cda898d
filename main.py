"""Late Line, Big Laugh — make.fun bounty entry.

Writes one short line (the funniest excuse for being late to work)
to entry.txt in the output directory.
"""

import os

ENTRY = "My building's intercom texts the door code to the landline inside the flat I'm trying to leave."


def validate(entry):
    """Check the entry against the sealed scorer's rules before writing.

    Rules: a single line, 1-140 chars, no control characters, and not
    blank. Raises ValueError with a specific reason on any violation.
    """
    if not isinstance(entry, str):
        raise ValueError("entry must be str, got %s" % type(entry).__name__)
    if not 1 <= len(entry) <= 140:
        raise ValueError("entry out of range: %d chars" % len(entry))
    if not entry.strip():
        raise ValueError("entry is blank")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    if any(ord(ch) < 0x20 for ch in entry):
        raise ValueError("entry contains a control character")
    return entry


def main():
    entry = validate(ENTRY)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    expected = entry.encode("utf-8")
    with open(path, "wb") as f:
        f.write(expected)
    # Read-back check: the file on disk must be byte-identical to the
    # entry — no trailing newline, no encoding surprise, no stale bytes.
    with open(path, "rb") as f:
        actual = f.read()
    if actual != expected:
        raise SystemExit(
            "entry.txt mismatch: wrote %d bytes, read back %d bytes"
            % (len(expected), len(actual))
        )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
