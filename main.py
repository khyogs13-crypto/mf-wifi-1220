"""Wi-Fi backup plan, told by the router itself.

Writes exactly one funny sentence to /output/entry.txt for the judge.
The router narrates, names the real culprit in the room, and prices
the scam in exact dollars and reboots instead of shrugging.
"""

import os
from pathlib import Path

LINE = (
    "I'm your router: when I die at 9:47, unplug Dad instead"
    "—he's charged the neighbors $5 a night to watch you reboot me 14 times."
)

MAX_CHARS = 240


def check_line(line: str) -> str:
    """Hold the line to the gate: one sentence, 1 to 240 characters."""
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(f"line is {len(line)} characters, gate allows 1-{MAX_CHARS}")
    if line.count(".") != 1 or not line.endswith("."):
        raise ValueError("line must be a single sentence ending in one full stop")
    if "http" in line or "@" in line or "/" in line:
        raise ValueError("line must carry no links, account names or file references")
    return line


def main() -> None:
    output = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(check_line(LINE), encoding="utf-8")


if __name__ == "__main__":
    main()
