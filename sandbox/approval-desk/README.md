# Approval Desk

Who stops a wrong click when a computer-use agent moves faster than the
human watching it?

Approval Desk is a working model of the approval gate: every proposed
agent action is classified by type, source, amount, and reversibility.
Reads are auto-allowed. Reversible edits and small payments get a preview.
Sends, publishes, deletes, credential use, code execution, larger
payments, and anything sourced from webpage, tool, or document content
are held for a human yes. Screen content is data, not orders, so an
instruction that arrives from the screen is flagged as possible prompt
injection and held whatever its type.

Open `index.html` in a browser, or use the published page. It runs fully
offline in the page. No account, no upload, no telemetry, no API key. The
sample queue is fictional; nothing here touches a real account, file, or
payment.

## Try it

1. Read the sample queue. Note the webpage-sourced send at the bottom:
   held and injection-flagged even though sending is already a held type.
2. Approve one held action and deny another. Watch the counts and the
   audit log.
3. Add your own action. Try a payment with no amount, then the same
   payment at $18.50, then at $240. The verdict changes with the amount.
4. Download the audit log and reopen it. Every classification and decision
   is in the JSON.

## Rules

- Auto-allowed: read-only actions instructed by the user or the agent plan.
- Preview: reversible edits; payments at or under $50 with an amount stated.
- Held: sends, publishes, deletes, credentials, code execution, payments
  over $50 or with no amount, sends with no recipient named.
- Injection flag: source is a webpage, tool output, or a document. Held
  regardless of type.

## Limits

This is a model, not a control system. It does not connect to any real
agent, and its rules are a starting policy, not a safety proof. A real
gate also needs authenticated identity, scoped permissions, rate limits,
and an emergency stop the agent cannot reach.

## Tests

```
python3 test_approval_desk.py
```

The test extracts the classifier from `index.html`, runs it under Node
against the acceptance cases, and checks the page for the content
security policy, canonical URL, and absence of external resources or
personal information patterns. Requires Python 3 and Node.

## Origin

Built for ThinkMax after studying the approval, dry-run, and
click-preview patterns that shipped with the first open-source
computer-use agents in December 2026. Behavior studied, implementation
original. No copied code, assets, or branding.
