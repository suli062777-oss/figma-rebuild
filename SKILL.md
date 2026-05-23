---
name: figma-rebuild
description: Rebuild reference images, image2/generated visuals, webpage long screenshots, app screenshots, landing mockups, or UI comps into editable high-fidelity Figma designs. Use when the user asks for image-to-Figma reconstruction, high-fidelity recreation, editable Figma design, visual deconstruction, asset extraction, or reconstructing a flat image into a usable editable Figma file.
---

# Figma Rebuild

Reconstruct a flat reference image as a faithful, editable, design-system-friendly Figma design. The output must be a rebuilt design, not a pasted screenshot.

## Core Principle

Honor the reference first. Improve polish only to clarify the source design's intent: fix fuzziness, inconsistent spacing, unstable asset cuts, weak hierarchy, or obvious image-generation artifacts. Do not redesign the page, add new sections, invent copy, or convert a distinctive composition into a generic template.

## Tool Rules

- Use Figma tools for Figma write work. Load `figma:figma-use` before `use_figma`; load `figma:figma-create-new-file` before creating a new Figma file.
- Use image generation/editing only for raster asset extraction or repair: photos, product renders, people, rich illustrations, complex lighting, transparent cutouts, and organic decorations.
- Keep ordinary UI editable: text, buttons, navs, forms, cards, dividers, backgrounds, simple icons, simple shapes, and layout containers.
- Keep the full reference image only as a locked temporary reference layer/page, never as the delivered design.

## Resource Map

Read only what the task needs:

- `references/visual-quality-rubric.md`: fidelity scoring, cheap-looking anti-patterns, and final QA.
- `references/asset-extraction-rules.md`: image2/bitmap asset decisions, naming, extraction prompts, and asset quality gates.
- `references/figma-rebuild-rules.md`: Figma layer structure, style reuse, Auto Layout, components, and file hygiene.
- `references/ui-polish-rules.md`: high-taste UI rules adapted from UI/UX guidance, constrained to reconstruction work.
- `scripts/create-rebuild-manifest.py`: generate a manifest template before complex long-page or multi-asset rebuilds.

For simple screenshots, the main workflow is enough. For long screenshots, dense pages, or image-heavy compositions, create a manifest before rebuilding.

## Workflow

### 1. Intake

Collect or infer:

- Reference image(s), ideally highest resolution.
- Target Figma file or whether to create a new file.
- Target page/frame name.
- Platform and frame width. If absent, infer from the image: desktop web often uses 1440px or the screenshot width; mobile uses the screenshot width; long screenshots preserve proportional height.
- Required design-system constraints, exact copy constraints, and whether approximations are acceptable.

Proceed with conservative assumptions when the reference is sufficient, and report those assumptions at the end.

### 2. Analyze

Map the reference before building:

- Canvas/frame size, major sections, column logic, gutters, section boundaries, and z-order.
- Text hierarchy, exact visible copy, alignment, size relationships, line lengths, and likely font weights.
- Color, gradients, shadows, borders, transparency, blur, masks, and image crops.
- Repeated components, controls, interaction affordances, and decorative motifs.
- What must be editable, what must be an asset, and what can be approximated.

For long screenshots, analyze from top to bottom and keep section y-positions so vertical rhythm survives.

### 3. Plan

For complex work, run the manifest helper and fill it before touching Figma:

```bash
python scripts/create-rebuild-manifest.py --title "Page name" --platform "desktop web" --width 1440
```

Use the manifest to list sections, raster assets, editable layer groups, style dependencies, uncertain text, and risks.

### 4. Extract Assets

Read `references/asset-extraction-rules.md` when there are photos, generated imagery, product renders, organic decorations, or complex effects.

Extract single logical objects, not entire sections. Do not bake editable UI into images. Name assets semantically, preserve aspect ratio, and prefer transparent PNG for cutouts.

### 5. Prepare Figma

Read `references/figma-rebuild-rules.md` before writing into Figma.

Inspect existing variables, color styles, text styles, effect styles, components, icons, and grids. Reuse existing primitives first. If a needed style is absent, use local styling and mark it as a suggested style in the final report instead of silently creating a new system.

### 6. Rebuild

Build from large structure to detail:

1. Frame, background, grid, and section frames.
2. Major bands, masks, image containers, and raster assets.
3. Editable text, buttons, navs, forms, cards, dividers, simple icons, and decorations.
4. Effects, shadows, borders, clipping, and final spacing refinements.
5. Clean layer names and grouping.

Use components only for repeated or reusable elements. Prioritize visual match, editability, and clean handoff over unnecessary abstraction.

### 7. Polish and Verify

Read `references/ui-polish-rules.md` before aesthetic refinement, then `references/visual-quality-rubric.md` for final scoring.

Compare a screenshot of the rebuilt Figma frame against the reference at the same width. Iterate in this order: layout proportions, typography, image placement, color/effects, then minor decoration.

## Final Report

Report:

- Target Figma page/frame created or updated.
- Raster assets extracted and used.
- Parts rebuilt as editable Figma layers.
- Existing styles/variables/components reused, plus suggested new styles if any.
- Known approximations, uncertain text/assets, and fidelity risks.
- Verification performed and rough quality score if a rubric pass was done.
