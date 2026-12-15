# Caption Shift

Apply a constant millisecond offset to standard SRT cues. Cues that would start before zero are rejected with cue numbers. Malformed cues are reported, not dropped. Export corrected SRT.

Open `index.html` in a browser, or use the published ThinkMax page. It
runs fully offline. No account, no upload, no telemetry, no API key.

## Try it

1. Load the sample. Plus 500 ms moves 59.800 to 60.300, shown as 00:01:00,300.
2. Set the offset to -70000 and shift. Both cues are rejected for starting before zero.
3. Break a timestamp and shift. The malformed cue number is reported.
4. Download the corrected SRT. Cue text and numbering survive.

## Limits

Constant offset only; it cannot fix drift that grows over time. Standard numbered SRT only, no styling or positioning tags kept beyond cue text lines.

## Tests

```
python3 test_skydive_tools.py
```

Run from the sandbox folder, one level up from this tool. The suite extracts each tool's core logic,
runs the acceptance cases under Node, and checks every page for its
content security policy, canonical URL, and absence of external
resources. Requires Python 3 and Node.

## Origin

Built for ThinkMax after studying subtitle-editing and caption workflows. Behavior studied, implementation original. No copied code,
assets, or branding.
