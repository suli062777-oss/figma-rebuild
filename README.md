# Figma Rebuild

Rebuild reference images into editable, high-fidelity Figma files.

Figma Rebuild is a Codex skill for turning flat UI references, generated mockups, long webpage screenshots, and app screens into clean Figma designs. It focuses on faithful reconstruction: editable text, reusable layout layers, design-system-aware styling, and clean raster assets where images actually belong.

## Why This Exists

Most image-to-design workflows fail in one of two ways:

- They paste a screenshot into Figma and call it done.
- They redesign the reference into a generic template and lose the original direction.

Figma Rebuild takes the middle path: preserve the reference, split it into the right pieces, and rebuild it as a file a designer can actually edit.

## What It Does

- Analyzes the source image by layout, typography, imagery, effects, and visual rhythm.
- Separates editable UI from raster assets.
- Keeps text, buttons, cards, navs, forms, dividers, backgrounds, and simple icons editable.
- Extracts photos, product renders, organic illustration, complex lighting, and cutouts as named assets.
- Reuses existing Figma variables, color styles, text styles, effect styles, components, and icons when available.
- Applies a visual quality rubric to catch weak hierarchy, cheap-looking spacing, bad image crops, and low-fidelity reconstruction.
- Produces a short final report of assets used, editable layers, reused styles, approximations, and verification.

## When To Use It

Use this skill when the request sounds like:

- "Rebuild this screenshot in Figma."
- "Turn this image into an editable Figma design."
- "Recreate this landing page from the long screenshot."
- "Do not paste the image; split it into assets and rebuild the UI."
- "Make this generated mockup usable as a design file."

## How It Works

```mermaid
flowchart LR
  A["Reference image"] --> B["Analyze structure"]
  B --> C["Classify layers"]
  C --> D["Extract raster assets"]
  C --> E["Plan editable layers"]
  D --> F["Rebuild in Figma"]
  E --> F
  F --> G["Polish against rubric"]
  G --> H["Editable Figma handoff"]
```

## Skill Structure

```text
figma-rebuild/
  SKILL.md
  agents/openai.yaml
  references/
    asset-extraction-rules.md
    figma-rebuild-rules.md
    ui-polish-rules.md
    visual-quality-rubric.md
  scripts/
    create-rebuild-manifest.py
    validate-skill.py
```

## Quick Start

Clone or copy this folder into your Codex skills directory:

```bash
~/.codex/skills/figma-rebuild
```

On Windows:

```powershell
$HOME\.codex\skills\figma-rebuild
```

Invoke it with:

```text
Use $figma-rebuild to turn this reference image into an editable high-fidelity Figma design.
```

For complex long screenshots or image-heavy pages, generate a planning manifest first:

```bash
python scripts/create-rebuild-manifest.py \
  --title "Landing page rebuild" \
  --platform "desktop web" \
  --width 1440 \
  --section "section/hero - first viewport" \
  --asset "asset/hero-product.png - transparent product cutout" \
  --editable "nav/header - logo, links, CTA"
```

## Reconstruction Standard

The skill optimizes for three outcomes:

- Fidelity: the rebuilt frame should match the reference's layout, mood, type scale, visual rhythm, and image emphasis.
- Editability: real UI should be selectable Figma layers, not baked into screenshots.
- Handoff quality: layer names, assets, styles, and approximations should be clear enough for a designer to continue from.

It does not encourage free redesign. Polish is allowed only when it clarifies the reference's intent or fixes obvious generated-image defects.

## Quality Rubric

The included rubric scores reconstruction quality across:

- Layout and composition
- Typography
- Color, effects, and surfaces
- Asset quality
- Figma editability
- Tasteful reconstruction

The target is 90+ for a polished handoff, 80+ for a usable first pass, and below 70 means layout and typography should be rebuilt before delivery.

## Repository Description

Suggested GitHub description:

```text
Rebuild reference images into editable, high-fidelity Figma files.
```

Suggested topics:

```text
figma, codex-skill, design-systems, ui-design, image-to-figma, design-reconstruction
```

## Validation

Run the local validator:

```bash
python scripts/validate-skill.py
```

It checks the required skill files, frontmatter, reference files, and manifest helper.

## License

MIT
