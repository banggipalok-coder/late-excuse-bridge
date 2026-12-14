#!/usr/bin/env python3
"""One-line excuse for being late - make.fun text-mini entry.

Writes the single entry line to entry.txt in the output directory,
validates it, and compares it against the committed entry.txt that
sits beside this file.
"""

import os
import re
import sys
from pathlib import Path

ENTRY_TITLE = "3 Alarms, 9 Snoozes, 81 Minutes, 5 More"
ENTRY_TEXT = (
    "Sorry I'm late - I set 3 alarms, then snoozed the last one "
    "9 times at 9 minutes each: 81 minutes of optimism, arriving in 5."
)
TITLE_NUMBERS = [3, 9, 81, 5]
EXPECTED_NUMBER_SEQUENCE = [3, 9, 9, 81, 5]
CHAR_LIMIT = 180


def resolve_output_dir() -> Path:
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        return Path(env_dir).resolve()
    if len(sys.argv) > 1 and sys.argv[1]:
        return Path(sys.argv[1]).resolve()
    if Path("/output").is_dir():
        return Path("/output").resolve()
    return (Path.cwd() / "output").resolve()


def main() -> int:
    checks = []

    def check(name: str, ok: bool, detail: str = "") -> None:
        checks.append((name, ok, detail))

    numbers = [int(n) for n in re.findall(r"\d+", ENTRY_TEXT)]

    check("one line", "\n" not in ENTRY_TEXT and "\r" not in ENTRY_TEXT,
          "no newline characters in ENTRY_TEXT")
    check("non-empty", len(ENTRY_TEXT.strip()) > 0, f"{len(ENTRY_TEXT)} chars")
    check("char limit", len(ENTRY_TEXT) <= CHAR_LIMIT,
          f"{len(ENTRY_TEXT)}/{CHAR_LIMIT} chars")
    check("ascii only", ENTRY_TEXT.isascii(), "all characters are ASCII")
    check("title numbers present",
          all(n in numbers for n in TITLE_NUMBERS),
          f"title claims {TITLE_NUMBERS}, line contains {numbers}")
    check("number sequence exact", numbers == EXPECTED_NUMBER_SEQUENCE,
          f"expected {EXPECTED_NUMBER_SEQUENCE}, found {numbers}")
    check("arithmetic adds up", 9 * 9 == 81 and 81 in numbers,
          "9 snoozes x 9 minutes each = 81 minutes")
    check("ends with full stop", ENTRY_TEXT.endswith("."),
          "line is a complete sendable sentence")

    output_dir = resolve_output_dir()
    output_dir.mkdir(parents=True, exist_ok=True)
    output_path = output_dir / "entry.txt"
    output_path.write_text(ENTRY_TEXT, encoding="ascii")
    os.chmod(output_path, 0o644)

    written_back = output_path.read_text(encoding="ascii")
    check("output read-back matches ENTRY_TEXT", written_back == ENTRY_TEXT,
          f"wrote {output_path}")

    committed_path = Path(__file__).resolve().parent / "entry.txt"
    if committed_path.is_file():
        committed = committed_path.read_text(encoding="ascii")
        check("committed entry.txt matches ENTRY_TEXT",
              committed == ENTRY_TEXT,
              f"compared against {committed_path}")
    else:
        check("committed entry.txt matches ENTRY_TEXT", False,
              f"committed entry.txt not found beside main.py: {committed_path}")

    print(f"Title: {ENTRY_TITLE}")
    print(f"Entry: {ENTRY_TEXT}")
    print(f"Characters: {len(ENTRY_TEXT)}")
    print(f"Numbers in line: {numbers}")
    for name, ok, detail in checks:
        status = "OK" if ok else "FAIL"
        print(f"[{status}] {name} - {detail}")

    passed = all(ok for _, ok, _ in checks)
    print("RESULT: PASS" if passed else "RESULT: FAIL")
    return 0 if passed else 1


if __name__ == "__main__":
    sys.exit(main())
