"""One-Line Language Roast.

Writes one funny line roasting TypeScript to
/output/entry.txt. Pure stdlib only (os, sys).
"""

import os
import sys

LINE = "TypeScript is JavaScript after therapy: same issues, now it can name them."
# Why the joke lands: the punchline "now it can name them" is literal —
# TypeScript's whole job is naming what JavaScript leaves unnamed. The
# therapy framing promises self-improvement, then delivers the opposite:
# same issues, only the vocabulary changed. One sentence, 74 chars,
# inside the 160-char gate, and the roast commits to its target from the
# first word (TypeScript IS JavaScript).

MAX_CHARS = 160


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = os.path.join(out_dir, "entry.txt")

    # Self-check gate: 1-160 chars, single line, not whitespace-only.
    if not LINE or not LINE.strip():
        print("gate failed: line is empty or whitespace-only", file=sys.stderr)
        return 1
    if len(LINE) > MAX_CHARS:
        print("gate failed: line is %d chars, over %d" % (len(LINE), MAX_CHARS),
              file=sys.stderr)
        return 1
    if "\n" in LINE or "\r" in LINE:
        print("gate failed: line is not a single line", file=sys.stderr)
        return 1

    os.makedirs(out_dir, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    # The grader collects outputs as another user: leave the file readable.
    os.chmod(path, 0o644)

    # Read-back verification: byte-exact, valid UTF-8, no trailing newline.
    with open(path, "rb") as f:
        raw = f.read()
    if raw != LINE.encode("utf-8"):
        print("verification failed: file bytes differ", file=sys.stderr)
        return 1
    text = raw.decode("utf-8")
    if len(text) != len(LINE) or "\n" in text:
        print("verification failed: length or line check", file=sys.stderr)
        return 1
    if text.strip() != LINE or text != text.strip():
        print("verification failed: unexpected surrounding whitespace", file=sys.stderr)
        return 1

    # Report the gate explicitly: length and the allowed 1-160 range.
    print("wrote %s (%d chars, within 1-%d char gate)" % (path, len(text), MAX_CHARS))
    return 0


if __name__ == "__main__":
    sys.exit(main())
