# UI Polish Rules for Reconstruction

Use these rules only after basic fidelity is established. They are adapted for reference-image reconstruction, so they must not override the source design's identity.

## Reconstruction Taste Boundary

Allowed:

- Correct inconsistent spacing that likely came from image generation artifacts.
- Align text, buttons, and image edges to the reference's implied grid.
- Normalize similar radii, shadows, icon strokes, and button padding.
- Improve readability while preserving the original color mood.
- Repair malformed generated details that distract from the intended design.

Not allowed by default:

- Add sections, cards, badges, testimonials, or extra copy.
- Change the product category or brand mood.
- Replace the layout with a standard SaaS pattern.
- Swap imagery for unrelated stock-like assets.
- Create a new color or type system when the Figma file already has one.

## Product and Mood Fit

Infer the reference category and keep its taste:

- Beauty, wellness, lifestyle: generous whitespace, tactile imagery, soft but readable surfaces, editorial image crops.
- Luxury: restrained palette, precise typography, fewer effects, strong whitespace discipline.
- SaaS or productivity: dense but organized information, clear navigation, quiet surfaces, predictable controls.
- AI or creative tools: expressive focal visual, clear primary action, polished empty states or input surfaces.
- E-commerce: product clarity, scannable hierarchy, credible CTA, clean pricing and variant controls.
- Dashboard: information density, alignment, table/chart readability, restrained decoration.

## Typography

- Establish hierarchy with size, weight, line height, and spacing before color.
- Preserve distinctive display type scale when it defines the reference.
- Keep body text readable; avoid pale gray text that fails against the surface.
- Preserve intentional line breaks in hero copy and editorial layouts.
- Avoid tight letter spacing on body text. Use default tracking unless the source clearly uses a display treatment.

## Spacing and Rhythm

- Use 4/8pt spacing rhythm as the default, with optical adjustments for fidelity.
- Match section spacing and gutters before tuning individual cards.
- Keep related items closer than unrelated sections.
- Avoid equalizing all gaps if the reference uses deliberate asymmetry.
- On long pages, make section transitions feel continuous rather than stitched.

## Color and Surfaces

- Use semantic or existing Figma colors first.
- Preserve the reference mood: warm, clinical, playful, editorial, premium, stark, or soft.
- Keep contrast readable; improve only enough to make the intended design usable.
- Use borders/dividers subtly when they are visible in the reference.
- Avoid one-note palettes where every surface is a tint of one hue unless the source truly does that.

## Icons and Decorations

- Use one icon style family within a hierarchy: stroke width, corner radius, filled vs outline.
- Recreate simple icons as editable vectors when feasible.
- Align decorative elements to a section, focal image, or text block. Decoration should not look randomly scattered.
- Do not use emoji as structural icons.

## Images

- Preserve focal point and editorial crop.
- Keep product, person, and object scale consistent with the reference.
- Avoid dark, blurry, or overly cropped assets when the reference requires inspection.
- If an image is decorative, ensure it supports the composition rather than competing with primary text.

## CTAs and Controls

- Each section should have a clear primary action if the reference has one.
- Primary and secondary buttons should differ by fill, border, weight, or contrast.
- Button labels should be optically centered with consistent padding.
- Forms and upload controls should look usable, not like flat placeholder boxes.

## Final Polish Pass

Ask these before delivery:

- Does the rebuilt frame still feel like the source, not a redesign?
- Does hierarchy guide the eye in the same order as the reference?
- Are image crops and text blocks the emotional focal points they were in the source?
- Are similar elements consistent without erasing intentional asymmetry?
- Would a designer be comfortable editing this file tomorrow?
