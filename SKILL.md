---
name: image-to-pptx
description: Rebuild slide-like images, screenshots, flowcharts, business diagrams, scanned slides, or infographic PNG/JPG/PDF pages into native editable PowerPoint .pptx files. Use when the user wants image-to-PPTX reconstruction, real PowerPoint text boxes with true line breaks, editable shapes/arrows/icons, batch conversion, or wants to avoid SVG-to-shape text conversion problems.
metadata:
  short-description: Image to native editable PPTX
---

# Image To PPTX

Use this skill to reconstruct slide-like visual inputs into native editable PowerPoint `.pptx` files.

The goal is not to place a full-slide screenshot into PowerPoint. The goal is to rebuild the slide with native PowerPoint objects: text boxes, paragraphs, shapes, connectors, icons, tables, charts when practical, and selectively used raster assets only when an object cannot reasonably be reconstructed.

## Core Direction

SVG is deprecated for this workflow.

Do not rely on PowerPoint's SVG-to-shapes conversion to recover text boxes. PowerPoint 365 can insert SVG and convert SVG graphics to Office shapes, but this is not a reliable contract for restoring SVG text as native multi-line PowerPoint text boxes. Browser SVG text rendering, especially `<text>` plus `<tspan>`, can be flattened, split, or converted unpredictably after PowerPoint conversion.

Therefore:

- Final output must be `.pptx`.
- Text must be native PowerPoint text boxes.
- Multi-line explanatory text must use real PowerPoint text box paragraphs or real line breaks.
- Do not deliver SVG as the final artifact.
- Do not use SVG as an intermediate text-box reconstruction strategy.
- Do not insert SVG icons and ask PowerPoint to convert them. Redraw icons as native PowerPoint shapes/freeforms, or use a documented bitmap exception when editability is not practical.

## Default Output Contract

Default delivery:

- Single-page input: one `.pptx` file with one slide.
- Multi-page input: one `.pptx` deck with slides in source order.
- Do not output SVG files.
- Do not output ZIP archives unless the user explicitly requests compressed packaging.
- For multi-page conversion, ask whether the user wants a validation/delivery report before creating one.

Default output folder:

```text
pptx_native/
```

## Mandatory Preflight Gates

Before final PPTX reconstruction, ask or resolve these items:

1. Icon retention:
   - Preserve all: rebuild every visible source icon that can reasonably become editable PowerPoint shapes.
   - Balanced: keep meaningful section/module icons and simplify decorative or repeated icons.
   - Minimal: remove most decorative icons and use typography, spacing, color, and simple markers.
2. Multi-page report:
   - For multi-page jobs, ask whether to include a validation/delivery report.
3. Typography and layout:
   - Confirm client-specific font, color, title-size, spacing, or master-template requirements when the source is dense, inconsistent, or likely to need reflow.

If the user already gave an explicit standing preference, apply it without repeatedly asking.

## Native PowerPoint Text Rules

Text is the main reason this skill exists. Treat native text boxes as a hard requirement.

- One semantic paragraph must become one editable PowerPoint text box.
- A body/explanatory paragraph that appears as multiple visual lines must stay inside one PowerPoint text box with real line breaks or paragraphs.
- Do not split one paragraph into many separate text boxes merely to mimic visual line breaks.
- Do not merge unrelated paragraphs across cards, columns, grid cells, or semantic sections.
- Do not use SVG `<text>`, `<tspan>`, or SVG conversion to represent text.

Use independent text boxes for:

- Page titles.
- Subtitles.
- Section/module titles.
- Card titles.
- KPI numbers.
- Numbered circle values.
- Badges and tags.
- Axis labels and legends that need independent placement.
- Process labels such as `P2P`, `O2C`, `R2R`.

Use one paragraph text box for:

- Card body paragraphs.
- Supporting explanation paragraphs.
- Notes.
- Benefit or conclusion sentences.
- Same-style bullet groups when they belong to one semantic block.

## Typography System

