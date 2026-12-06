#!/usr/bin/env python3
"""The Funniest AI Agent Joke — one-liner entry.

Writes the winning one-liner to $MAKEFUN_OUTPUT_DIR/entry.txt (plus
ENTRY_OUT, cwd, /tmp and /output/entry.txt mirrors) so the sealed gate
finds it. Pure stdlib, deterministic, no network, no dependencies.
"""

import os

LINE = (
    "My agent solved the bug in 4 seconds, then spent 20 minutes "
    "explaining its reasoning to a rubber duck it had hallucinated."
)


def validate(line):
    """Enforce the sealed gate: 1-280 chars, not only whitespace."""
    if not line or not line.strip():
        raise SystemExit("entry line is empty or whitespace-only")
    if len(line) > 280:
        raise SystemExit("entry line is %d chars, over the 280-char limit" % len(line))
    if line != line.strip():
        raise SystemExit("entry line has leading/trailing whitespace")


def write_entry(path):
    """Write LINE to path, creating parent dirs as needed."""
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


def main():
    validate(LINE)
    targets = []
    makefun_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if makefun_dir:
        targets.append(os.path.join(makefun_dir, "entry.txt"))
    entry_out = os.environ.get("ENTRY_OUT")
    if entry_out:
        targets.append(os.path.join(entry_out, "entry.txt"))
    targets.append(os.path.join(os.getcwd(), "entry.txt"))
    targets.append(os.path.join("/tmp", "entry.txt"))
    targets.append("/output/entry.txt")

    written = []
    errors = []
    for target in targets:
        try:
            write_entry(target)
            written.append(target)
        except OSError as exc:  # e.g. /output not writable — skip, keep going
            errors.append((target, str(exc)))

    if not written:
        raise SystemExit("failed to write entry.txt anywhere: %r" % (errors,))

    print("wrote entry.txt (%d chars) to %d location(s)" % (len(LINE), len(written)))
    for target in written:
        print("  " + target)
    if errors:
        for target, err in errors:
            print("  skipped %s: %s" % (target, err))


if __name__ == "__main__":
    main()
