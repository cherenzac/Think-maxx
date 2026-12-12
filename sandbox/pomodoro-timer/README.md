# pomodoro-timer

A tiny terminal Pomodoro timer. Runs one work session followed by one
break session, showing a live countdown (remaining MM:SS), a progress
bar, and a phase label (`WORK`, then `BREAK`). All cues are visual
only — there is no sound.

Written in Python using only the standard library. No dependencies to
install.

## How to run

```sh
python3 pomodoro.py [work_minutes] [break_minutes]
```

Durations are in minutes and may be fractional, so `0.1` means
6 seconds.

### Defaults

With no arguments, the timer runs a 25-minute work session followed by
a 5-minute break:

```sh
python3 pomodoro.py
```

### Examples

A custom 50-minute work session with a 10-minute break:

```sh
python3 pomodoro.py 50 10
```

A short test run — 6 seconds of work, then 6 seconds of break:

```sh
python3 pomodoro.py 0.1 0.1
```

Show usage:

```sh
python3 pomodoro.py --help
```

## Exit codes

| Code | Meaning |
| ---- | ------- |
| 0 | Success — both sessions finished, or `--help` was shown. |
| 1 | Usage or argument error — too many arguments, a non-numeric duration, or a zero or negative duration. |
| 130 | Interrupted — Ctrl+C was pressed during a session. |

## What you will see

During a session the terminal shows a line like this, updating in
place:

```
WORK  24:59  [------------------------------]
```

When both sessions finish, the timer prints:

```
Done! Pomodoro complete. Work and break sessions finished.
```

Pressing Ctrl+C during a session stops the timer and prints:

```
Interrupted. Timer stopped.
```
