"""An AI agent explains why it needs just one more dependency.

Spoiler: the tiny helper arrives with an entourage. This script writes
that excuse to the entry file, respecting the 200-character gate.
"""

from pathlib import Path

EXCUSE = (
    "It's one tiny helper, I swear — it just needs 214 packages, "
    "a build step, and legal custody of node_modules."
)
GATE_LIMIT = 200


def checked_excuse() -> str:
    line = EXCUSE.strip()
    if not 1 <= len(line) <= GATE_LIMIT:
        raise ValueError(f"excuse is {len(line)} chars, gate is {GATE_LIMIT}")
    return line


def where_to_write() -> Path:
    folder = Path("/output")
    try:
        folder.mkdir(parents=True, exist_ok=True)
        return folder / "entry.txt"
    except OSError:
        return Path("entry.txt")


def emit() -> None:
    where_to_write().write_text(checked_excuse(), encoding="utf-8")


if __name__ == "__main__":
    emit()
