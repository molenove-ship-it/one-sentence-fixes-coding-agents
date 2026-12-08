"""One Sentence That Fixes Coding Agents.

Writes a single system-prompt line for AI coding agents to
/output/entry.txt. The line targets a real failure mode — the agent
hallucinating an API that does not exist — and closes the loop by
requiring verification against the code or docs, and an admission
when the call cannot be found, instead of inventing it.

The line is a fixed, deterministic string: no input, no network, no
randomness. A built-in gate check refuses to write an entry that
would fail the competition gate (UTF-8 text, 1-200 chars, not only
whitespace, a single line).
"""

import os

ENTRY = (
    "Never call a function, class, or API you have not seen defined "
    "in this repo: check the code or docs first, and if you cannot "
    "find it, say so instead of inventing it."
)

OUTPUT_PATH = "/output/entry.txt"


def gate_check(text):
    """Mirror of the competition gate: 1-200 UTF-8 chars, not blank,
    exactly one line."""
    encoded = text.encode("utf-8")
    if not 1 <= len(text) <= 200:
        raise ValueError(
            "entry is %d characters, gate requires 1-200" % len(text)
        )
    if not text.strip():
        raise ValueError("entry is only whitespace")
    if text != encoded.decode("utf-8"):
        raise ValueError("entry is not valid UTF-8")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    return True


def main():
    gate_check(ENTRY)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)
    # Read-back verification: the file on disk must be byte-identical
    # to the entry the gate just approved.
    with open(OUTPUT_PATH, "rb") as handle:
        written = handle.read()
    if written != ENTRY.encode("utf-8"):
        raise ValueError("written entry does not match the approved entry")
    print(ENTRY)


if __name__ == "__main__":
    main()
