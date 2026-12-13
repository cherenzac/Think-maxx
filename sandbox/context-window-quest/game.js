'use strict';

// Context Window Quest: a turn-based terminal game about spending a
// limited token budget on context for an AI agent, one task per round.
// Node 18+ standard library only. No dependencies, no network, and no
// files are read or written during play.

const readline = require('node:readline');

const TOTAL_ROUNDS = 8;
const START_BUDGET = 100;
const WIN_THRESHOLD = 96;
const FIT_BONUS = 3;
const DEFAULT_SEED = 42;

// The four context-loading actions. Action 3 has a seeded variable
// gain and action 4 has a seeded risk of a penalty; both are rolled
// when the action is taken. The other gains are fixed.
const ACTIONS = [
  {
    id: 1,
    name: 'Load full context',
    pastTense: 'loaded full context',
    cost: 22,
    baseGain: 15,
    menuNote: 'quality +15',
  },
  {
    id: 2,
    name: 'Summarize first',
    pastTense: 'summarized first',
    cost: 12,
    baseGain: 11,
    menuNote: 'quality +11',
  },
  {
    id: 3,
    name: 'Retrieve snippets',
    pastTense: 'retrieved snippets',
    cost: 6,
    baseGain: null, // Seeded roll: +6 to +10.
    menuNote: 'quality +6 to +10',
  },
  {
    id: 4,
    name: 'Answer from memory',
    pastTense: 'answered from memory',
    cost: 0,
    baseGain: 3,
    menuNote: 'quality +3, risk of a -5 penalty',
  },
];

// Each task has a best-fit action. Choosing it earns a small bonus,
// which is the game's version of matching context strategy to task.
const HINTS = {
  1: 'exact details matter most here',
  2: 'the main points are enough here',
  3: 'a few key passages hold the answer',
  4: 'this is common knowledge',
};

const TASKS = [
  {
    bestAction: 1,
    text: 'Summarize a long incident report with exact figures.',
  },
  {
    bestAction: 1,
    text: 'Answer questions about a detailed contract summary.',
  },
  { bestAction: 1, text: 'Compare two long design documents line by line.' },
  { bestAction: 2, text: 'Summarize a project update for a busy team.' },
  { bestAction: 2, text: 'Brief a group on a long planning document.' },
  {
    bestAction: 2,
    text: 'Condense meeting notes into decisions and next steps.',
  },
  {
    bestAction: 3,
    text: 'Find the refund rule in a large help-center archive.',
  },
  {
    bestAction: 3,
    text: 'Locate one key date buried in a large document set.',
  },
  { bestAction: 3, text: 'Find the setup step hidden in a stack of manuals.' },
  { bestAction: 4, text: 'Explain what a context window is in plain words.' },
  { bestAction: 4, text: 'List the colors in a standard rainbow.' },
  { bestAction: 4, text: 'Say how many days are in a leap year.' },
];

const USAGE_LINES = [
  'Usage: node game.js [--seed N]',
  '       node game.js --help',
];

const HELP_LINES = [
  ...USAGE_LINES,
  '',
  'Context Window Quest',
  '',
  'You manage an AI agent with a 100-token context budget.',
  'Play 8 rounds. Each round shows one task and four actions:',
  '  1) Load full context - cost 22 tokens, quality +15.',
  '  2) Summarize first - cost 12 tokens, quality +11.',
  '  3) Retrieve snippets - cost 6 tokens, quality +6 to +10.',
  '  4) Answer from memory - cost 0, quality +3,',
  '     with a seeded risk of a -5 penalty.',
  'Matching your action to the task hint adds +3 quality.',
  'Finish all 8 rounds with quality at least 96 to win.',
  'Type 1-4 and press Enter each round, or q to quit.',
  '',
  'Options:',
  '  --seed N   Seed for task order and rolls (default 42).',
  '             Seed 0 is valid. Same seed and same inputs',
  '             always produce the same game.',
  '  --help     Show this help and exit.',
  '  -h         Same as --help.',
];

// mulberry32: a small seeded generator. All gameplay randomness
// (task order, retrieval gains, memory penalties) comes from here,
// so a seed plus an input sequence fully determines the output.
function makeRng(seed) {
  // Fold a seed above 32 bits down so large seeds still differ.
  let state = ((seed % 4294967296) ^ Math.floor(seed / 4294967296)) >>> 0;
  return function nextRandom() {
    state = (state + 0x6d2b79f5) >>> 0;
    let t = state;
    t = Math.imul(t ^ (t >>> 15), t | 1);
    t ^= t + Math.imul(t ^ (t >>> 7), t | 61);
    return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
  };
}

// Shuffle a copy of the task deck with the seeded generator and
// take the first TOTAL_ROUNDS cards for this game.
function drawTasks(rng) {
  const deck = TASKS.slice();
  for (let i = deck.length - 1; i > 0; i -= 1) {
    const j = Math.floor(rng() * (i + 1));
    const swap = deck[i];
    deck[i] = deck[j];
    deck[j] = swap;
  }
  return deck.slice(0, TOTAL_ROUNDS);
}

function parseArgs(argv) {
  if (argv.length === 0) {
    return { seed: DEFAULT_SEED };
  }
  if (argv.length === 1 && (argv[0] === '--help' || argv[0] === '-h')) {
    return { help: true };
  }
  if (argv[0] === '--seed') {
    if (argv.length === 1) {
      return { error: 'missing value for --seed' };
    }
    if (argv.length > 2) {
      return { error: `unexpected extra argument "${argv[2]}"` };
    }
    const raw = argv[1];
    if (!/^\d+$/.test(raw)) {
      return { error: `invalid seed "${raw}"` };
    }
    if (BigInt(raw) > BigInt(Number.MAX_SAFE_INTEGER)) {
      return { error: `seed "${raw}" is too large` };
    }
    return { seed: Number(raw) };
  }
  if (argv[0].startsWith('-')) {
    return { error: `unknown flag "${argv[0]}"` };
  }
  return { error: `unexpected argument "${argv[0]}"` };
}

