# Asset Extraction Rules

Use this whenever the reference contains photos, image2/generated imagery, product renders, people, organic decoration, or complex lighting.

## Decision Table

### Keep Editable in Figma

- Text, logos made of readable text, headings, labels, links, captions.
- Buttons, navs, forms, upload zones, tabs, chips, cards, dividers.
- Ordinary backgrounds, solid fills, simple gradients, simple masks, simple shadows.
- Simple icons, arrows, sparkles, lines, geometric decorations, charts, UI glyphs.

### Extract as Raster Asset

- Real or generated photos, people, hands, apparel, food, cosmetics, products, interiors.
- Detailed illustrations, 3D renders, screenshots inside a device, complex texture.
- Organic lighting, glass, fabric, smoke, liquid, skin, hair, metallic reflections.
- Decorations that would be fragile or inefficient to recreate as vectors.

### Approximate as Editable First

- Blobs, soft glows, arcs, simple starbursts, simple gradients, and shadows.
- Rasterize only if editable approximation visibly hurts fidelity.

## Asset Granularity

Extract one logical object per asset:

- Good: `asset/hero-product.png`, `asset/gallery-look-01.png`, `asset/decor-sparkle-01.png`.
- Bad: `asset/full-hero-section.png`, `asset/card-with-text.png`, `asset/page-top-half.png`.

Do not include text, buttons, card chrome, layout spacing, or normal backgrounds in raster assets unless they are part of an actual photo/screenshot.

## Naming

Use semantic lowercase names with hyphens:

- `asset/hero-product.png`
- `asset/hero-person-cutout.png`
- `asset/gallery-image-01.jpg`
- `asset/decor-light-streak-01.png`
- `asset/mockup-screen-dashboard.png`

Use numbered suffixes for repeated assets. Keep Figma layer names aligned with filenames.

## Image2 or Image Editing Prompt Rules

When isolating an asset, ask for:

- Faithful extraction from the reference.
- Transparent background for cutouts and decorations.
- No added objects, no restyling, no new text, no logo hallucination.
- Preserve visible crop and subject proportions.
- Clean edges without halos unless the source has a glow.
- High resolution suitable for the final displayed size.

Avoid prompts that ask for a "better version" unless the user explicitly wants redesign. The default is faithful extraction and cleanup.

## Asset Quality Gate

Before placing assets:

- Check the asset has enough resolution for its Figma size.
- Check transparent edges at 100% and 200% zoom if possible.
- Check no text or UI chrome was baked into the asset by accident.
- Check crop, rotation, and perspective match the reference.
- Check the asset does not hide editable elements that should sit above it.

## Handling Imperfect References

- If text is embedded in a screenshot or product photo, keep it inside the image only when it is part of that photo/mockup. Recreate UI text as editable text.
- If the image is blurry but the object is recognizable, clean the asset while preserving composition and identity.
- If a generated image contains malformed details, repair only visible errors that harm the reference's intended design.
- If exact extraction is impossible, create a close asset and report it as an approximation.
