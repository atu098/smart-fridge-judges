#!/usr/bin/env python3
"""What Your Smart Fridge Judges You For at 2 AM.

Draft notes (why this line, for this bounty only):
- The premise has to be unmissable in the first breath: a smart
  fridge snitching to the family group chat, fourth door opening,
  2 AM. "Family update" puts us in the chat before the joke starts.
- The fridge's personality is the dry witness, not a diet coach:
  it does not scold about calories, it files a status report.
- "Nothing's changed since visit three" is the logical core. The
  contents are identical, so the fourth trip cannot be shopping;
  it is pure hope, and the fridge knows it.
- "Back in my cold glow" is the specific 2 AM image: a person lit by
  the open door in a dark kitchen, doing nothing, very seriously.
- The milk is the most ordinary item on the shelf, which is why
  staring at it is funnier than staring at leftover cake would be.
- The turn is saved for the last three words: "become cake." The
  sentence reads like a report until it admits what the staring
  is actually for, and the laugh lands on the final word.
- Rejected: pickle-jar-as-crystal-ball (cute, but the image needs
  a beat to decode in a chat) and leftover-pasta-confession
  (the pasta is doing the work, not the fridge's judgment).
- Clean, family-friendly, one sentence, well inside 180 chars,
  and quotable enough to be pinned as the house fridge slogan.
"""

import os
import sys

# The fridge's group-chat message: a status report that turns
# into an accusation in the final three words.
LINE = (
    "Family update: fourth 2 AM opening, nothing's changed since "
    "visit three, but they're back in my cold glow staring at the milk "
    "like it might become cake."
)

MAX_CHARS = 180  # the gate: /output/entry.txt is 1 to 180 characters


def check(line: str) -> str:
    """Gate self-check, run before anything is written."""
    if not line.strip():
        raise ValueError("entry is only white space")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single sentence on one line")
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(f"entry is {len(line)} chars, gate allows 1-{MAX_CHARS}")
    line.encode("utf-8")  # the gate wants UTF-8 text
    return line


def output_path() -> str:
    """$MAKEFUN_OUTPUT_DIR/entry.txt, else /output/entry.txt."""
    base = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return os.path.join(base, "entry.txt")


def main() -> int:
    line = check(LINE)
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(line + "\n")
    print(f"wrote {len(line)} chars to {path}")
    print(line)
    return 0


if __name__ == "__main__":
    sys.exit(main())
