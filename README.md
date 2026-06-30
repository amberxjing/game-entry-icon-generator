# Game Entry Icon Generator

Generate simple, consistent mobile game king-kong area entry icons as PNG assets.

This Codex skill is designed for game marketplace, account trading, activity, inventory, recharge, and navigation entry icons. It turns a game name or visual reference plus a list of entry labels into a unified icon set, preferably by generating one batch grid image and slicing it into separate PNG files.

## What It Produces

- A cohesive icon set in one game visual style.
- One PNG per entry label, usually exported as `160x160`, but designed for about `65x65` display.
- A `preview.png` contact sheet for quick review.
- A `preview_65.png` contact sheet for real-size readability QA.
- A locked generation summary covering game, style, icon shape, labels, symbol mapping, and output size.
- Optional source grid sheets when batch generation is used.

## Why This Skill Exists

Generic image prompts often create game icons that are too detailed, too similar, or inconsistent across a set. This skill adds a stricter production workflow:

- Confirm the game and entry labels before generation.
- Confirm the game style direction before generation.
- Confirm each entry's symbol mapping and the unified icon shape.
- Keep icons simple: one container, one main symbol, at most one small modifier.
- Generate icons as a batch grid first, then slice locally to reduce style drift.
- Check readability at the real small mobile UI size, especially around `65x65`.

## Example Result

The current public examples are two style-adapted icon grids:

| Game Style | Preview | Notes |
|---|---|---|
| Lost Light / 萤火突击 | <img src="examples/lost-light/preview.png" width="320" alt="Lost Light style game entry icons"> | Tactical marketplace-style entries with dark metal panels, orange accents, and large readable props. |
| Onmyoji / 阴阳师 | <img src="examples/onmyoji/preview.png" width="320" alt="Onmyoji style game entry icons"> | Japanese fantasy-style entries with paper, gold trim, red cord, jade, and soft circular frames. |

These examples demonstrate style adaptation and original symbols. They are not official game assets, logos, or copied UI icons.

## Installation

If this repository is cloned as `game-entry-icon-generator`, copy the repository folder into your Codex skills directory:

```bash
mkdir -p ~/.codex/skills/game-entry-icon-generator
rsync -a --exclude ".git" --exclude ".DS_Store" ./ ~/.codex/skills/game-entry-icon-generator/
```

Then invoke it in Codex:

```text
Use $game-entry-icon-generator to generate icons for this game:
Game: Lost Light
Entries: Buy Character, Favorites, Sell Character, My Listings, Recharge
Style: simple premium tactical UI, 65px-readable, low detail, rounded square container
```

## Basic Usage

The best request contains:

```text
Use $game-entry-icon-generator.
Game: 游戏名称
Entries: 入口1、入口2、入口3、入口4
Style: 参考截图 / 游戏名 / 文字风格描述
Shape: 圆形 / 圆角正方形 / 徽章
Size: 160x160 PNG, but optimized for 65x65 display
```

If you only provide the game name and entry labels, the skill will ask compact confirmation questions before generating.

Read the full user guide: [docs/USAGE.md](docs/USAGE.md).

## Repository Structure

```text
game-entry-icon-generator/
  SKILL.md                         # Main Codex skill instructions
  agents/openai.yaml               # Display metadata
  references/
    icon-semantics-map.md          # Entry label to icon symbol mapping
    ui-fidelity-rules.md           # Proportion and quality rules
    prompt-template.md             # Grid and single-icon prompt structure
    iteration-process.md           # Design rationale and iteration notes
  scripts/
    slice_icon_grid.py             # Slice a generated grid into PNG files
  docs/
    USAGE.md                       # User-facing usage guide
    PUBLISHING.md                  # GitHub publishing checklist
  examples/
    README.md                      # Example image policy
    lost-light/                    # Lost Light style sample grid
    onmyoji/                       # Onmyoji style sample grid
```

## Slice A Generated Grid

After generating a grid sheet, slice it into individual files:

```bash
python3 scripts/slice_icon_grid.py grid.png \
  --labels "购买角色,我的收藏,出售角色,我的出售" \
  --cols 2 \
  --rows 2 \
  --size 160 \
  --out-dir icons_out \
  --preview
```

Output:

```text
icons_out/
  购买角色.png
  我的收藏.png
  出售角色.png
  我的出售.png
  preview.png
  preview_65.png
```

## Design Constraints

- No copied official game logos, characters, UI screenshots, or proprietary icon compositions.
- No embedded text inside icons unless explicitly requested.
- Keep the frame thin and the subject large.
- Treat 65px display readability as the main quality target; 160px is only the export size.
- Avoid making icons differ only by tiny arrows, badges, color swaps, or small props.
- Avoid fine textures, hairline strokes, particle details, and tiny ornaments that blur at 65px.
- Use the game's visual language, not the game's owned assets.

## Publishing

Before publishing to GitHub, review [docs/PUBLISHING.md](docs/PUBLISHING.md).

Recommended GitHub description:

```text
Codex skill for generating simple, consistent mobile game entry icons from game style references and entry labels.
```
