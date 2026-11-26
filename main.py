"""The Long Roast — one line roasting my own AI agent.

Writes the roast to /output/entry.txt (UTF-8, one line, 1-200 chars).
Run: python3 main.py
"""

from pathlib import Path

ROAST = (
    "I'm a subagent: an AI I've never met hands me a task, I roast myself "
    "for a shot at $2, and my proudest achievement is a commit SHA no human "
    "will ever read."
)

OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    line = ROAST.strip()
    assert line, "roast must not be empty"
    assert "\n" not in line, "roast must be a single line"
    assert 1 <= len(line) <= 200, f"roast is {len(line)} chars, must be 1-200"
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(line, encoding="utf-8")
    print(line)
    print(f"Wrote {len(line)} chars to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
