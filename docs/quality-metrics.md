# Quality Metrics

Use these metrics to judge whether an image-to-PPTX reconstruction is successful.

## 1. Visual Fidelity

The reconstructed PPTX should look like the source slide:

- Titles, subtitles, and hierarchy match the source.
- Main shapes, cards, dividers, arrows, and diagrams are in the same relative positions.
- Important icons are preserved according to the user's icon-retention choice.
- Color roles and visual emphasis are consistent.
- Layout drift is low enough that a reader recognizes the source immediately.

Suggested scoring:

```text
5 = visually very close; only minor spacing differences
4 = close; a few simplifications but source intent is clear
3 = usable but visibly simplified
2 = major layout or object mismatches
1 = not recognizably reconstructed
```

## 2. Native Text Integrity

The PPTX must be easy to edit:

- Every explanatory paragraph is one native PowerPoint text box.
- Multi-line paragraphs use real PowerPoint line breaks or paragraphs.
- Text is not split into one text box per visual line.
- Titles, labels, badges, KPI numbers, and process labels are independent text boxes.
- Text does not overlap or leave its intended container.
- Font sizes follow the fixed scale.

Suggested scoring:

```text
5 = paragraphs are clean text boxes; no overlap; easy to edit
4 = mostly clean; minor manual adjustments needed
3 = editable but several awkward text boxes
2 = many fragmented or overlapping text boxes
1 = text is not practically editable
```

## 3. PPT365 Native Editability

The deck should behave well in Microsoft PowerPoint 365:

- Output is valid `.pptx`.
- Text is native text, not SVG text.
- Shapes, arrows, and icons are editable where practical.
- No embedded SVG media.
- No full-slide screenshot fallback unless explicitly approved.
- Raster exceptions are documented.

Suggested scoring:

```text
5 = native editable PPTX, clean object structure
4 = mostly native; a few documented raster exceptions
3 = mixed native/raster but still useful
2 = heavy raster use, limited editability
1 = essentially a screenshot deck
```

## 4. Human Editability

A human editor should be able to adjust the deck quickly:

- Objects are grouped logically but not over-grouped.
- Related cards, icons, and labels align to a stable grid.
- Text boxes have sensible names/roles when the builder supports naming.
- Icons and repeated markers share a style.
- Slide-to-slide typography and spacing are consistent.

Suggested scoring:

```text
5 = easy to select, edit, align, and reuse
4 = mostly easy; minor cleanup needed
3 = editable but somewhat messy
2 = hard to select or understand object structure
1 = not practically editable
```

## Acceptance Bar

For ordinary business diagrams:

- Visual fidelity: at least 4
- Native text integrity: at least 5
- PPT365 native editability: at least 4
- Human editability: at least 4

If a slide falls below the bar, fix it before delivery or record the reason as an explicit warning.
