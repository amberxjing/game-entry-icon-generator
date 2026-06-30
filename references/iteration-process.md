# Iteration Process

This note documents why the skill was upgraded after the first real test.

## Test Case

Game style: 王者荣耀 / Honor of Kings direction.

Entries:

- 购买角色
- 我的收藏
- 出售角色
- 我的出售
- 角色转移
- 游戏充值

Chosen setup:

- `160x160 PNG`
- unified shield/badge container
- blue/gold fantasy MOBA style

## Observed Problems

The first generated set was structurally consistent, but not good enough for production UI:

- The border was too large, so the central symbols were too small.
- Each icon had too many visual layers: frame, inner frame, top crystal, bottom arc, glow, and subject.
- The central symbols were not iconified enough; they looked assembled from simple shapes.
- The line work felt scattered and visually noisy.
- The material treatment lacked premium depth; gradients alone did not create a polished game UI feel.
- The original workflow lacked quality controls; a later sample-first fix improved control but created too many interruption points.
- The one-image-per-icon workflow was slow and increased the chance of style drift across the set.
- Later output became over-complex when prompts asked for premium material but did not cap tiny details tightly enough.

## Skill Changes

The skill now adds:

- UI fidelity rules with hard proportion constraints.
- A silent default visual fidelity mode updated to `简单精致`.
- A grid-first generation flow that creates one batch sheet by default, then slices individual PNGs locally.
- Complexity budgets for symbol, modifier, and decoration count.
- Stronger prompt templates for thinner frames, larger subjects, simpler materials, and small-size readability.
- Image 2.0 as the default final image generation path.
- Scripts limited to post-processing and grid slicing, not final hand-drawn game icon creation.
- Small-size QA at `65x65` and `48x48`.

## Current Recommended Flow

1. Require game name and entry labels; ask for both together if either is missing.
2. Extract a compact game style direction from written description, reference image, or current game references, then ask the user to confirm it.
3. Map every entry to a distinct symbol and propose one unified container shape, then ask the user to confirm the entry imagery and unified shape.
4. Apply remaining defaults silently: `160x160 PNG` export and `65px简单精致` fidelity.
5. Generate the full PNG set as one or more grid sheets with one locked shared style brief.
6. Slice grid sheets with `scripts/slice_icon_grid.py`.
7. Run consistency, `65x65` small-size QA, and distinctiveness QA.
8. Regenerate only failed or overly similar cells/icons while preserving the locked style.

## Local Iteration Log

### 2026-06-29: Simpler icons and grid-first batch generation

Trigger:

- User feedback: generated icons were too complex, with too many details.
- User feedback: one-image-per-icon generation was too slow; batch generation followed by slicing should be faster.

Implemented changes:

- Changed the default fidelity mode from a detail-prone refinement direction to `简单精致`.
- Tightened the complexity budget: one container, one primary symbol, one optional semantic modifier, and no decorative accent by default.
- Tightened proportion rules: frame thickness target `4%-8%`, maximum `10%`; primary symbol target `66%-78%` of usable inner area.
- Updated the workflow to generate one or more equal grid sheets first, then slice them into individual PNGs.
- Added `scripts/slice_icon_grid.py` for local slicing, resizing, Chinese label file names, and contact-sheet preview generation.
- Updated `references/prompt-template.md` with a batch grid prompt, stricter negative prompt, and grid-specific generation notes.
- Updated `agents/openai.yaml` so the skill listing reflects simple icons from batch grids.
- Synced the same changes into the installed Codex skill at `/Users/xj/.codex/skills/game-entry-icon-generator`.

Validation:

- Ran `quick_validate.py` for both local and installed skill folders; both passed.
- Tested `scripts/slice_icon_grid.py` with a temporary 2x2 sheet; it produced four separate PNG icons and `preview.png`.

### 2026-06-30: Mandatory confirmation gates and distinctiveness control

Trigger:

- User feedback: the skill should always ask for game name plus entry labels, game style confirmation, and entry imagery plus unified shape confirmation.
- User feedback: the generated Lost Light / 萤火突击 set had overly high visual similarity between icons.

Implemented changes:

- Updated `SKILL.md` so generation has three mandatory gates before image creation: game and entry labels, game style confirmation, entry imagery plus unified shape confirmation.
- Added `Distinctiveness Rules` to prevent the set from becoming the same container with tiny swapped props.
- Updated `references/prompt-template.md` with a distinctiveness constraint in the shared brief, a grid-specific warning against repeated inner silhouettes, and negative prompt language for near-duplicate icons.
- Updated `项目文档.md` so the workspace overview matches the new flow.
- Synced the same `SKILL.md`, `prompt-template.md`, and iteration note changes into the installed Codex skill at `/Users/xj/.codex/skills/game-entry-icon-generator`.

### 2026-06-30: GitHub publishing docs and delivery contract

Trigger:

- User wanted to publish the skill to GitHub and needed stronger README, user-facing usage instructions, image example slots, and any missing skill-side documentation.

Implemented changes:

- Added a public `README.md` for the skill with purpose, output contract, installation, usage, structure, slicing example, and GitHub metadata.
- Added `docs/USAGE.md` from a user perspective, including how to ask, what the skill confirms, what it outputs, and how to request revisions.
- Added `docs/PUBLISHING.md` with repository shape, pre-push checks, release notes, metadata, and README image slots.
- Added `examples/README.md` to define where future preview images and exported PNG examples should go.
- Added `.gitignore` for local cache and scratch output files.
- Updated `SKILL.md` with a Delivery Contract so generated assets are saved as individual PNGs, `preview.png`, optional source grid, and a compact final summary.

### 2026-06-30: 65px display-size readability update

Trigger:

- User feedback: the generated icons still looked too fine and too detailed for real king-kong entry usage.
- User noted these icons are usually displayed around `65x65`, so details that look acceptable in a large generated image become blurry when reduced.

Implemented changes:

- Updated `SKILL.md` to define `65x65` as the primary readability target and changed the default visual fidelity mode to `65px简单精致`.
- Tightened UI proportions in `references/ui-fidelity-rules.md`: frame target `3%-6%`, maximum `8%`; primary symbol target `70%-82%` of usable inner area.
- Added a `65px Display Target` rule: use broad silhouettes, large color/value blocks, and avoid non-essential details that become smaller than roughly `4px` at `65x65`.
- Updated `references/prompt-template.md` so prompts no longer reward high-resolution surface detail; quality should come from clear shape, edge separation, broad bevels, and simple material cues.
- Updated `scripts/slice_icon_grid.py` so `--preview` also writes `preview_65.png` by default for small-size QA.
- Synced the same changes into the installed Codex skill at `/Users/xj/.codex/skills/game-entry-icon-generator`.
