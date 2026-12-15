# SOP Recorder

Record a workflow as numbered steps with optional screenshots. Reorder or delete steps, then export Markdown or printable HTML with screenshots embedded and a last-verified date.

Open `index.html` in a browser, or use the published ThinkMax page. It
runs fully offline. No account, no upload, no telemetry, no API key.

## Try it

1. Load the sample guide. Three steps appear in order.
2. Move step 2 up. The order changes everywhere, including exports.
3. Add a step with a screenshot. It shows in the list and in the HTML export.
4. Download Markdown. Steps are numbered, with the last-verified date at the top.

## Limits

Manual capture only; it does not watch your clicks. No automatic redaction or sensitive-content detection. Markdown export names screenshot files rather than embedding them; HTML embeds them.

## Tests

```
python3 test_skydive_tools.py
```

Run from the sandbox folder, one level up from this tool. The suite extracts each tool's core logic,
runs the acceptance cases under Node, and checks every page for its
content security policy, canonical URL, and absence of external
resources. Requires Python 3 and Node.

## Origin

Built for ThinkMax after studying step-capture documentation workflows. Behavior studied, implementation original. No copied code,
assets, or branding.
