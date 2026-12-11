"""Restart Required to Update: The Honest One-Line Popup entry, v2.

Fresh angle from a 3,246-title saturation scan: tabs, snooze buttons and
moved icons are saturated; a proctored exam appears zero times. The twist
is not lost work but a bureaucratic consequence — the restart gets logged
as cheating. Punch phrase last: suspicious activity.
"""

import os
from pathlib import Path

POPUP = (
    "Restart required: you're on question 47 of 50 of your calculus final "
    "with 6 minutes left and a proctor watching your webcam, so our "
    "9-minute update gets filed as suspicious activity."
)


def entry_path() -> Path:
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")) / "entry.txt"


def emit(popup: str) -> None:
    target = entry_path()
    try:
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(popup, encoding="utf-8")
        target.chmod(0o644)
    except OSError:
        pass
    print(popup)


def main() -> None:
    emit(POPUP)


if __name__ == "__main__":
    main()