Use this typography system across the entire page or batch unless the user or client specifies otherwise.

Default font:

- `Microsoft YaHei`
- Fallback: `Microsoft YaHei, Noto Sans SC, Arial, sans-serif`

The legacy SVG pixel scale maps to native PowerPoint point sizes:

```text
24 px -> 18 pt
18 px -> 13.5 pt
16 px -> 12 pt
14 px -> 10.5 pt
12 px -> 9 pt
10 px -> 7.5 pt
8 px  -> 6 pt
```

Use only this scale unless the user explicitly requests otherwise or a documented reconstruction exception is unavoidable.

Default mapping:

- Page title: `18 pt`, bold.
- Subtitle or small text below title: `13.5 pt`.
- Section/module title: `13.5 pt`, bold.
- Card title: `13.5 pt`, bold.
- Main body text: `12 pt`.
- Dense body text: `10.5 pt`.
- Secondary notes, captions, legends: `9 pt`.
- Fine print or compact annotations: `7.5 pt` or `6 pt`.

When text is crowded:

- Prefer adjusting line breaks, box width, card spacing, or slide layout before changing the typography system.
- Prefer reducing body text from `12 pt` to `10.5 pt` before distorting the layout.
- Use `9 pt`, `7.5 pt`, or `6 pt` only for clearly secondary information.
- Do not mix unrelated font scales across pages in one batch. Lock the scale from the style anchor and reuse it.

## Native Object Rules

Rebuild with native PowerPoint objects whenever practical:

- Rectangles, rounded rectangles, circles, lines, polygons, connectors, and freeforms for structure.
- PowerPoint text boxes for all text.
- PowerPoint connectors or lines with native arrowheads for arrows.
- Editable shape/freeform icons for important icons.
- Native tables or grouped text/shape grids for table-like content.
- Native charts only when the data can be reasonably inferred; otherwise use editable approximations or ask.

Allowed raster exceptions:

- Photographs.
- Logos that must remain brand-accurate.
- Highly detailed maps, screenshots, product UI captures, or texture-like assets where native reconstruction would be misleading or too costly.

Do not use a full-slide screenshot as the base with editable text overlaid on top unless the user explicitly accepts a non-editable background compromise.

## Recommended Workflow

1. Inspect source dimensions and composition.
2. Classify complexity: simple, medium, complex, or very complex.
3. Create a preflight note: slide count, text density, estimated icon count, object strategy, typography assumptions, icon-retention status, and report preference.
4. Ask required preflight questions before final reconstruction.
5. Choose a style anchor for multi-page batches.
6. Rebuild each page with native PowerPoint objects.
7. Use one native text box per semantic paragraph.
8. Use the fixed typography scale across the page or batch.
9. Render previews or inspect generated slides.
10. Validate the PPTX structure with `tools/validate_native_pptx.py` when possible.
11. Deliver the final `.pptx`.

## Validation Targets

Hard targets:

- Output is a valid `.pptx` package.
- Slide count matches the source page count.
- Text exists as native PowerPoint text boxes, not SVG text.
- No embedded SVG media or SVG conversion dependency.
- No full-slide raster screenshot fallback unless explicitly approved.

Policy targets:

- Font sizes use the fixed scale.
- One semantic paragraph maps to one text box.
- Multi-line explanatory text uses real PowerPoint line breaks or paragraphs.
- Icons follow the user's chosen retention strategy.
- Report generation for multi-page jobs is approved before creation.

## When To Use Which Reference

- For native PPTX workflow rules, read `references/native-pptx-workflow.md`.
- For text and typography rules, read `docs/native-text-policy.md`.
- For automated checks, use `tools/validate_native_pptx.py`.

## Naming

Use readable English slugs:

```text
01_native_business_process_reconstruction.pptx
03_ai_expense_management_platform.pptx
image_to_pptx_delivery_report.json
```

For revised versions, append `_v2`, `_v3`, etc. rather than overwriting user-fixed files.
