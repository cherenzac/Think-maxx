# Local model picker

ThinkMax Think Best tool — 2026-12-26 (America/Los_Angeles).
Supersedes: nothing (first build). Changed: initial version.
Tool 50 in the Think Best set. Type: Tool. Category: Code & Tools.

Status: published Dec 26, 2026.

## What it is

A single-file tool (`index.html`, no external assets) with a four-question quiz: usable memory
(RAM/VRAM), main task type, speed-vs-quality preference, and context
need. It recommends a generic model size class (3B/7B/14B/32B/70B,
quantized) with a memory budget after headroom and context reserve, a
size-class table with rough 4-bit/8-bit footprints, and runtime
considerations (quantization choice, graphics-memory fit, shared-memory
pressure, measuring tokens/sec yourself). Three fictional preset machines
load from demo controls near the top. A plain-text summary can be copied.

Generic size classes only: no specific model recommendations and no
vendor benchmark claims, by design.

## Honest limits

- Size is not quality; training, architecture, and fine-tuning matter,
  and newer small models can beat older large ones.
- Memory figures are rounded planning estimates; actual use varies with
  quantization scheme, context, batch size, and runtime.
- Speed depends on memory bandwidth, which the quiz does not know.
- License and weight provenance are the user's to check; local does not
  guarantee the surrounding app is private.
- Largest class here may still trail frontier hosted models on hard
  reasoning.

## Checks

- Exact CSP meta per Think Best standard; no network, storage, or
  external assets; `textContent` only, no `innerHTML`.
- Breadcrumb ThinkMax > Think Best > name, back-to-cupboard link,
  type + category shown, solid-color hero, sentence-case labels, no
  shadows, 14px radius, pill buttons only.
- Keyboard and touch: native radio inputs/buttons, 44px targets,
  focus-visible outlines, aria-live verdict and status.
- AA palette in light and dark (OS preference plus manual toggle),
  320px layout, reduced-motion respected.
- No personal name, email, or city anywhere. Fictional presets only.
- Logic tested with node (picker rules across memory/task/preference/
  context combinations); see the build report for counts.
