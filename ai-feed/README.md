# AI Feed

A social-media-style page for top AI activity. Each card is one line: what
happened, in plain words, plus the source, the date, and a link to the
original post or article. Category chips at the top filter the feed.

Single static page, no build step, no external libraries, no external
images. Card visuals are CSS gradients with inline SVG icons, so nothing
expires or breaks.

## How it works

All content lives in one data array, `FEED_ITEMS`, inside `index.html`.
The page renders one card per item and builds the filter chips from the
categories present in the data.

Each item needs five fields:

- `category` — one of Models, Safety, Industry, Policy, Community, Research
  (a new category still renders, with a neutral visual)
- `summary` — one line, plain words, what actually happened
- `source` — publication or community name
- `date` — `YYYY-MM-DD`, the day the news landed
- `url` — link to the original post or article

## Nightly refresh

The nightly ThinkMax run refreshes this page by editing data only:

1. Scan public sources for the last 48 hours of top AI activity: model
   releases, notable demos, research, industry moves, policy, and what
   the communities (Reddit, X via public search) are arguing about.
   Public sources only, no logins.
2. Pick the 10-15 strongest items, newest first. One-line summaries in
   plain words. Link the original post or article, never a guessed URL.
3. Replace `FEED_ITEMS` in `index.html` and set `FEED_UPDATED` to today.
4. Do not add image URLs. Card visuals stay CSS/SVG so the page never
   shows a broken or expired image.
5. Commit as one small commit: "Refresh AI Feed: <date>, <n> items".

## Run it

Open `index.html` in any browser. That is the whole setup.
