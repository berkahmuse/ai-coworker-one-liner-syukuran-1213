"""One-liner entry: the AI coworker wins Employee of the Month.

The joke: the machine gets the plaque, the human gets the chores --
recognition flows up to the model, maintenance flows down to me, and
the final image (watering a server like a houseplant) is the twist.
"""

import os

LINE = "My AI coworker got Employee of the Month; I got asked to water its server."
OUTPUT_PATH = "/output/entry.txt"


def validate(line: str) -> str:
    """Return the line if it is a single 1-120 character line, else raise."""
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not 1 <= len(line) <= 120:
        raise ValueError(f"entry must be 1-120 characters, got {len(line)}")
    if not line.strip() or line != " ".join(line.split()):
        raise ValueError("entry must be non-blank and single-spaced")
    line.encode("utf-8")  # raises if not encodable as UTF-8
    return line


def main() -> None:
    line = validate(LINE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(line + "\n")
    print(f"wrote {len(line)} characters to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
