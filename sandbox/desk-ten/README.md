# Desk Ten

**[Open Desk Ten](https://cherenzac.github.io/Think-maxx/sandbox/desk-ten)**

Choose **Watch demo** on any card to see a sample input and its result. Choose **Use tool** to work with your own files.

Ten browser tools for everyday work, built as one offline HTML file. Each project includes a Skydive practice prompt and a test you can repeat with sample data.

**[Download index.html](https://raw.githubusercontent.com/cherenzac/Think-maxx/main/sandbox/desk-ten/index.html)** using Save Link As, then open it in a current desktop Chromium browser. No build, account, telemetry or API key. Try **Tab archive → Try example → Build archive → Download tabs.txt**. Close the browser, reopen the HTML and restore the backup. Opening a saved link will visit that website.

This first implementation was built with Codex and exercised with Playwright. The prompts are for future Mac sessions. No Skydive run or native app parity is claimed. The tools implement narrow behaviors independently, with original styling and no copied product assets.

## Which projects are worth repeating?

This is an editorial order based on visible adoption, a specific problem and a result that someone else can verify in under a minute. Counts are approximate snapshots from Dec 15, 2026. Store users, GitHub stars and individual reports measure different things. None establish sales or the market size for this suite. Add the fragment to the local file URL to jump directly to a tool.

| Project | Demand signal | Behavior to build from scratch | How to prove it |
|---|---|---|---|
| 1 · Tab archive · `#tabs` | [OneTab](https://chromewebstore.google.com/detail/onetab/chphlpgkkbolifaimnlloiipkdnihall) lists 2M users. [Session loss](https://www.reddit.com/r/chrome/comments/1rctjx8/) makes portability useful. | Accept pasted HTTP(S) URLs or OneTab text, deduplicate normalized URLs and export a readable file. | Restart with a fresh browser profile. Restore two distinct links from a file with duplicates. |
| 2 · JSON desk · `#json` | [JSON Formatter](https://chromewebstore.google.com/detail/json-formatter/bcjindcccaagfpapjjmafapmmgkkhgoa) lists 2M users. [Developers question uploads](https://www.reddit.com/r/SideProject/comments/1xkr1qk/). | Parse locally, format and export just a JSON Pointer selection. | Extract false from a nested array and reject a missing field. |
| 3 · Batch resize · `#resize` | [Squoosh](https://github.com/GoogleChromeLabs/squoosh) has about 26K stars. [Batch workflow request](https://www.reddit.com/r/prettyusefulwebsites/comments/1w0wprf/). | Resize up to 12 stills with one shared width and quality setting. | Inspect downloaded JPEGs. A 400×200 image becomes 200×100 and a 20×20 stays unchanged. |
| 4 · CSV cleanup · `#csv` | [Excel users want entire rows removed by one field](https://www.reddit.com/r/excel/comments/y8z1lc/). | Keep the first record per trimmed key and retain every blank key. | Verify commas and line breaks inside quoted fields survive export. |
| 5 · File twins · `#twins` | [A reported duplicate cleanup failure](https://github.com/qarmin/czkawka/issues/1187) illustrates the cost of destructive mistakes. | Hash equal-size candidates, export a report and leave all files intact. | Two identical files and a same-size decoy must yield exactly one pair. |
| 6 · Screen cover · `#mask` | [A local redaction use case](https://www.reddit.com/r/ChatGPT/comments/1w8j8az/). | Draw opaque boxes, undo and export a flattened PNG. | Reopen the PNG and sample a covered pixel and an uncovered one. |
| 7 · Text changes · `#diff` | [WinMerge](https://github.com/WinMerge/winmerge) has about 9.5K stars. | Align lines by longest common subsequence and export a readable difference report. | A middle insertion should produce one addition and leave subsequent lines intact. |
| 8 · Subtitle shift · `#srt` | [Subtitle Edit](https://github.com/SubtitleEdit/subtitleedit) has about 15K stars. [Timing questions](https://www.reddit.com/r/mpv/comments/yxwt0f/). | Apply a fixed millisecond correction to standard numbered SRT cues. | Add 500 ms to 59.800 s, verify 60.300 s and reject negative starts. |
| 9 · Contrast check · `#contrast` | [Colour Contrast Checker](https://chromewebstore.google.com/detail/colour-contrast-checker/nmmjeclfkgjdomacpcflgdkgpphpmnfe) lists 40K users. | Compute relative luminance and [AA contrast thresholds](https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html) for opaque text colors. | Black on white is 21 to 1. Identical colors are 1 to 1. |
| 10 · Screen diff · `#pixels` | [QA teams ask how to compare screenshots](https://www.reddit.com/r/QualityAssurance/comments/1gz38pw/). [Pixelmatch](https://github.com/mapbox/pixelmatch) is a reference. | Compare RGB channels on equal-size images, count changes and export a highlighted image. | Start with identical images. Change one pixel, verify its coordinates in the exported PNG and reject different dimensions. |

## How to run a Skydive experiment

Pick one row. Read the task and the pass condition before showing the agent the implementation. Use a clean folder for each attempt. Keep synthetic fixtures and a separate reference screenshot. Skydive sees the desktop, so close unrelated windows and hide notifications. [OpenAI guide](https://help.openai.com/en/articles/20001745-using-skydive-on-your-mac).

> Study the public workflow named in this row with synthetic data. Write a short spec for the single behavior in column three. Include inputs, transitions, errors, export format and the pass condition in column four. Identify observations and assumptions separately. Have Codex build an independent offline version in a new folder. Use original code and visual design. Run the example yourself. Reopen the saved output in another application. Compare the actual result with the expected result. Send a reproducible failure to Codex, then rerun the original test and one new edge case. Limit this to three repair rounds. Save evidence and remaining gaps. Stop before publishing, sending data or changing the reference.

Record the build time, number of human interventions, first failure, repair attempts and final result. In a short video, show the finished output first, then the failure, then the rerun. Publish the test fixture beside the code. A useful demo lets a stranger repeat the claim.

## Field notes from launch week

These are reported experiments and design lessons. Linked social posts are leads, not independent verification of timings, engagement, autonomy or performance. Several implementations share an idea, so count each use case once when estimating demand.

| Report | Takeaway for a build |
|---|---|
| [Freefall](https://x.com/walidbou07/status/2132636600739778992) · [repository](https://github.com/walidboulanouar/freefall) | Separate the model provider from the actions and test the same task across configurations. |
| [Notes](https://x.com/nicbstme/status/2132679570008760400) | Turn an observed workflow into a specification. Check persistence after restart as well as appearance. |
| [Clock](https://x.com/VaibhavSisinty/status/2132872081692098583) | Exercise the end state. A working Start button says little about Stop or Reset. |
| [Remote voice](https://x.com/rileybrown/status/2132711970751082558) | Treat a missing input or handoff as its own small product. |
| [CapCut](https://x.com/carverfomo/status/2132901384764723682) | Open the exports and check timestamps, dimensions and captions. |
| [Chart research](https://x.com/jukan05/status/2132693832068386900) | Record the original source and an independent comparison period. |
| [Thumbnail](https://x.com/RayFernando1337/status/2132936804940571126) | Check the saved file and destination before any upload. |
| [OpenDive](https://x.com/zicojiao/status/2132865692789879280) | Use a published task as a repeatable benchmark. |
| [Streaming interaction](https://x.com/SteelmanLabs/status/2132855278462984613) | Measure first action and successful completion separately. |
| [Alternative implementation](https://x.com/karankendre/status/2132860807604232481) | Remove account requirements where the core task can run offline. |
| [Cloudglide](https://x.com/zqkrq/status/2132914215119929546) | Document the model, hardware and task before comparing speed. |
| [Regional access](https://x.com/bentossell/status/2132788328110215339) | Check platform availability early. Access workarounds are weak evidence of recurring product demand. |
| [Fast parallel actions](https://x.com/Sushilk91/status/2132691038489981425) | Prefer previews and reversible output. Keep deletion outside the duplicate finder. |
| [Wake word](https://www.reddit.com/r/ChatGPT/comments/1yl488j/) | Measure time spent listening while idle. |
| [Claude Code handoff](https://www.reddit.com/r/ClaudeAI/comments/1yl7haw/) | Require an explicit completion report from the tool doing the work. |
| [Paperwork and editing](https://www.reddit.com/r/OpenAI/comments/1ylkukx/) | Separate drafting from final submission. |
| [Travel search](https://www.reddit.com/r/ChatGPT/comments/1yl10bz/) | Write all constraints before browsing and check each result against them. |
| [Keynote and Resolve](https://www.youtube.com/watch?v=p-o3cCNQhPc) | Check editable source files as well as rendered output. |
| [Voice-driven video editing](https://www.youtube.com/watch?v=91J8-553lLk) | Keep a category for steps the observer could not verify. |

## Limits and tests

- In-memory work disappears when switching tools. Export first. Tab archive accepts manual input and cannot recover tabs that were never exported. Links and backups may contain private tokens.
- Use modest, trusted files. JSON follows JavaScript numeric precision and duplicate-key behavior. CSV preserves formulas as text, which spreadsheet software may execute. Inspect unknown data before opening in a spreadsheet.
- Image tools handle still PNG, JPEG and WebP up to 16 megapixels each. Transparent pixels are composited on white. Screen cover requires manual inspection and provides no automatic detection. Screen diff uses a simple per-channel threshold, with no scaling, perceptual matching or alignment.
- File twins reads up to 100 MB per file. It reports names and hashes without paths. Subtitle shift handles a constant offset only. Text changes is limited to 1,500 lines per side. Contrast check covers solid text colors only.
- Tests use temporary synthetic files. Run in this folder with Python 3 and a Chromium browser.

```sh
python -m pip install pillow playwright
python -m playwright install chromium
python test_desk.py
```

Alternatively set CHROMIUM to an installed Chromium executable. The suite exercises all ten tools, verifies selected exports and a fresh browser restore, checks for horizontal overflow at 375 px, and fails on observed HTTP requests or page errors. Browser coverage so far is desktop Chromium.
