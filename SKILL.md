---
name: game-entry-icon-generator
description: Generate simple, consistent game-styled king-kong area entry icons as PNG assets, preferably by creating one batch grid image and slicing it into separate icons. Use when the user wants mobile game marketplace/navigation icons, game-like entry icons, king-kong grid icons, or icons adapted to a specific game's visual style from a game name, reference screenshots, or a written style description.
---

# Game Entry Icon Generator

Create a consistent, polished PNG icon set for mobile "king-kong area" entries. The workflow must preserve four things at the same time: every icon must share one game style system, each entry label must map to a different instantly understandable visual symbol, the icon set must avoid excessive visual similarity between entries, and the final assets must look like high-quality game UI rather than rough placeholder drawings. Keep the icons simple first: large subject, few parts, low noise, and no tiny decorative clutter. Optimize the design for the real displayed size first: many king-kong entry icons are shown around `65x65`, so the icon must read clearly at `65px`; the larger export size is only the source asset size, not permission to add fine details.

## Core Rules

- Ask the mandatory confirmation gates before generation. Keep the questions compact, but do not skip required game/style/imagery/container confirmation for speed.
- Do not ask about visual fidelity. If unspecified, use `65px简单精致`: clean, premium, low-clutter, large readable subject, broad color/value blocks, restrained material detail, and no micro-detail. Design for a `65x65` on-screen icon first, then export the larger PNG.
- Do not generate a single sample/示意图 by default. Generate the full icon set directly once the game, style, entry imagery, and unified shape are confirmed. Only do a sample if the user explicitly asks for a sample, preview, or one-icon test.
- Generate as a batch grid by default for speed:
  - If there are 2-9 icons, request one image containing the whole set in an equal grid.
  - If there are 10+ icons, split into multiple grid sheets of 6-9 icons each.
  - Use one icon per cell, equal cell size, clean gutters, no embedded labels or captions.
  - Slice the grid locally into individual PNG assets with `scripts/slice_icon_grid.py`.
  - Fall back to one-icon regeneration only for failed or unusable cells.
- Confirm the style source with the user before generation:
  - If the user provides a written style description, use that as the primary style source.
  - If the user provides reference images, extract style from the images.
  - If the user provides only a game name, search the web for current visual references before extracting the style.
  - If the user provides a game name plus a written style description, follow the written style and use the game only as context.
- Game name and entry labels are mandatory. If either is missing, stop and ask for both together. Do not skip this gate.
- Size is optional. If missing, use `160x160 PNG` without asking, but keep the visual complexity optimized for an approximately `65x65` UI display.
- Container shape is optional. If missing, infer from the style; default to `圆形` for broad mobile king-kong areas, or `圆角正方形` for trading/marketplace-heavy entries.
- Keep all icons in the same style, size, perspective, container, lighting, material treatment, and export format.
- Keep the set unified without making icons near-duplicates. Different entries must use clearly different primary silhouettes, object categories, internal compositions, and semantic modifiers. Do not let the set become the same badge/container plus tiny swapped props.
- Use Image 2.0 / the built-in `image_gen` path for final visual generation by default. Do not hand-draw final game icons with scripts unless the user explicitly asks for deterministic vector/code output.
- Use scripts only for post-processing: slicing batch grids, copying outputs into the workspace, resizing/cropping, chroma-key background removal, contact sheets, and small-size QA previews.
- Avoid direct copying of official logos, UI assets, characters, proprietary symbols, or exact game icon compositions. Use the game's visual language, not its owned marks.
- Final assets must be PNG images. If the image tool can produce a larger canvas more reliably, generate at high resolution and export/crop/resize to the confirmed size.
- For transparent PNGs, prefer generating on a flat chroma-key background with Image 2.0, then remove the background locally. Do not silently switch to another model/path for native transparency.

## Delivery Contract

When the icon set is complete, deliver files in a workspace folder, not only in the image tool's temporary output location.

The expected deliverables are:

- Individual PNG files named after the entry labels or safe English slugs.
- A `preview.png` contact sheet showing the final set in order.
- The source grid sheet when it helps review or re-slicing.
- A compact final summary with output folder, icon count, size, style, container shape, and any regenerated cells.

