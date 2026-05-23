# Visual Quality Rubric

Use this after the first rebuild pass and again before delivery. Score against the original reference, not against a generic idea of good UI.

## 100-Point Fidelity Score

### 1. Layout and Composition - 25

- Section order, section height, and y-positions match the reference.
- Main alignment columns, gutters, and frame edges are consistent.
- Visual center of gravity matches: hero balance, overlap, asymmetry, dense vs airy regions.
- Repeated items keep the same rhythm without becoming a uniform template.
- Long screenshots preserve vertical pacing, not just individual blocks.

### 2. Typography - 20

- All visible text is editable and uses the closest existing text style when available.
- Heading scale, body scale, weight, line height, casing, and alignment match the source.
- Important line breaks and text block widths are preserved.
- Text hierarchy is clear without inventing extra copy.
- No text clipping, accidental truncation, or low-contrast gray-on-gray text.

### 3. Color, Effects, and Surface Quality - 15

- Backgrounds, surface colors, borders, dividers, and overlays visually match.
- Shadows and elevation look intentional and consistent.
- Gradients, opacity, blur, and glow are recreated only where they matter.
- Contrast remains readable even if the source image was fuzzy.
- Local styles are marked as suggested styles when they do not exist in the file.

### 4. Asset Quality - 15

- Raster assets are single logical objects, not baked full sections.
- Images are sharp enough at final size and keep original aspect ratio.
- Cutouts have clean edges and no halos unless the reference has them.
- Image crops preserve the subject's focal point.
- Asset names are semantic and easy to reuse.

### 5. Editability and Figma Usability - 15

- Buttons, cards, forms, navs, dividers, backgrounds, and simple icons are editable layers.
- Repeated patterns use components or consistent grouped frames where helpful.
- Layers are named by role and grouped by section.
- Auto Layout is used for controls and repeated groups when it improves editability.
- The reference screenshot is not part of the delivered design surface.

### 6. Tasteful Reconstruction - 10

- The result keeps the source category and mood: beauty, fintech, editorial, dashboard, luxury, playful, etc.
- Polish fixes clarify the intended design without drifting into a redesign.
- Whitespace, hierarchy, and image emphasis feel deliberate.
- No generic filler, extra cards, explanatory text, or unrelated decoration.

## Cheap-Looking Anti-Patterns

Fix these before delivery:

- Random border radii across similar elements.
- Weak text hierarchy: everything similar size or weight.
- Body text too light to read, especially gray text on pale backgrounds.
- Button labels misaligned, button padding too tight, or CTA hierarchy unclear.
- Image crop misses the subject or cuts through key details.
- Card inside card inside card without a functional reason.
- Every section uses the same centered-card layout.
- Decoration floats without alignment to any grid, image, or section rhythm.
- Mixed icon styles: stroke widths, filled vs outline, corner style, or optical size conflict.
- Shadows are too dark, too blurry, or inconsistent between similar surfaces.
- Long page feels stitched together: abrupt spacing jumps between sections.

## Iteration Order

When the match feels wrong, fix in this order:

1. Frame size, section heights, and major x/y alignment.
2. Typography scale, text block width, and line breaks.
3. Image crop, size, and focal point.
4. Surface colors, borders, shadows, and opacity.
5. Icons, small decorations, and naming polish.

Do not spend time perfecting small ornaments while layout or type is still off.

## Delivery Threshold

- 90-100: high-fidelity and production-handoff ready.
- 80-89: usable, with minor visual drift or a few approximations.
- 70-79: structurally useful but needs a second refinement pass.
- Below 70: rebuild layout and typography before reporting completion.
