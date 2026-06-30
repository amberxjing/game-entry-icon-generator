# UI Fidelity Rules

Use these rules before prompt writing, grid batch generation, optional sample generation, and QA.

## Common Failure From V1

The first practical test produced icons that were consistent but visually weak:

- Frame was too large, leaving the symbol too small.
- Too many decorative elements competed for attention.
- Lines and accents felt scattered rather than designed.
- Material looked like flat gradients, not premium game UI.
- Earlier versions used a sample-first approval loop, but that added fragile multi-turn interruptions.
- Later usage showed another failure: icons became over-detailed because the prompt rewarded polish by adding many tiny materials, particles, and secondary props.
- Real marketplace king-kong icons are often displayed around `65x65`; details that look good in a large generated image blur together after downscaling.

## 65px Display Target

Design for the displayed icon size first. The usual `160x160 PNG` export is a source asset size, not the visual target.

- Primary QA size: `65x65`.
- Secondary stress-test size: `48x48`.
- Every icon should still communicate its entry meaning at `65x65` without relying on texture, hairline strokes, tiny labels, particles, or small corner props.
- The silhouette should be identifiable when squinting at the `65x65` preview.
- Use broad shape language, clear value contrast, and large color regions. Do not use fine material texture as the main quality signal.
- If an internal detail becomes smaller than roughly `4px` at `65x65`, remove it unless it is essential to recognition.

## Proportion Rules

- Frame thickness target: `3%-6%` of icon width.
- Frame thickness maximum: `8%` of icon width.
- Primary symbol size: `70%-82%` of inner usable area.
- Icon subject should remain legible when previewed at `65x65`; it may lose fine texture at `48x48`, but the symbol must still read.
- Keep the subject centered and visually dominant.

## Complexity Budget

Each icon may include:

- 1 unified container shape.
- 1 primary symbol.
- 0-1 semantic modifier, such as plus, star, tag, check, coin, or arrow.
- 0 decorative accents by default; 1 subtle decorative accent only when it materially improves meaning or style fit.

Avoid:

- Multiple symbols with equal visual weight.
- Heavy frame plus heavy background plus heavy subject.
- Extra crystals, arcs, ribbons, glow rings, particles, textures, and badges in the same icon.
- Fine line clusters that disappear at small sizes.
- Small gems, scratches, runes, smoke, fabric grain, confetti, and micro-patterns unless explicitly requested.
- More than 3 meaningful visual parts inside one icon.
- Small corner badges or modifiers that are the only difference between otherwise identical icons.
- Surface details that look crisp only above `100px`.

## Material Quality Rules

Prefer material polish over more elements:

- Use clear, broad bevels and edge highlights.
- Use one consistent light direction.
- Use soft inner shadows for depth.
- Use subtle ambient occlusion where objects overlap.
- Separate foreground from background with contrast, rim light, or value difference.
- Keep background texture low contrast.
- Use large readable surfaces instead of detailed surface textures.
- Use simplified material cues: one highlight band, one shadow area, and one edge separation cue are usually enough.

## Grid Batch Rule

Generate one image sheet for the icon set by default, then slice it locally.

- For 2-9 icons, use one grid sheet.
- For 10+ icons, split into multiple grid sheets of 6-9 icons.
- Use equal cells, same icon scale, same container size, same background, and clean gutters.
- Put icons in the same order as the entry label list, left to right and top to bottom.
- Do not include text labels, captions, numbers, or watermarks in the grid.
- If one grid cell is malformed, regenerate that one icon or a small replacement grid rather than regenerating everything.

## Batch-First Rule

Generate the full icon set directly by default, preferably as a batch grid. Do not stop after one sample/示意图 unless the user explicitly asks for a sample, preview, or one-icon test.

If the user explicitly asks for a sample:

- Use the first entry label by default.
- If another entry is more visually demanding, use that one.

The optional sample should prove:

- Frame is thin enough.
- Main symbol is large enough.
- Style has enough quality and material depth.
- Detail level stays readable at `65x65`.

After an optional sample, continue to the full set as soon as the user approves or clearly asks to proceed.

## QA Preview

After generation, create or inspect:

- Original PNGs at confirmed size.
- A contact sheet.
- A required small-size preview at `65x65`, and optionally `48x48`.

Regenerate icons that fail symbol recognition, frame proportion, material consistency, or clutter checks at `65x65`.
