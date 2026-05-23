# Figma Rebuild Rules

Use this before writing into Figma and again during cleanup.

## File Inspection

Before creating layers, inspect the target file for:

- Existing pages, frames, variables, color styles, text styles, effect styles, grids, and components.
- Existing brand colors, typography, icon sets, radii, spacing, and shadows.
- Any target page naming convention or component naming convention.

Reuse existing primitives first. Do not silently create a new brand system.

## Page and Reference Setup

- Create or update the requested page/frame.
- If placing the reference image, put it on a locked `reference/source-image` layer or separate reference page.
- Keep the rebuilt frame separate and clearly named.
- Match target width to the request or inferred screenshot width. Keep long screenshot height proportional unless a standard viewport is requested.

## Layer Structure

Use role-based names:

- `section/hero`
- `nav/logo`
- `hero/h1`
- `cta/primary-button`
- `asset/hero-product`
- `card/feature-01`
- `form/upload-dropzone`
- `decor/light-streak-01`

Group by section. Avoid generic names such as `Rectangle 42`, `Group 18`, or `Image 3` in final layers.

## Styles and Variables

- Use existing color variables/styles for fills, text, borders, and semantic states when close enough.
- Use existing text styles for type hierarchy when close enough.
- Use existing effect styles for common elevation and blur when close enough.
- If no close style exists, apply local values and list them as suggested styles in the final report.
- Do not create new variables/styles unless the user explicitly asked for design system expansion.

## Auto Layout and Components

Use Auto Layout for:

- Buttons, nav groups, form controls, tab/chip rows, repeated cards, stacked content blocks.
- Any group where text edits should not break spacing.

Use manual positioning for:

- Precise hero compositions, image overlaps, editorial layouts, decorative layers, and unusual reference-specific placement.

Create components only for repeated elements or expected reuse. Do not componentize every one-off layer.

## Text Reconstruction

- Recreate all visible UI text as Figma text layers unless text belongs inside a photo or screenshot.
- Preserve line breaks, alignment, case, and approximate text box width.
- If OCR is uncertain, use the closest visible text and mark it as uncertain.
- Use actual content from the reference. Do not invent marketing copy to fill gaps.

## Image Placement

- Place raster assets in frames with clipping/masks that match the reference.
- Preserve aspect ratio; never stretch photos or product renders.
- Match crop focal point, scale, rotation, and corner radius.
- Keep image assets below editable overlays when the source shows text or controls above an image.

## Effects

- Apply shadows and blur after layout is stable.
- Keep one elevation logic within the same page: cards, floating CTAs, and modals should not each have unrelated shadow styles.
- Recreate subtle borders and dividers; they often define polish in pale UI.
- Avoid over-darkening shadows to compensate for weak layout.

## Final Hygiene

Before delivery:

- Remove or hide temporary construction layers.
- Keep the source reference locked and clearly separate if it remains.
- Check no full-page screenshot is used as the actual design.
- Check all major editable regions are selectable and named.
- Check images are not distorted.
- Check text is not clipped or hidden.
