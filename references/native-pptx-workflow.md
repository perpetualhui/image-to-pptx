# Native PPTX Workflow

This workflow rebuilds visual slide sources into native editable `.pptx` decks.

## Output

Default output:

```text
pptx_native/
`-- reconstructed_deck.pptx
```

Do not output SVG files. Do not output ZIP archives unless the user explicitly asks.

For multi-page jobs, ask whether the user wants `image_to_pptx_delivery_report.json` before creating it.

## Preflight

Before final reconstruction, record:

- Source page count.
- Source dimensions.
- Complexity level.
- Text density.
- Estimated icon count.
- Icon-retention decision: `preserve_all`, `balanced`, or `minimal`.
- Typography assumptions.
- Report preference for multi-page jobs.
- Raster exception candidates: photos, logos, maps, UI screenshots, dense screenshots, or texture-like assets.

## Reconstruction Order

1. Create or open a blank PPTX with the target slide size.
2. Define the global typography scale and palette.
3. Rebuild background bands, sections, cards, and layout grids with native shapes.
4. Add native PowerPoint text boxes.
5. Add native connectors and arrowheads.
6. Add icons as native editable shapes/freeforms where practical.
7. Add approved raster exceptions.
8. Render or inspect previews.
9. Validate the PPTX package.
10. Deliver `.pptx`.

## Text Boxes

Use native PowerPoint text boxes. A semantic paragraph is one text box.

Do not create several text boxes just because the source paragraph wraps into several visual lines. The text box should contain real PowerPoint line breaks or paragraphs.

Use independent text boxes for titles, numbers, badges, short labels, and process labels.

## SVG Ban

- Do not save SVG as final output.
- Do not insert SVG and ask PowerPoint to convert it.
- Do not use SVG `<text>` or `<tspan>` as a text reconstruction layer.
- If an SVG icon source exists, redraw it as native PowerPoint shapes/freeforms or use a documented raster exception.

## Validation Report

Only generate a multi-page report after user approval. If approved, include:

```json
{
  "file": "pptx_native/reconstructed_deck.pptx",
  "delivery": "pptx",
  "svg_output": false,
  "zip_requested": false,
  "report_requested": true,
  "slide_count": 3,
  "native_text_boxes": 42,
  "embedded_svg_assets": 0,
  "font_size_scale_pt": [18, 13.5, 12, 10.5, 9, 7.5, 6],
  "paragraph_text_box_policy": "one_semantic_paragraph_per_text_box"
}
```
