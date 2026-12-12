#!/usr/bin/env python3
"""A tiny terminal Pomodoro timer.

Runs one work session followed by one break session, showing a live
countdown, a progress bar, and a phase label for each. All cues are
visual only; there is no sound.

Usage:
    python3 pomodoro.py [work_minutes] [break_minutes]

Defaults: 25 minutes of work, 5 minutes of break. Durations may be
fractional, so 0.1 means 6 seconds.
"""

import math
import sys
import time

USAGE = "Usage: python3 pomodoro.py [work_minutes] [break_minutes]"
DEFAULT_WORK_MINUTES = 25.0
DEFAULT_BREAK_MINUTES = 5.0
BAR_WIDTH = 30
TICK_SECONDS = 0.1


def format_remaining(seconds_left):
    """Format a remaining-seconds value as MM:SS, rounding up."""
    total = max(0, math.ceil(seconds_left))
    minutes, seconds = divmod(total, 60)
    return f"{minutes:02d}:{seconds:02d}"


def progress_bar(elapsed, total):
    """Return a text progress bar, e.g. [##########----------]."""
    if total <= 0:
        filled = BAR_WIDTH
    else:
        filled = min(BAR_WIDTH, int(elapsed / total * BAR_WIDTH))
    return "[" + "#" * filled + "-" * (BAR_WIDTH - filled) + "]"


def run_session(label, minutes):
    """Run one timed session, redrawing the countdown in place."""
    total_seconds = minutes * 60.0
    start = time.monotonic()
    while True:
        elapsed = time.monotonic() - start
        remaining = total_seconds - elapsed
        if remaining <= 0:
            break
        line = (
            f"\r{label}  {format_remaining(remaining)}  "
            f"{progress_bar(elapsed, total_seconds)}"
        )
        sys.stdout.write(line)
        sys.stdout.flush()
        time.sleep(min(TICK_SECONDS, remaining))
    # Clear the in-progress line, then report the finished session.
    sys.stdout.write("\r" + " " * 70 + "\r")
    print(f"{label} session complete.")


def parse_args(argv):
    """Parse the command line. Returns (work, break) in minutes.

    Exits the process for --help, usage errors, and invalid durations.
    """
    if any(arg in ("-h", "--help") for arg in argv):
        print(USAGE)
        print()
        print("Runs one work session followed by one break session.")
        print("Durations are in minutes and may be fractional (0.1 = 6 seconds).")
        print(f"Defaults: work {DEFAULT_WORK_MINUTES:g} minutes, "
              f"break {DEFAULT_BREAK_MINUTES:g} minutes.")
        print()
        print("Exit codes: 0 success, 1 usage or argument error, "
              "130 interrupted (Ctrl+C).")
        sys.exit(0)

    if len(argv) > 2:
        print(USAGE, file=sys.stderr)
        print("Error: expected at most two arguments "
              "(work_minutes and break_minutes).", file=sys.stderr)
        sys.exit(1)

    values = [DEFAULT_WORK_MINUTES, DEFAULT_BREAK_MINUTES]
    for index, arg in enumerate(argv):
        try:
            value = float(arg)
        except ValueError:
            print(f"Error: '{arg}' is not a number. "
                  "Durations must be numbers of minutes.", file=sys.stderr)
            sys.exit(1)
        if value <= 0:
            print(f"Error: duration must be greater than zero, "
                  f"got '{arg}'.", file=sys.stderr)
            sys.exit(1)
        values[index] = value

    return values[0], values[1]


def main(argv):
    work_minutes, break_minutes = parse_args(argv)
    try:
        run_session("WORK", work_minutes)
        run_session("BREAK", break_minutes)
    except KeyboardInterrupt:
        print()
        print("Interrupted. Timer stopped.")
        return 130
    print("Done! Pomodoro complete. Work and break sessions finished.")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
