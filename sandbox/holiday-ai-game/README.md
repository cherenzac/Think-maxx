# holiday-ai-game

Sleigh Packer, a small holiday AI game in one static HTML file.
No build step and no external dependencies. It works offline and
on mobile width.

## How to play

Open `index.html` in a browser.

Each round deals 8 gifts. Every gift has a weight in kilograms and
a joy score. The sleigh holds at most 24 kg.

1. Tick the gifts you want to pack. The weight and joy meters
   update as you choose, and the weight meter turns red if you go
   over the limit.
2. Press **Check my packing** to score your sleigh against the
   best possible packing for that round.
3. Press **Ask the AI elf for a hint** if you want one nudge
   toward the best packing.
4. Press **New round** for a fresh set of gifts. Your best score
   this session is kept at the top of the page.

## How the AI elf plays

This is the classic knapsack problem. With 8 gifts there are 256
possible combinations. The AI elf solves it exactly with dynamic
programming: it builds a table of the best joy achievable for
every weight limit, then walks the table backwards to recover
which gifts achieve that score.

You are playing by intuition. The elf is playing by search.
Matching its score means your packing is provably the best one
the round allows.

## Files

- `index.html` is the whole game: markup, styles, and script.
  The game logic (`makeRound`, `scoreSelection`,
  `optimalPacking`, `judge`) is kept separate from the page code,
  so it can also be loaded and tested outside the browser.
