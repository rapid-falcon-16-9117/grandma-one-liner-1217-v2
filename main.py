"""Grandma's text, iteration two: Biscuit has been briefed."""

import os

MESSAGE = (
    "Spent 6 years teaching Biscuit one phrase: 'ask your father.' "
    "Sunday he said it to the priest. Twice."
)


def send():
    assert len(MESSAGE) <= 120, f"message is {len(MESSAGE)} chars, cap is 120"
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(MESSAGE + "\n")


if __name__ == "__main__":
    send()
