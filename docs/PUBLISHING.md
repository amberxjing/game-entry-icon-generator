# Publishing Checklist

Use this checklist before pushing the skill to GitHub.

## Recommended Repository Shape

Publish the `game-entry-icon-generator/` folder as the repository root.

Required files:

- `README.md`
- `SKILL.md`
- `agents/openai.yaml`
- `references/icon-semantics-map.md`
- `references/ui-fidelity-rules.md`
- `references/prompt-template.md`
- `references/iteration-process.md`
- `scripts/slice_icon_grid.py`
- `docs/USAGE.md`

Optional but useful:

- `examples/<game-slug>/preview.png`
- `examples/<game-slug>/*.png`
- `LICENSE`

## Before Push

1. Remove local-only files such as `.DS_Store`.
2. Keep generated examples only if they are intentionally part of the public repo.
3. Make sure example images do not copy official game logos, exact characters, or proprietary UI assets.
4. Confirm the public examples linked from `README.md` are the intended examples, such as `examples/lost-light/preview.png` and `examples/onmyoji/preview.png`.
5. Run the slicing script help command:

```bash
python3 scripts/slice_icon_grid.py --help
```

6. Check active generation instructions for old wording conflicts:

```bash
rg "简约精致" SKILL.md references/prompt-template.md references/ui-fidelity-rules.md
```

7. Confirm the README links work:

```bash
rg "\\]\\(" README.md docs
```

## Suggested GitHub Metadata

Repository name:

```text
game-entry-icon-generator
```

Description:

```text
Codex skill for generating simple, consistent mobile game entry icons from game style references and entry labels.
```

Topics:

```text
codex-skill, game-ui, icon-generation, mobile-game, image-generation, ui-assets
```

## Suggested First Release Notes

```markdown
## v0.1.0

Initial public release.

- Adds the `game-entry-icon-generator` Codex skill.
- Supports game-style extraction from game names, screenshots, or written style descriptions.
- Uses a batch-grid-first workflow for faster, more consistent icon sets.
- Includes local slicing script for converting grid sheets into individual PNG assets.
- Adds UI fidelity, distinctiveness, and small-size readability rules.
- Includes user guide and publishing checklist.
```

## Image Example Policy

For public examples:

- Prefer generated original examples inspired by a broad genre or game style.
- Do not include official logos, exact character faces, copied UI panels, or cropped game screenshots.
- If using a real game name as style context, describe the output as style-adapted rather than official.
- Keep source prompts and final images aligned with the skill's safety rule: use visual language, not owned assets.

## README Image Slots

After adding images, update `README.md` with something like:

```markdown
## Examples

| Style | Preview | Entries |
|---|---|---|
| Tactical marketplace | ![Tactical marketplace preview](examples/tactical-marketplace/preview.png) | Buy, Sell, Favorites, Listings |
| Fantasy MOBA | ![Fantasy MOBA preview](examples/fantasy-moba/preview.png) | Hero, Recharge, Event, Ranking |
```
