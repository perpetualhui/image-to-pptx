---
name: image-to-pptx
description: Rebuild slide-like images, screenshots, diagrams, scanned slides, PDF pages, or infographic pages into native editable PowerPoint .pptx files. Use when the user wants image-to-PPTX reconstruction with real PowerPoint text boxes, editable shapes/connectors/icons, batch conversion, or wants to avoid SVG-to-shape text conversion problems.
---

# Image To PPTX

Rebuild visual slide sources as native editable PowerPoint `.pptx` files.

Do not deliver SVG. Do not rely on PowerPoint to convert SVG text into editable text boxes. Build the slide directly with native PowerPoint objects.

This is the only Codex skill entrypoint for the workflow. Use `$image-to-pptx` for local, desktop, CLI, and web-adjacent work. `image-to-ppt-for-web.md` is a ChatGPT web upload prompt, not a second skill.

## Default Contract

- Output one `.pptx` file in `pptx_native/`.
- Single-page input becomes one-slide PPTX.
- Multi-page input becomes one deck in source order.
- Do not output ZIP unless the user explicitly asks.
- For multi-page jobs, ask before creating a validation or delivery report.
- Do not use a full-slide screenshot background unless the user approves that compromise.

## Ask Before Building

Ask these before final reconstruction unless the user already answered:

1. Icon retention: `preserve_all`, `balanced`, or `minimal`.
2. Multi-page report: ask only when the source has multiple pages.

Ask about brand fonts, templates, or client style only when the user mentions them or the source clearly needs a reflow decision.

## Reconstruction Rules

- Use native PowerPoint text boxes for all text.
- Map one semantic paragraph to one editable text box.
- Keep visual line wraps inside that paragraph text box with real PowerPoint line breaks or paragraphs.
- Do not split one paragraph into one text box per visual line.
- Keep titles, labels, KPI numbers, badges, and short process labels as separate text boxes.
- Rebuild layout with native shapes, freeforms, lines, connectors, tables/grids, and charts when practical.
- Use raster only for photos, brand-accurate logos, maps, product UI screenshots, or objects too detailed to rebuild honestly.

## Typography

Default font: `Microsoft YaHei`.

Use this PowerPoint point scale unless the user specifies otherwise:

```text
18 / 13.5 / 12 / 10.5 / 9 / 7.5 / 6 pt
```

Default mapping:

- Page title: `18 pt`, bold.
- Subtitle, section title, card title: `13.5 pt`.
- Main body: `12 pt`.
- Dense body: `10.5 pt`.
- Captions, legends, notes: `9 pt`.
- Fine print: `7.5 pt` or `6 pt`.

Lock the typography scale across a batch. Adjust spacing and line breaks before inventing new sizes.

## Icons

Use the shared native icon assets when they help:

```text
assets/icons/native_icon_library.json
assets/icons/semantic_icon_map.json
tools/match_native_icon.py
```

Default behavior:

- `preserve_all`: rebuild every visible icon that can reasonably become native PowerPoint shapes.
- `balanced`: preserve meaningful icons and simplify decorative or repeated icons.
- `minimal`: remove most decorative icons and use simple markers, typography, and spacing.

If a match is weak, use a simpler native marker or ask. Do not insert SVG icons and depend on PowerPoint conversion.

## Core Workflow

1. Inspect source page count, aspect ratio, density, text blocks, icons, and raster exceptions.
2. Ask the required preflight questions.
3. Generate the PPTX with native objects.
4. Run the hard checks before delivery.

## Optional Add-Ons

Use these only when the job needs them:

- Complex or multi-page deck: write a compact `pptx_spec_lock.md` with slide size, palette, typography scale, icon choice, and raster exceptions.
- Icon-heavy source: use `tools/match_native_icon.py` and `docs/icon-policy.md`.
- Dense or multilingual text: read `docs/native-text-policy.md`.
- Formal handoff: ask first, then create a validation or delivery report.
- High-stakes reconstruction: read `docs/quality-check.md`.

## Validation

Validate when possible:

```bash
python tools/validate_native_pptx.py path/to/deck.pptx
```

Hard checks before delivery:

- Valid `.pptx`.
- Slide count matches source page count.
- Embedded SVG assets: `0`.
- Native text boxes exist.
- Font sizes stay on the fixed scale where explicitly set.

## References

- Dense or multilingual text: read `docs/native-text-policy.md`.
- Icon matching decisions: read `docs/icon-policy.md`.
- Complex or multi-page acceptance check: read `docs/quality-check.md`.
- Advanced reconstruction order: read `references/native-pptx-workflow.md`.
