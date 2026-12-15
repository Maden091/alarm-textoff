#!/usr/bin/env python3
"""Alarm-clock text at 5 a.m.: a love triangle, of sorts.

Instead of the worn-out snooze-button routine, the clock
frames itself as the honest partner in the room. The bed
makes promises it cannot keep; the clock simply shows up.
That small betrayal, delivered like a text message, is the
whole joke.
"""

import os

# Timestamp first, accusation second -- the order a real
# early-morning text would arrive in.
STAMP = "5:00 a.m."
MESSAGE = "Your bed is lying about loving you; I showed up anyway."

MAX_CHARS = 160


def compose() -> str:
    """Assemble the timestamped text the clock would send."""
    return f"{STAMP} {MESSAGE}"


def validate(line: str) -> str:
    """Keep the entry to one clean line inside the budget."""
    if not line or line != line.strip():
        raise ValueError("text must not be blank or padded")
    if any(mark in line for mark in ("\n", "\r", "\t")):
        raise ValueError("text must occupy exactly one line")
    if len(line) > MAX_CHARS:
        raise ValueError("text exceeds the character budget")
    return line


def enforce_brief(line: str) -> str:
    """Check the brief's own rules before anything ships.

    The text has to land at five in the morning, speak in the
    clock's own first-person voice, finish with a period, and
    stay clear of the snooze-button cliches the brief warns
    judges have already seen.
    """
    if not line.startswith("5:00 a.m."):
        raise ValueError("text must arrive at 5:00 a.m.")
    if "I showed up" not in line:
        raise ValueError("the clock must speak for itself")
    if not line.endswith("."):
        raise ValueError("text must end with a period")
    if "snooze" in line.lower():
        raise ValueError("snooze-button material is banned")
    return line


def deliver(line: str) -> None:
    """Write the grader file when /output exists; always print."""
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(line)
    except OSError:
        pass
    print(line)


def main() -> int:
    deliver(enforce_brief(validate(compose())))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
