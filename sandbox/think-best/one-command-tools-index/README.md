# One-command tools index

Published Dec 26, 2026.

- **Built:** 2026-12-26 17:59 PT (America/Los_Angeles)
- **Supersedes:** nothing — first version
- **What changed:** initial single-file tool plus this note
- **Files:** `index.html` (the whole tool), `README.md` (this note)
- **Type / category:** Tool / Code & Tools (Think Best no. 45)

## What it is

Paste an install command (`curl | sh`, `npm i -g`, `pip install`,
`brew install`, a container run, and similar) and get a safety breakdown:
pipes to shell or an interpreter, remote scripts, `sudo`, unpinned
versions, plain http, disabled certificate checks, `eval`, base64 hiding,
recursive force-delete, privileged containers, whole-filesystem mounts,
link shorteners, writes to shell startup files, and a few positive notes
(pinned versions, pipx isolation, disabled install scripts, system
package managers).

Each check returns a verdict (stop and verify / proceed with care / looks
routine), a 0–100 score, findings with plain explanations, a
verify-first list, and a safer-alternative checklist tailored to what was
found. The report can be copied as plain text. Four fictional examples are
built in; the worked example in the page is the fictional `widgetctl`.

**Nothing is ever executed.** The command is treated as inert text,
matched against patterns, and rendered back only via `textContent`.

## Honest limits

Pattern matching on one line cannot judge whether a publisher is
trustworthy or what a remote script does today. A tidy, pinned command
for a malicious package passes. Obfuscation can evade patterns; a command
that looks deliberately hard to read is itself the finding.

## Privacy and safety

Single HTML file, strict CSP meta, no network calls, no storage, no
external assets beyond the no external assets. User input is
inserted with `textContent` only. No personal names, emails, or places.
Next tools linked: skill safety checklist, CSP validator.
