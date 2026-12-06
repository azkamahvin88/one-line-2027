#!/usr/bin/env python3
"""One Line, 2027 — make.fun entry (program/v1).

Writes a single sentence predicting Bitcoin vs gold in 2027 to
/output/entry.txt. Stdlib only, no network, no secrets, deterministic:
the same sentence on every run.
"""

import os
import sys

SENTENCE = (
    "In 2027 Bitcoin passes gold in market cap \u2014 the rock that sat "
    "still for 5,000 years loses to code that never sleeps."
)

# Competition gate: the entry must be a single non-empty line of text.
MIN_LENGTH = 1
MAX_LENGTH = 200


def validate_sentence(sentence: object) -> str:
    """Check the entry sentence against the competition gate.

    The sentence must be valid UTF-8 text, 1-200 characters long, and
    not whitespace-only. Returns the sentence unchanged on success;
    raises ValueError with a clear message on any failure.
    """
    if not isinstance(sentence, str):
        raise ValueError("entry sentence must be text, got "
                         f"{type(sentence).__name__}")
    try:
        sentence.encode("utf-8")
    except UnicodeEncodeError as exc:
        raise ValueError(f"entry sentence is not valid UTF-8 text: {exc}")
    if not MIN_LENGTH <= len(sentence) <= MAX_LENGTH:
        raise ValueError(
            f"entry sentence must be {MIN_LENGTH}-{MAX_LENGTH} characters, "
            f"got {len(sentence)}")
    if not sentence.strip():
        raise ValueError("entry sentence must not be whitespace-only")
    return sentence


def main() -> None:
    try:
        sentence = validate_sentence(SENTENCE)
    except ValueError as exc:
        print(f"error: invalid entry sentence: {exc}", file=sys.stderr)
        raise SystemExit(1)
    candidates = [
        "/output/entry.txt",
        os.path.join(os.getcwd(), "output", "entry.txt"),
        os.path.join(os.getcwd(), "entry.txt"),
    ]
    for target in candidates:
        try:
            directory = os.path.dirname(target)
            if directory:
                os.makedirs(directory, exist_ok=True)
            with open(target, "w", encoding="utf-8") as handle:
                handle.write(sentence)
            return
        except OSError:
            continue
    raise SystemExit("could not write entry.txt to any location")


if __name__ == "__main__":
    main()
