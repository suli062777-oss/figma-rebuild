#!/usr/bin/env python3
"""Create a planning manifest for image-to-Figma reconstruction work."""

from __future__ import annotations

import argparse
from pathlib import Path
from textwrap import dedent


def bullet_list(items: list[str], placeholder: str) -> str:
    values = items or [placeholder]
    return "\n".join(f"- {item}" for item in values)


def build_manifest(args: argparse.Namespace) -> str:
    size = f"{args.width}px"
    if args.height:
        size += f" x {args.height}px"

    return dedent(
        f"""\
        # Image to Figma Rebuild Manifest

        ## Target

        - Title: {args.title}
        - Target Figma page/frame: {args.page}
        - Platform: {args.platform}
        - Target size: {size}
        - Source reference: {args.source}

        ## Source Analysis

        - Overall mood/category:
        - Major layout grid:
        - Primary focal point:
        - Typography hierarchy:
        - Color/effect notes:
        - Long-page y-position notes:

        ## Sections

        {bullet_list(args.section, "section/name - approximate y, height, layout role")}

        ## Raster Assets to Extract

        {bullet_list(args.asset, "asset/name.png - source object, crop, transparent background yes/no, final Figma size")}

        ## Editable Figma Layer Groups

        {bullet_list(args.editable, "group/name - text/buttons/cards/backgrounds/icons/forms to rebuild as editable layers")}

        ## Existing Design System to Reuse

        - Color variables/styles:
        - Text styles:
        - Effect styles:
        - Components/icons:
        - Suggested new styles, if any:

        ## Fidelity Risks

        {bullet_list(args.risk, "risk - uncertain copy, asset extraction, complex effect, missing style, or approximation")}

        ## QA Checklist

        - Reference image is not used as the delivered design.
        - Text is editable unless it belongs inside a real image/screenshot.
        - Buttons, navs, forms, cards, dividers, and backgrounds are editable.
        - Raster assets are single logical objects with semantic names.
        - Existing Figma variables/styles/components are reused where available.
        - Image aspect ratios and focal crops are preserved.
        - No clipped text, overlapping UI, or accidental stretched images.
        - Rebuilt screenshot has been compared against the reference at the same width.
        - Known approximations are listed in the final report.
        """
    )


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Generate a markdown manifest for high-fidelity image-to-Figma reconstruction."
    )
    parser.add_argument("--title", default="Untitled rebuild", help="Human-readable project or page title.")
    parser.add_argument("--page", default="TBD", help="Target Figma page or frame name.")
    parser.add_argument("--platform", default="desktop web", help="Target platform, e.g. desktop web or mobile app.")
    parser.add_argument("--width", default="1440", help="Target frame width in px.")
    parser.add_argument("--height", help="Optional target frame height in px.")
    parser.add_argument("--source", default="attached reference image", help="Source reference image identifier.")
    parser.add_argument("--section", action="append", default=[], help="Add a planned section. Repeatable.")
    parser.add_argument("--asset", action="append", default=[], help="Add a raster asset to extract. Repeatable.")
    parser.add_argument("--editable", action="append", default=[], help="Add an editable layer group. Repeatable.")
    parser.add_argument("--risk", action="append", default=[], help="Add a fidelity or implementation risk. Repeatable.")
    parser.add_argument("--output", help="Optional markdown output path. Prints to stdout when omitted.")
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    manifest = build_manifest(args)
    if args.output:
        output = Path(args.output)
        output.parent.mkdir(parents=True, exist_ok=True)
        output.write_text(manifest, encoding="utf-8")
    else:
        print(manifest, end="")


if __name__ == "__main__":
    main()
