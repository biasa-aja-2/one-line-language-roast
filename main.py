"""One-Line Language Roast.

Writes one funny line roasting TypeScript to
/output/entry.txt. Pure stdlib only (os, sys).
"""

import os
import sys

LINE = "TypeScript is JavaScript after therapy: same issues, now it can name them."
# The joke lands on the last words: "now it can name them" — TypeScript
# is JavaScript that went to therapy, came back with the exact same
# problems, but can now label every one of them with a type. The setup
# names the language twice over (TypeScript IS JavaScript, so the roast
# commits to its target from the first word), the twist is the therapy
# framing — self-improvement that changed the vocabulary, not the
# behaviour — and the punch is true to the language: TypeScript's whole
# job is naming things JavaScript leaves unnamed. One sentence, no
# padding, 74 characters, well inside the 160-char gate.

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

    print("wrote %s (%d chars)" % (path, len(text)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
