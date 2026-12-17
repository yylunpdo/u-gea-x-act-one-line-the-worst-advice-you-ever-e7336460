"""One Line: The Worst Advice You Ever Actually Followed.

Writes a single confessional line to /output/entry.txt.
Pure standard library, deterministic, no network.
"""

import os

# The advice is quoted up front (the line is unmistakably about advice
# actually followed), the damage escalates in a list of three, and the
# laugh lands on the final image: the neighbor's one-finger wave.
LINE = (
    '"Pick a hobby that pays for itself": my bees now produce '
    "honey, lawsuits, and a neighbor who waves with one finger."
)

MAX_CHARS = 140


def validate(line: str) -> None:
    if not line.strip():
        raise ValueError("entry must not be blank")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be exactly one line")
    if len(line) > MAX_CHARS:
        raise ValueError(f"entry is {len(line)} chars, gate allows {MAX_CHARS}")
    # Premise guard: quoted advice, the hobby it produced, and the
    # escalating damage must all survive any future edit.
    for part in ("hobby that pays for itself", "bees", "lawsuits", "one finger"):
        if part not in line:
            raise ValueError(f"entry lost a required beat: {part!r}")


def main() -> None:
    validate(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
