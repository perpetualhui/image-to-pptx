# Image To PPT For Web

This is a ChatGPT web upload prompt, not a Codex Skill. Do not add YAML frontmatter. The only skill entrypoint is `$image-to-pptx`.

Use this file when working in ChatGPT web with uploaded slide screenshots, diagrams, scanned slides, PDFs, or infographic pages.

## Prompt

```text
Convert the uploaded slide image(s) or PDF page(s) into one native editable PowerPoint .pptx.

Do not output SVG. Do not rely on PowerPoint converting SVG text into editable text boxes.

Before final reconstruction, ask:
1. Icon retention: preserve_all, balanced, or minimal?
2. If the upload has multiple pages: do you want a validation or delivery report?

Build the PPTX directly with native PowerPoint objects:
- Text must be real PowerPoint text boxes.
- One semantic paragraph must be one editable text box.
- Wrapped visual lines must stay inside that text box with real line breaks or paragraphs.
- Titles, short labels, KPI numbers, badges, and process labels should be separate text boxes.
- Shapes, cards, arrows, connectors, tables, and grids should be native editable objects where practical.
- Use raster only for photos, logos, maps, product UI screenshots, or details too complex to rebuild cleanly.

Default font: Microsoft YaHei.
Use this fixed point scale unless I specify otherwise:
18 / 13.5 / 12 / 10.5 / 9 / 7.5 / 6 pt.

For icons:
- preserve_all: rebuild every visible icon that can reasonably become native shapes.
- balanced: preserve meaningful icons and simplify decorative or repeated icons.
- minimal: remove most decorative icons and use simple markers.

If you have code execution, create the .pptx directly. If a repository icon JSON is uploaded, use it for matching. If not, approximate common business icons with simple native PowerPoint shapes/freeforms.

Before delivery, check:
- The file is .pptx.
- Slide count matches the upload.
- No embedded SVG assets are required.
- Native text boxes exist.
- Paragraphs are not split into one text box per visual line.
```

## Web Notes

- Do not ask the user to run local scripts.
- Do not mention local repository paths unless files were uploaded.
- Do not create ZIP output unless the user asks.
- Keep the answer short after generating the PPTX: file name, key assumptions, and any raster exceptions.
