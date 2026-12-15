# Screenshot Redactor

Load a screenshot, drag opaque boxes over private regions, undo or clear, and export one flattened PNG. The redaction is in the pixels, not in a removable layer.

Open `index.html` in a browser, or use the published ThinkMax page. It
runs fully offline. No account, no upload, no telemetry, no API key.

## Try it

1. Load the sample screenshot. It shows a name, email, token, and balance.
2. Drag a box over the token line. It turns solid black.
3. Undo removes the last box. Clear removes all of them.
4. Download the PNG and reopen it. Covered pixels are black; there is no layer to remove.
5. Export with no boxes asks first.

## Limits

Manual only. No automatic detection of names, tokens, or faces. If you miss a region, it ships. Inspect the exported file.

## Tests

```
python3 test_skydive_tools.py
```

Run from the sandbox folder, one level up from this tool. The suite extracts each tool's core logic,
runs the acceptance cases under Node, and checks every page for its
content security policy, canonical URL, and absence of external
resources. Requires Python 3 and Node.

## Origin

Built for ThinkMax after studying screenshot markup and redaction workflows. Behavior studied, implementation original. No copied code,
assets, or branding.
