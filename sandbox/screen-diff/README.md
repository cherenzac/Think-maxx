# Screen Diff

Compare two equal-size screenshots locally. Count changed pixels past a per-channel threshold, list exact coordinates, paint the changes magenta, and export a highlighted PNG plus a JSON report with a pass or fail verdict against your tolerance.

Open `index.html` in a browser, or use the published ThinkMax page. It
runs fully offline. No account, no upload, no telemetry, no API key.

## Try it

1. Click Sample: identical. The verdict is Pass with zero changed pixels.
2. Click Sample: one pixel changed. One changed pixel is reported at x=320, y=180.
3. Click Sample: button moved. The changed region and count show the shift.
4. Load two real screenshots of the same size and compare. Different sizes are rejected, never scaled.
5. Download the highlighted PNG and reopen it. Changed pixels are magenta.

## Limits

Per-channel threshold only. No scaling, alignment, perceptual matching, or anti-aliasing smarts. Transparent pixels are composited on white. Limit 16 megapixels per image.

## Tests

```
python3 test_skydive_tools.py
```

Run from the sandbox folder, one level up from this tool. The suite extracts each tool's core logic,
runs the acceptance cases under Node, and checks every page for its
content security policy, canonical URL, and absence of external
resources. Requires Python 3 and Node.

## Origin

Built for ThinkMax after studying pixel-comparison and visual-QA workflows. Behavior studied, implementation original. No copied code,
assets, or branding.