function signed(value) {
  return value >= 0 ? `+${value}` : `${value}`;
}

function printStart(seed) {
  console.log('Context Window Quest');
  console.log('You have 100 tokens and 8 rounds of tasks.');
  console.log(
    `Goal: finish all 8 rounds with quality at least ${WIN_THRESHOLD}.`
  );
  console.log('Match your approach to each task hint for +3 quality.');
  console.log(`Seed: ${seed}`);
}

function printRound(round, task, budget, quality) {
  console.log('');
  console.log(`Round ${round} of ${TOTAL_ROUNDS}`);
  console.log(`Task: ${task.text}`);
  console.log(`Hint: ${HINTS[task.bestAction]}.`);
  console.log(
    `Budget remaining: ${budget} tokens. Quality so far: ${quality}.`
  );
  for (const action of ACTIONS) {
    console.log(
      `  ${action.id}) ${action.name} - cost ${action.cost} tokens, ` +
        `${action.menuNote}.`
    );
  }
}

function printPartialSummary(roundsPlayed, quality, budget) {
  console.log(
    `Partial summary: rounds played ${roundsPlayed}/${TOTAL_ROUNDS}, ` +
      `quality ${quality}, budget remaining ${budget}.`
  );
}

async function play(seed) {
  const rng = makeRng(seed);
  const tasks = drawTasks(rng);
  let budget = START_BUDGET;
  let quality = 0;
  let roundsPlayed = 0;

  const rl = readline.createInterface({ input: process.stdin });
  const lines = rl[Symbol.asyncIterator]();

  printStart(seed);

  for (let round = 1; round <= TOTAL_ROUNDS; round += 1) {
    const task = tasks[round - 1];
    printRound(round, task, budget, quality);

    // Inner loop: invalid choices and unaffordable actions reprompt
    // on the same round without changing budget, quality, or the
    // round number, and without consuming any seeded rolls.
    let action = null;
    while (action === null) {
      console.log('Choose 1-4, or q to quit:');
      const next = await lines.next();
      if (next.done) {
        console.log('Game ended early: end of input reached.');
        printPartialSummary(roundsPlayed, quality, budget);
        rl.close();
        return;
      }
      const choice = next.value.trim().toLowerCase();
      if (choice === 'q' || choice === 'quit') {
        console.log('Game quit early.');
        printPartialSummary(roundsPlayed, quality, budget);
        rl.close();
        return;
      }
      const picked = ACTIONS.find(
        (candidate) => String(candidate.id) === choice
      );
      if (!picked) {
        console.log('Invalid choice. Please enter 1, 2, 3, 4, or q.');
        console.log(
          `Round ${round} of ${TOTAL_ROUNDS} is unchanged: ` +
            `budget remaining ${budget}, quality ${quality}.`
        );
        continue;
      }
      if (picked.cost > budget) {
        console.log(
          `Cannot afford action ${picked.id}: cost ${picked.cost} tokens, ` +
            `budget remaining ${budget}.`
        );
        console.log(
          `Round ${round} of ${TOTAL_ROUNDS} is unchanged: ` +
            `budget remaining ${budget}, quality ${quality}.`
        );
        continue;
      }
      action = picked;
    }

    budget -= action.cost;
    let gain;
    const notes = [];
    if (action.id === 3) {
      gain = 6 + Math.floor(rng() * 5);
      notes.push(`Retrieved passages were worth quality ${signed(gain)}.`);
    } else if (action.id === 4) {
      gain = action.baseGain;
      if (rng() < 0.3) {
        gain -= 5;
        notes.push('Memory missed a key detail: -5 penalty.');
      } else {
        notes.push('Memory held up this time: no penalty.');
      }
    } else {
      gain = action.baseGain;
    }
    if (action.id === task.bestAction) {
      gain += FIT_BONUS;
      notes.push(`Good fit for this task: +${FIT_BONUS} bonus quality.`);
    }
    quality = Math.max(0, quality + gain);
    roundsPlayed = round;

    console.log(`Result: ${action.pastTense}. Cost ${action.cost} tokens.`);
    for (const note of notes) {
      console.log(note);
    }
    console.log(`Quality change: ${signed(gain)}. Quality so far: ${quality}.`);
    console.log(
      `State: round ${round}/${TOTAL_ROUNDS} done, ` +
        `budget remaining ${budget}, quality ${quality}.`
    );
  }

  rl.close();
  const outcome = quality >= WIN_THRESHOLD ? 'WIN' : 'LOSS';
  console.log('');
  console.log(
    `Final result: ${outcome} - quality ${quality} ` +
      `(threshold ${WIN_THRESHOLD}), budget remaining ${budget}.`
  );
}

async function main() {
  const parsed = parseArgs(process.argv.slice(2));
  if (parsed.error) {
    console.error(`Error: ${parsed.error}.`);
    for (const line of USAGE_LINES) {
      console.error(line);
    }
    console.error('Try "node game.js --help" for the rules.');
    process.exitCode = 1;
    return;
  }
  if (parsed.help) {
    for (const line of HELP_LINES) {
      console.log(line);
    }
    return;
  }
  await play(parsed.seed);
}

main();
