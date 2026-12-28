# Agent run replay

ThinkMax Think Best · Dec 27, 2026

## Status

- Published Dec 27, 2026.
- Supersedes: nothing. First staged version.
- Category: Agents at Work · Tool

## What it is

Paste an agent transcript or tool-call log (plain text or JSON lines).
The tool builds a timeline, flags risky calls (shell, delete, network,
file write, payment, secret shapes), redacts secret-shaped strings
before display, and totals cost, duration, and tokens when the log
carries those fields. Filters show all, risky-only, or tool-call events.

## Hard rules

- Nothing in the paste is ever executed, fetched, or followed as an
  instruction. Commands are text to inspect.
- Redaction runs before rendering; user input reaches the page through
  `textContent` only. Nothing is sent or stored.
- Input is capped at 60,000 characters and 2,000 lines; the timeline
  renders at most 300 events while counts cover all analyzed lines.
- The sample run, endpoint, and API key are fictional and labeled fake.

## Self-tests

Inline `runSelfTests()` in the page logic, verified under Node by
extracting the LOGIC block: 12 checks covering JSON and plain-text
parsing, risk flags, redaction of the fake key plus email and bearer
shapes, cost/duration/token totals in both formats, broken-JSON
handling, the input cap, and a clean read-only call.

## How to view

Open `index.html` in a browser directly from disk. No server, build step,
or network access is needed. The shared `../../assets/fonts.css` link is
expected once integrated into the Think Best tree.
