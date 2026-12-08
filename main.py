"""One Sentence That Fixes Coding Agents.

Writes a single system-prompt line for AI coding agents to /output/entry.txt.
The line targets the broken verification loop: an agent must not declare a
fix done until the failing test it wrote first passes and the suite stays green.
Deterministic: the output is a fixed string, so every run is byte-identical.
"""

import os

SENTENCE = (
    "Never declare a fix done until the failing test you wrote first passes "
    "on your changed code and the rest of the suite still passes."
)

OUTPUT_PATH = "/output/entry.txt"

# The competition gate: /output/entry.txt must hold UTF-8 text of 1 to 200
# characters, not only whitespace. Refuse to write anything outside it.
MAX_CHARS = 200


def main() -> None:
    text = SENTENCE + "\n"
    if not 1 <= len(text) <= MAX_CHARS or not text.strip():
        raise ValueError(
            f"entry must be 1-{MAX_CHARS} characters, got {len(text)}"
        )
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)


if __name__ == "__main__":
    main()