Use a clear output folder name such as `{game-slug}_icons/`, `icons_out/`, or `examples/{game-slug}/` when preparing public examples for a GitHub README.

Do not include generated examples in a public repository if they copy official game logos, exact character faces, cropped screenshots, or proprietary UI compositions. Public examples should demonstrate style adaptation with original symbols.

## UI Fidelity Rules

Read `references/ui-fidelity-rules.md` before creating prompts or generating images.

Hard constraints:

- Treat `65x65` as the primary readability target. Every prompt and QA pass should mentally downscale the icon to `65px`; details that disappear, blur, or merge at that size should be removed.
- Container/frame must not dominate the icon. Target frame thickness: `3%-6%` of icon width; maximum `8%`.
- Primary symbol must occupy `70%-82%` of the usable inner area.
- Use one clear primary symbol per icon.
- Allow at most one small semantic modifier, such as plus, star, tag, check, coin, or arrow.
- Avoid decorative accents by default. If needed, allow only one subtle accent.
- Do not stack crystals, ribbons, glows, textures, arcs, badges, particles, runes, scratches, and secondary props in the same icon.
- Avoid any internal detail that would become smaller than roughly `4px` after resizing to `65x65`.
- Background must support the subject, not compete with it.
- Keep silhouettes readable at `65x65` and acceptable at `48x48`.
- Prefer premium material and lighting over extra elements: broad bevels, controlled highlights, soft inner shadow, clear edge separation, and consistent light direction.
- Complexity ceiling: one container, one primary symbol, one optional modifier, simple background, and at most `2-3` large internal details on the primary symbol. If an element does not improve instant recognition at `65px`, remove it from the prompt.

## Minimal Input Gates

Default to compact confirmation, not a long multi-step discovery flow. The following three gates are mandatory before generation.

### 1. Game And Entry Labels Gate

If the game name or entry labels are missing, ask:

```text
请先给我 1）游戏名称 2）金刚区入口文案列表，例如：购买角色、我的收藏、出售角色、我的出售。
```

Continue only after the user provides both the game name and entry labels.

### 2. Game Style Confirmation Gate

After collecting the game name and any reference material, summarize the intended game style and ask for confirmation before generation. Keep it to one compact question:

```text
我会按这个方向做：{风格摘要}。这个游戏风格确认吗？如果要偏写实/卡通/轻量/更接近截图，请直接说。
```

If the user already explicitly confirmed the style in the same turn, record that as confirmed and continue.

### 3. Entry Imagery And Unified Shape Confirmation Gate

Before generation, propose the icon imagery and unified container shape, then ask for confirmation:

```text
入口图像我先这样映射：购买角色=角色牌/购物标记，我的收藏=星标收藏盒，出售角色=角色牌/上架箭头；统一外形={圆形/圆角正方形/徽章等}。确认吗？需要替换哪个入口图像或统一外形请告诉我。
```

If two entry labels would map to the same symbol or create confusing icons, resolve that in this gate. Continue only after the user confirms or revises the imagery/shape.

### 4. Silent Defaults

When the user does not specify non-gated details, apply these defaults without asking:

- Size: `160x160 PNG`.
- Container: infer from style; fallback `圆形`.
- Visual fidelity: `65px简单精致`.
- Semantic mapping: choose best symbols from `references/icon-semantics-map.md`; ask only for ambiguous collisions.
- Sample: skip; generate the full set directly.

Before generation, state the locked choices in one compact block after the three mandatory gates are satisfied:

```markdown
**生成设置**
- 游戏：
- 风格：
- 尺寸：160x160 PNG
- 外形：
- 精细度：65px简单精致
- 数量：
- 入口图像：
- 输出：批量网格生成后切割为独立 PNG
```

## Workflow

1. Collect or infer source context:
   - Required: game name and entry labels.
   - Optional: reference images, written style, output size, container shape.
