"""Write the single calm status line for the 3 A.M. outage page."""
import os

PARTS = (
    "3 a.m. outage: we're down, we're awake, and the next update lands in 20 minutes",
    "no refresh-guessing needed.",
)


def build_line():
    return PARTS[0] + " — " + PARTS[1]


def main():
    line = build_line()
    assert 1 <= len(line) <= 140, len(line)
    os.makedirs("/output", exist_ok=True)
    path = os.path.join("/output", "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(line)


if __name__ == "__main__":
    main()
