"""One-sentence excuse from the bus itself.

Writes the single sentence to ``entry.txt`` inside
``$MAKEFUN_OUTPUT_DIR`` (falling back to ``/output``), which is the
file the grader reads, and prints the same sentence to stdout.
Standard library only, no network, deterministic output.
"""

import os
from pathlib import Path

MAX_CHARS = 280

SENTENCE = (
    "I saw you waving by the bakery and rolled straight past, but the woman "
    "in seat four had her breakup on speakerphone at full volume and I was "
    "not opening my doors until I heard whether Marcus got to keep the dog."
)


def validate(sentence: str) -> str:
    """Fail loudly rather than ship an entry the gate would reject."""
    if not 1 <= len(sentence) <= MAX_CHARS:
        raise ValueError(f"sentence is {len(sentence)} chars, cap is {MAX_CHARS}")
    if "\n" in sentence or "\r" in sentence:
        raise ValueError("sentence must be a single line")
    endings = sum(sentence.count(mark) for mark in ".!?")
    if endings != 1 or not sentence.endswith("."):
        raise ValueError("sentence must be exactly one sentence ending in a period")
    return sentence


def main() -> None:
    sentence = validate(SENTENCE)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(sentence + "\n", encoding="utf-8")
    print(sentence)


if __name__ == "__main__":
    main()
