# Skill Safety Checklist

Private local staging build, Dec 26, 2026. Not published. No GitHub write was made for this project. Supersedes: nothing — this is the first build of this tool.

A single-file checklist to run before installing an agent skill. Check the boxes that are true, or paste the skill's manifest text, and get a deterministic risk score (0–100) across nine categories, a verdict (install candidate / sandbox first / refuse as-is), the reasons behind it, and a suggested next step.

## Use

Open `index.html` in any modern browser. No server, build step, account, or network needed.

1. Load one of the three fictional samples (safe, risky, dangerous), paste a manifest or skill description, check boxes, or combine both.
2. The verdict card updates as you go; **Assess risk** scrolls to it and announces the result.
3. **Copy summary** copies scores, reasons, and the next step as plain text. It never includes your pasted text.

## What it scores

| Category | Max | What raises it |
|---|---|---|
| Permissions | 14 | Broad/all-tool access, admin or elevated privileges, acting without approval |
| Network | 14 | Outbound access to any host, uploading your data, plain HTTP or unnamed endpoints |
| File access | 12 | Reading the home directory or outside the workspace, writing/deleting outside it, scanning everything |
| Shell & code | 14 | Arbitrary shell commands, downloading and running code at runtime, evaluating dynamic code |
| Secrets | 14 | Credential store/keychain access, reading keys/passwords/tokens, reading environment variables |
| Automatic sending | 10 | Sending messages/email/posts automatically, no review step, contacting third parties |
| Provenance | 8 | Unknown or anonymous publisher, no source repository, unsigned release |
| Version pinning | 7 | Unpinned or "latest" version, silent auto-updates, no checksum |
| Tests & docs | 7 | No tests, no changelog, no usage examples or safety notes |

Checked boxes and manifest keyword matches both add points, capped per category so the same risk described twice is not counted twice. Protective signals in the manifest (read-only, workspace-scoped, no network/shell/secrets, asks before sending, pinned version, published checksum, signed release, tests, public source, changelog) are listed for context but never subtract points — a reassuring sentence should not cancel a declared capability.

Verdicts: under 25 is an install candidate, 25–64 is sandbox first, 65+ is refuse as-is. Three combinations refuse at any total: secret access plus an outbound network path, automatic sending plus secret access, and broad permissions plus shell access. A single category at 80%+ of its maximum (with a total of at least 14) forces at least sandbox first.

## Privacy and safety

- Client-side only. Pasted text is never sent anywhere and never stored (no local/session storage, no cookies).
- Zero external assets: no scripts, stylesheets, fonts, or images are loaded, and the file contains no external URLs.
- Strict Content-Security-Policy meta: `default-src 'none'`, inline script/style only, `connect-src 'none'`, so the page cannot make network requests.
- Pasted text is never inserted as HTML; all rendering uses `textContent`. Reasons shown are fixed strings from the scoring model, never excerpts of your paste.
- Samples are fictional manifests written for this tool. They describe declared capabilities in plain fields; they contain no instructions addressed to an agent and no real names, credentials, or endpoints.

## Accessibility

- Fieldset/legend per category, labelled checkboxes and textarea, `aria-live` status announcements, visible focus outlines, full keyboard and touch operation.
- Touch targets at least 44px; layout works down to 320px wide.
- Dark mode via `prefers-color-scheme`; text/background pairs chosen for WCAG AA contrast in both schemes.
- Verdicts and scores are words and numbers, never color alone.

## Honest limits

This checklist **cannot prove a skill is safe**. It reads what a skill declares and what you tell it; it does not run the skill, read its code, verify its publisher, or know whether the manifest is honest. Keyword matching can miss euphemisms and can flag harmless mentions (for example, "no shell access" written differently, or a changelog that says a risk was removed). A low score means "few declared risks matched these patterns", not "safe". Use it to decide where to look closer: read the source, pin the version, sandbox first, and grant the narrowest access that works.

## Files

- `index.html` — the whole app (markup, styles, scoring model, samples).
- `README.md` — this file.