2. If the game name or entry labels are missing, run Game And Entry Labels Gate.
3. Build a compact style card internally, then run Game Style Confirmation Gate.
4. Apply silent defaults for missing size and visual fidelity. Infer a unified container shape if missing.
5. Read `references/icon-semantics-map.md` when mapping common marketplace/navigation entry labels.
6. Propose each entry's primary imagery, semantic modifier, and unified container shape, then run Entry Imagery And Unified Shape Confirmation Gate.
7. If the confirmed imagery creates near-duplicate symbols, revise the imagery before generation.
8. Read `references/ui-fidelity-rules.md` and `references/prompt-template.md`.
9. Present one compact generation setting summary.
10. Generate the full set as one or more batch grid images with Image 2.0 and locked style constraints. Generate the full set directly; no sample-first step unless explicitly requested.
11. Slice each grid into individual PNG files with `scripts/slice_icon_grid.py`, then resize, crop, remove chroma key, and create previews as needed.
12. Verify consistency, distinctiveness, and similarity risk. Regenerate only failed cells/icons while preserving locked style constraints.
13. Package the final deliverables according to the Delivery Contract.

## Style Extraction Checklist

Capture only the useful visual language:

- Palette: main color, support color, highlight, shadow.
- Material: metal, leather, stone, glass, plastic, rubber, paper, tactical paint, neon, fabric, enamel.
- Shape language: sharp, rounded, chunky, thin, tactical, cute, gothic, sci-fi, toy-like, premium.
- Line style: thick outline, thin outline, embossed border, flat fill, hand-drawn, stencil, pixel.
- Lighting: soft shadow, inner glow, rim light, high contrast, cel shading, ambient occlusion.
- Texture: use little or none. Avoid scratches, grain, scanlines, stickers, runes, confetti, smoke, dirt, and fabric weave unless the user specifically asks.
- UI fit: readable at `65x65`, simple silhouette, centered subject.

## Distinctiveness Rules

The icon set should feel like one family, but entries must not be overly similar.

- Each entry needs a different primary silhouette and semantic object. Avoid repeating the same role card, crate, shield, badge, coin pile, or panel shape as the main subject across multiple entries.
- Reuse the same container and material system, but vary the inner composition enough that icons are distinguishable at `65x65`.
- Avoid solving differences only with color swaps, tiny corner badges, plus/minus marks, arrows, or small foreground labels.
- For related actions such as buy/sell/transfer/favorite, choose different object categories or compositions: for example role card + purchase tag, display stand + sale arrow, collection case + star, transfer portal + arrow path.
- During prompt writing, explicitly list the distinct subject for every cell and include a negative constraint against near-duplicate silhouettes.
- If two generated icons are visually interchangeable at small size, treat that as a failure and regenerate one of them with a different subject family.

## Consistency QA

After generation, inspect the set:

- Same canvas size and PNG format.
- Same container shape, thin border thickness, perspective, and icon scale.
- Same color family and material treatment.
- Different symbol per entry; no two icons should look interchangeable.
- No excessive similarity across icons: at a glance, each icon must have a clearly different primary silhouette and interior composition.
- Related entries differ by more than tiny badges, arrows, color changes, or small prop swaps.
- Recognizable at `65x65`; acceptable at `48x48`.
- Primary symbol is large and dominant; frame does not overpower the icon.
- Element count is tightly controlled; no cluttered or scattered details.
- No micro-texture, thin line cluster, tiny jewelry/rope/particle detail, or small surface pattern is required for recognition.
- Material has believable polish: bevel, highlight, shadow, and edge separation.
- No official logo, exact character face, copyrighted UI crop, or direct game asset copy.
- Text labels are not embedded inside icons unless the user explicitly requested text-in-icon.

If any check fails, regenerate only the failed grid cell or icon while preserving locked style constraints and increasing subject distinctiveness where needed.

## User-Facing Deliverables

When handing off results to the user, provide:

- The output directory path.
- A preview/contact sheet when available.
- The list of generated PNG files, named by entry label.
- Any icons that were regenerated or still need user review.
- A short note on the locked style, size, container shape, and entry imagery that produced the set.

## References

- Use `references/icon-semantics-map.md` for entry label to symbol mapping.
- Use `references/ui-fidelity-rules.md` for quality, proportion, complexity, and batch-first rules.
- Use `references/prompt-template.md` for prompt structure and locked constraints.
- Use `references/iteration-process.md` for the rationale behind the current refinement loop.
- Use `scripts/slice_icon_grid.py` to slice generated grid sheets into individual PNG files.
