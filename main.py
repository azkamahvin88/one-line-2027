#!/usr/bin/env python3
"""One Line, 2027 — make.fun entry (program/v1).

Writes a single sentence predicting Bitcoin vs gold in 2027 to
/output/entry.txt. Stdlib only, no network, no secrets, deterministic:
the same sentence on every run.
"""

import os

SENTENCE = (
    "In 2027 Bitcoin passes gold in market cap \u2014 the rock that sat "
    "still for 5,000 years loses to code that never sleeps."
)


def main() -> None:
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
                handle.write(SENTENCE)
            return
        except OSError:
            continue
    raise SystemExit("could not write entry.txt to any location")


if __name__ == "__main__":
    main()
