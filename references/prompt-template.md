# Prompt Template

Use this structure for grid-first batch generation. Keep shared constraints identical across the full set. Final visual generation should use Image 2.0 / the built-in `image_gen` path by default; scripts are for post-processing only.

## Shared Set Brief

```text
Create a cohesive set of mobile king-kong area game UI icons.
Output format: PNG.
Canvas size: {confirmed_size}.
Unified container: {confirmed_container_shape}.
Game visual style: {confirmed_style_card_summary}.
Visual fidelity mode: {confirmed_fidelity_mode}.
Shared treatment: same perspective, same thin border thickness, same lighting direction, same icon scale, same material rendering, same background treatment.
Quality target: premium polished mobile game UI icon optimized for real marketplace display around 65x65, simple silhouette, restrained material fidelity, broad bevels, crisp edge separation, soft inner shadows, readable at 65x65 and acceptable at 48x48.
Composition constraints: thin container frame, frame thickness 3%-6% of icon width and never above 8%; primary symbol occupies 70%-82% of the inner usable area; quiet background; compact padding; subject reads clearly after downscaling to 65x65.
Complexity budget: one primary symbol, at most one small semantic modifier, no decorative accent unless it is necessary. Use at most 2-3 large internal details on the primary symbol. Do not add extra crystals, arcs, particles, ribbons, badges, runes, scratches, texture layers, jewelry, hairline cords, or secondary props.
Distinctiveness constraint: the icons must belong to one visual family but must not look like near-duplicates. Each entry needs a clearly different primary silhouette, object category, and internal composition. Do not rely only on color swaps, tiny badges, small arrows, plus/minus marks, or minor prop changes to distinguish entries.
No embedded text. No official logos. No copied game characters. No exact existing UI assets.
Readable at 65px mobile navigation size. Ignore decorative details that would disappear or blur at 65x65.
```

## Batch Grid Prompt

Use this by default when there are 2 or more icons.

```text
{shared_set_brief}

Create one batch grid image containing {icon_count} separate icons.
Grid layout: {cols} columns x {rows} rows, equal square cells, clean gutters, no captions, no text, no numbers.
Icon order: left to right, top to bottom, exactly matching this list:
1. "{entry_label_1}" - primary symbol: {recommended_symbol_1}; meaning: {semantic_reason_1}
2. "{entry_label_2}" - primary symbol: {recommended_symbol_2}; meaning: {semantic_reason_2}
...

Every cell must contain exactly one finished icon centered in its own square cell. Keep the same container shape, scale, lighting, palette, and material treatment across all cells. Make each symbol distinct but equally simple. Avoid repeated inner silhouettes across cells; the set should not look like the same icon with tiny swapped accessories. The output should be easy to slice into individual PNG icons and still look clear when each cell is viewed at 65x65.
```

## Single Icon Prompt

Use this only for explicit one-icon requests, sample requests, or regenerating failed cells.

```text
{shared_set_brief}

Icon for entry label: "{entry_label}".
Primary symbol: {recommended_symbol}.
Symbol meaning: {semantic_reason}.
Style adaptation: render the symbol as if it belongs to the confirmed game world, using the same palette, material system, line style, lighting, and restrained decorative language.
Composition: centered large subject, clear silhouette, minimal clutter, consistent padding, thin premium frame, simple style-matched background inside the unified container.
Export as a clean PNG asset.
```

## Sample Icon Prompt Addendum

Only use this addendum if the user explicitly requests a sample, preview, or one-icon test. Do not generate a sample by default.

```text
This is the visual quality sample for the entire icon set. Prioritize 65x65 readability, correct proportion, clear subject recognition, thin frame, polished material, and restrained detail. Do not over-decorate. The approved sample will define the style for all later icons.
```

## Negative Prompt

```text
Do not include readable text, captions, numbers, watermarks, official game logos, exact characters, cropped screenshots, photoreal humans, inconsistent border shapes, mismatched colors, different lighting, oversized frames, tiny central symbols, near-duplicate silhouettes between icons, same subject repeated with only small badges/arrows/color changes, cluttered details, scattered decorative pieces, too many lines, noisy textures, tiny surface patterns, hairline strokes, extra crystals, runes, particles, smoke, ribbons, badges, flat placeholder shapes, rough vector doodles, or different art styles between icons.
```

## Batch Consistency Instruction

When generating more than one icon, prefer one batch grid prompt. Keep the shared set brief verbatim and change only the per-cell fields:

- entry label
- primary symbol
- symbol meaning

If one icon fails consistency QA, regenerate only that icon or a small replacement grid with the same shared set brief.

Default fidelity mode:

```text
65px简单精致: premium but restrained mobile game UI icon style optimized for 65x65 display, simple silhouette, large central subject, broad readable shapes, low visual noise, controlled bevels and highlights, no crowded decoration, no tiny surface details.
```

## Image 2.0 Generation Notes

- Use one generation call per grid sheet by default.
- For 2-9 icons, generate one grid sheet. For 10+ icons, generate multiple grid sheets of 6-9 icons to protect per-cell quality.
- After generation, slice the grid with `scripts/slice_icon_grid.py`.
- For transparent PNG needs, generate on a perfectly flat chroma-key background and remove the background locally after selection.
- Generate larger than final size only for cleaner edges and anti-aliasing, not for adding extra detail; then crop/resize to the confirmed size and verify a `65x65` preview.
- Save final project-bound PNGs in the workspace, not only under the tool's default generated image location.
