# Context Window Quest

A turn-based terminal game about managing an AI agent's context
window. Over 8 rounds of tasks, you spend a limited token budget on
how much context to load before answering, and try to finish with
high answer quality. Loading everything is safest but expensive;
answering from memory is free but weak and risky. The skill is
matching the context strategy to each task.

Node 18 or newer, standard library only. No dependencies, no
network, and no files are read or written during play.

## How to run

```sh
node game.js            # default seed 42
node game.js --seed 7   # a different task order and rolls
node game.js --help     # usage and rules summary
```

The game runs interactively in a terminal and also accepts piped
stdin, one choice per line.

## Rules

- You start with a token budget of **100** and a quality score
  of **0**, and play **8 rounds**.
- Each round shows a task card with a hint, your budget remaining,
  and your quality so far. Type `1`-`4` and press Enter.
- You **win** by finishing all 8 rounds with quality at or above
  the win threshold of **96**. Below 96 is a loss. Either way the
  game prints a final summary line naming the outcome, your final
  quality, and your budget remaining.
- Quality never drops below 0.
- Type `q` or `quit` at any prompt to end early with a partial
  summary. Running out of input (EOF) mid-game also ends the game
  early. Neither counts as a win.
- An invalid choice (blank, `0`, `5`, `abc`, ...) prints a
  reprompt message and repeats the same round. Budget, quality,
  and round number do not change.
- Choosing an action you cannot afford is rejected with a message
  naming the cost and your remaining budget. The round is not
  consumed, so you can pick a cheaper action instead.

### Actions

| # | Action             | Cost | Quality                          |
|---|--------------------|------|----------------------------------|
| 1 | Load full context  | 22   | +15                              |
| 2 | Summarize first    | 12   | +11                              |
| 3 | Retrieve snippets  | 6    | +6 to +10 (seeded roll)         |
| 4 | Answer from memory | 0    | +3, seeded risk of a -5 penalty  |

### Task hints and the fit bonus

Each task hint points at one best-fit action. Choosing it adds a
**+3 quality bonus** on top of the action's gain:

| Hint                                       | Best fit |
|--------------------------------------------|----------|
| "exact details matter most here"           | 1        |
| "the main points are enough here"          | 2        |
| "a few key passages hold the answer"       | 3        |
| "this is common knowledge"                 | 4        |

Spending on full context every round does not work: after four
rounds only 12 tokens remain, so action 1 becomes unaffordable.
Answering from memory every round is far too weak to reach 96.
A winning game mixes actions and follows the hints where the
budget allows.

## Determinism and seeds

`node game.js [--seed N]`, default seed 42. Seed `0` is valid.
All randomness (task order, retrieval gains, memory penalties)
comes from a seeded generator implemented in `game.js`; no
unseeded randomness is used. The same seed with the same inputs
produces identical output, byte for byte.

## Documented sequences (default seed 42)

### Winning sequence

Enter these choices in order:

```text
1 1 2 4 4 4 2 1
```

Each choice matches its task hint, and the total cost is 90
tokens. The game ends with this exact final summary line:

```text
Final result: WIN - quality 100 (threshold 96), budget remaining 10.
```

Scripted version of the same game:

```sh
printf '1\n1\n2\n4\n4\n4\n2\n1\n' | node game.js --seed 42
```

For contrast, entering eight `4`s (always answer from memory)
ends with:

```text
Final result: LOSS - quality 23 (threshold 96), budget remaining 100.
```

### Unaffordable-action sequence

Enter these choices in order:

```text
1 1 1 1 1 4 4 4 4
```

The first four choices load full context and leave 12 tokens.
The fifth choice tries action 1 again in round 5 and is rejected
with this exact line, without consuming the round:

```text
Cannot afford action 1: cost 22 tokens, budget remaining 12.
```

The four `4`s then finish rounds 5-8 from memory, and the game
ends with this exact final summary line:

```text
Final result: LOSS - quality 79 (threshold 96), budget remaining 12.
```

## Exit codes

- `0` - game completed (win or loss), quit with `q`/`quit`, end
  of input mid-game, or `--help`/`-h` (usage and rules on stdout).
- `1` - usage error: an invalid seed (non-numeric, negative,
  missing value, or larger than `Number.MAX_SAFE_INTEGER`), an
  unknown flag, or extra positional arguments. Usage is printed
  to stderr.

## Files

- `game.js` - the whole game.
- `README.md` - this file.
