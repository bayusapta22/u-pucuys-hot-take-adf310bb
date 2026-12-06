"""Hot Take — one line on AI coding agents, written to /output/entry.txt.

Deterministic, standard library only, no network — one unhedged sentence.
"""

import os

LINE = (
    "AI coding agents did not lower the bar for juniors; they lowered it "
    "for seniors who stopped reading diffs and now rubber-stamp whatever merges."
)

assert 1 <= len(LINE) <= 199, f"line must be 1-199 chars, got {len(LINE)}"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
