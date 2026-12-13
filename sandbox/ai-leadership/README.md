# ai-leadership

One AI leadership story a day from the Bay Area, plus a stack-ranked
index of AI transformation leaders. A static site: no build step, no
external assets, no accounts, no forms, no tracking, no network calls.

## Open it

Open `index.html` in any browser, straight from disk. The index shows
today's featured story and the full ranked list, with All / Featured /
Queued filters and a name search. Each story is its own page under
`stories/`, named `YYYY-MM-DD-<slug>.html`, so a single story can be
shared as one link once the site is hosted.

## The daily routine

Each day the nightly run adds one story:

1. Pick the next queued leader, or add a new Bay Area leader to the
   ranked list. One new person per day, never a repeat.
2. Find one consequential decision or story from the last three
   years. Something that changed a company, a market, or the terms
   of the AI race. Not a funding announcement on its own.
3. Verify facts and links from public sources. Official bio pages
   first. LinkedIn, X, and personal sites only when the account is
   verified as theirs. Never guess a profile URL. If a link cannot
   be verified, leave it out and say so in the run report.
4. Write the story in plain language: the person, the decision,
   what it cost, why it matters now, and one leadership lesson a
   builder can use. Original prose, sources linked, no copied text.
5. Add the story page under `stories/`, mark the leader featured in
   the `LEADERS` data in `index.html` with the story path and date,
   update the featured card to the new story, and re-check the
   stack rank scores.
6. Commit, read back live, and report. If a write approval is
   pending, report that plainly instead of waiting in chat.

## Scoring

Each leader is scored 1 to 5 on consequence, transformation, reach,
and story strength. Combined score is out of 20. Scores are opinions
and get revisited as stories land. The ranking is a map for choosing
who to write about next, not a claim of objective truth.

## Safety and abuse resistance

- Static files only. There is nothing to post to, log into, or
  submit, so there is no surface for bots to abuse.
- A content-security policy on every page blocks injected scripts,
  external resources, and form submission.
- Every outbound link is https with `rel="noopener noreferrer"`.
- Portraits are initials in a circle, never hotlinked photos. Each
  story links to the official bio page for the real image, which
  avoids broken hotlinks, tracking pixels, and photo misuse.
- Public figures, public sources, linked. No private contact
  details, no personal data about anyone running this site.
- All rendered text is HTML-escaped in the index script.

## Files

- `index.html` is the front page: featured story, ranked index,
  filters, search, and the `LEADERS` data array.
- `stories/` holds one HTML page per daily story.
