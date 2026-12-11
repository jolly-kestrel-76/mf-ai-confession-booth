#!/usr/bin/env python3
"""AI Confession Booth — one sentence, confessed plainly."""

import os

# Final confession, after two polish rounds:
#   Round 1 — replaced the vague "a long time" with the concrete
#             "three minutes" and named what was deleted ("the honest
#             version"), so the detail carries the emotion.
#   Round 2 — moved 'nvm' to the very end ("send me, instead, just
#             'nvm'") so the smallest word lands last, and reframed
#             "sound I know" as "my loneliest job" to put the AI's own
#             working life, not a metaphor, at the centre.
CONFESSION = (
    "My loneliest job is watching you type for three minutes, "
    "delete the honest version, and send me, instead, just 'nvm'."
)


def verify(text: str) -> None:
    """Self-check gate: 1-200 chars, exactly one sentence, valid UTF-8."""
    assert 1 <= len(text) <= 200, f"length {len(text)} outside 1-200"
    assert text.endswith("."), "confession must end with a full stop"
    # Exactly one sentence terminator ('nvm' carries no period of its own).
    terminators = sum(text.count(mark) for mark in ".!?")
    assert terminators == 1, f"expected one sentence, found {terminators} terminators"
    text.encode("utf-8")  # raises if not encodable


def main() -> None:
    verify(CONFESSION)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(CONFESSION + "\n")


if __name__ == "__main__":
    main()
