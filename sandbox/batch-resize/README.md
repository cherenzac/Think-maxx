# Batch Resize

Resize up to 12 still images to one shared width and JPEG quality, locally. Aspect ratio is kept, smaller images are never upscaled, transparency is composited on white, and each result downloads as its own JPEG.

Open `index.html` in a browser, or use the published ThinkMax page. It
runs fully offline. No account, no upload, no telemetry, no API key.

## Try it

1. Load the sample images and resize at width 200.
2. The 400x200 sample becomes 200x100. The 20x20 sample stays unchanged.
3. Download a JPEG and reopen it. Dimensions match the list.
4. Pick 13 images. The batch is rejected with the limit stated.

## Limits

Still images only, 12 at a time, JPEG output only. No zip file; downloads are one by one. EXIF data is not preserved.

## Tests

```
python3 test_skydive_tools.py
```

Run from the sandbox folder, one level up from this tool. The suite extracts each tool's core logic,
runs the acceptance cases under Node, and checks every page for its
content security policy, canonical URL, and absence of external
resources. Requires Python 3 and Node.

## Origin

Built for ThinkMax after studying single-image compression workflows and their batch gap. Behavior studied, implementation original. No copied code,
assets, or branding.
