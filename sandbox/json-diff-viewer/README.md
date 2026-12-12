# JSON Diff Viewer

A single static HTML page that diffs two pasted JSON blobs. No build step,
no external dependencies, no server — it works offline. Open `index.html`
in any browser.

## What it does

- Paste JSON into the **Original** and **New** boxes and press **Compare**.
- Every leaf key is shown in a table with its status:
  - **Added** (green) — key exists only in the new JSON.
  - **Removed** (red) — key exists only in the original JSON.
  - **Changed** (amber) — key exists in both, with a different value.
  - **Unchanged** (grey) — same value in both.
- A summary line counts added, removed, changed, and unchanged keys.
- Nested objects and arrays are flattened into dotted paths
  (for example `settings.theme`, `tags[2]`), so differences inside
  nested structures show up as individual rows.
- **Try an example** loads a small sample pair so you can see a diff
  immediately.
- **Clear** empties both boxes and returns to the empty state.

## Error handling

- Invalid JSON shows a clear error naming which box is invalid and why;
  the page does not crash.
- If both boxes are empty, the page shows a helpful empty state instead
  of a blank page. If only one box is filled, it says which box is empty.

## How to run

Open `index.html` in a browser, or serve the folder with any static
server, for example:

```sh
python3 -m http.server 8000
```

Then visit `http://localhost:8000/`.

## Files

- `index.html` — the whole app: markup, styles, and script in one file.
