"""Sell Sunscreen to a Vampire — entry program.

Writes the single sales line to entry.txt inside the output directory
the grader provides (MAKEFUN_OUTPUT_DIR, falling back to /output).
Deterministic, standard library only, no network.
"""

import os

LINE = "Every other vampire hunts at midnight; sunscreen lets you take the lunch rush alone."


def resolve_output_dir() -> str:
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"


def main() -> None:
    out_dir = resolve_output_dir()
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
