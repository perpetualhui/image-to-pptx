---
name: image-to-ppt-for-web
description: Rebuild uploaded slide-like images, screenshots, diagrams, scanned slides, or infographic pages into native editable PowerPoint .pptx for web workflows. Use when the user uploads files in a web UI and wants one PPTX output with real PowerPoint text boxes, editable shapes, preserved icon intent, and no SVG-to-shape text recovery.
metadata:
  short-description: Web image to native editable PPTX
---

# Image To PPT For Web

Use this single-file skill for web workflows that accept uploaded images or PDFs and return a native editable PowerPoint `.pptx`.

This skill does not use SVG as the final or intermediate text reconstruction format. Do not let PowerPoint guess text boxes from SVG `<text>` or `<tspan>`. Rebuild directly as native PowerPoint objects.

## Core Goal

Convert uploaded visual slides into a `.pptx` that:

- Looks close to the source image.
- Keeps explanatory text as whole semantic paragraphs in real PowerPoint text boxes.
- Remains easy for humans to edit in Microsoft PowerPoint 365.

## Required Output

Default delivery:

- One `.pptx` file.
- Single-page input becomes one-slide PPTX.
- Multi-page input becomes one PPTX deck with slides in source order.
- No SVG output.
- No ZIP unless the user explicitly requests compressed packaging.
- For multi-page jobs, ask before generating a validation/delivery report.

Suggested output folder:

```text
pptx_native/
`-- reconstructed_deck.pptx
```

## Mandatory Questions Before Final Reconstruction

Ask these before generating the final PPTX unless the user already answered them:

1. Icon retention:
   - `preserve_all`
   - `balanced`
   - `minimal`
2. Multi-page report:
   - Ask whether to include `image_to_pptx_delivery_report.json`
3. Client style constraints:
   - Ask only when the source is dense, inconsistent, or likely to need layout reflow

## Non-Negotiable Text Rules

PowerPoint text must be native PowerPoint text.

- One semantic paragraph becomes one editable PowerPoint text box.
- A paragraph that wraps into multiple visual lines stays inside one PowerPoint text box with real line breaks or paragraphs.
- Do not split one paragraph into many separate text boxes just to mimic line breaks.
- Do not merge unrelated paragraphs across cards, columns, or semantic sections.
- Titles, labels, badges, KPI numbers, and process labels remain independent text boxes.

## Typography System

Use this default font stack unless the user or client specifies otherwise:

```text
Microsoft YaHei, Noto Sans SC, Arial, sans-serif
```

Use this fixed native PowerPoint size scale:

```text
18 pt
13.5 pt
12 pt
10.5 pt
9 pt
7.5 pt
6 pt
```

Default mapping:

- Page title: `18 pt`, bold
- Subtitle: `13.5 pt`
- Section/module title: `13.5 pt`, bold
- Card title: `13.5 pt`, bold
- Main body: `12 pt`
- Dense body: `10.5 pt`
- Secondary notes, captions, legends: `9 pt`
- Fine print: `7.5 pt` or `6 pt`

Do not invent intermediate sizes unless the user explicitly requests them or a documented exception is unavoidable.

## Native Object Rules

Prefer native PowerPoint objects:

- Text boxes for all text
- Shapes/freeforms for structure
- Native connectors or lines with arrowheads
- Native shape/freeform icons when practical
- Native tables or grouped shape/text structures for table-like layouts

Allowed raster exceptions:

- Photographs
- Logos requiring brand fidelity
- Highly detailed maps
- Product UI screenshots
- Complex textures or screenshots that are not practical to rebuild

Do not use a full-slide screenshot as the base with editable text overlaid on top unless the user explicitly approves that compromise.

## Shared Icon Library

Common business icons should come from the repository icon library:

```text
assets/icons/native_icon_library.json
assets/icons/semantic_icon_map.json
tools/match_native_icon.py
```

Examples:

```bash
python tools/match_native_icon.py "automated approval workflow" --name-only
python tools/match_native_icon.py "risk warning" --x 1.2 --y 0.8 --size 0.35 --color "#5A0FB4"
```

The matcher outputs JSON shape specs for native PPTX drawing, not SVG.

## Recommended Web Pipeline

```text
Upload image(s)
  -> vision/OCR and structure extraction
  -> preflight summary
  -> icon retention choice
  -> optional report choice for multi-page jobs
  -> spec lock
  -> native PPTX reconstruction
  -> preview or structured review
  -> PPTX validation
  -> download reconstructed_deck.pptx
```

## Token-Saving Discipline

To reduce token waste:

1. Do one preflight source read.
2. Lock global decisions once.
3. Create a compact spec lock for multi-page or style-sensitive jobs.
4. Re-read the lock before each page.
5. Reuse the same typography scale and icon library.
6. Summarize only page-specific differences after the lock is created.
7. Use scripts for package/asset checks instead of asking the model to recount structure manually.

## Acceptance Metrics

Judge quality with these four metrics:

1. Visual fidelity:
   - Titles, icons, shapes, spacing, and hierarchy look close to the source.
2. Native text integrity:
   - Explanatory text remains whole semantic paragraphs in native PowerPoint text boxes.
3. PPT365 native editability:
   - No embedded SVG dependency; text, shapes, connectors, and icons remain editable where practical.
4. Human editability:
   - A human can quickly select, align, change, and reuse objects.

Target bar for ordinary business diagrams:

- Visual fidelity: at least 4/5
- Native text integrity: at least 5/5
- PPT365 native editability: at least 4/5
- Human editability: at least 4/5

## Validation

Use the repository validator when available:

```bash
python tools/validate_native_pptx.py path/to/reconstructed_deck.pptx
```

What to check:

- Valid `.pptx` package
- Slide count matches source page count
- Native text boxes exist
- Embedded SVG assets are 0
- Explicit font sizes stay inside the fixed scale
- Picture-heavy slides are documented as raster exceptions when needed

## Default Prompt

```text
Use $image-to-ppt-for-web to convert uploaded slide screenshots into a native editable PowerPoint deck. Do not use SVG. Rebuild titles, icons, shapes, and arrows natively. Keep each explanatory paragraph as one real PowerPoint text box with real line breaks. Use Microsoft YaHei and the fixed native font scale unless the user specifies otherwise.
```
