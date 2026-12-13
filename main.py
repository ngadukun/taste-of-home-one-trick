"""Write the one-line home recipe entry.

The program is deliberately tiny and standard-library only: it resolves the
output directory from MAKEFUN_OUTPUT_DIR (falling back to the directory that
holds this script) and writes entry.txt there.
"""

import os
from pathlib import Path

LINE = (
    "Mom's grilled cheese: spread mayo, not butter, outside, cook low till "
    "the crust shatters, cheddar pulls in strings, and the kitchen smells "
    "like Saturday \u2014 Dad still claims he invented it."
)


def output_dir() -> Path:
    """Return where entry.txt belongs, without relying on the CWD."""
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    if configured:
        return Path(configured)
    return Path(__file__).resolve().parent


def check_line(line: str) -> None:
    """Fail loudly rather than emit a line the gate would refuse."""
    if not 1 <= len(line) <= 200:
        raise ValueError(f"entry line is {len(line)} characters, need 1-200")
    if "\n" in line or "\r" in line or not line.strip():
        raise ValueError("entry must be one non-blank line")


def main() -> None:
    check_line(LINE)
    target_dir = output_dir()
    target_dir.mkdir(parents=True, exist_ok=True)
    (target_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
