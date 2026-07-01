# Image To PPTX

Convert slide screenshots, diagrams, scanned slides, PDFs, and infographic pages into native editable PowerPoint `.pptx` files.

This skill avoids the unreliable SVG-to-shape text path. It rebuilds text as real PowerPoint text boxes, shapes as native objects, connectors as editable lines, and common icons as native shape specs when practical.

There is one skill entrypoint: `$image-to-pptx`. The file `image-to-ppt-for-web.md` is a ChatGPT web upload prompt, not a second skill.

## Defaults

- Output: `.pptx`
- Folder: `pptx_native/`
- No SVG output
- No ZIP unless requested
- Ask before multi-page validation reports
- Ask icon retention before reconstruction
- Text rule: one semantic paragraph per editable PowerPoint text box
- Font scale: `18 / 13.5 / 12 / 10.5 / 9 / 7.5 / 6 pt`

## Usage

```text
Use $image-to-pptx to rebuild these slide screenshots into a native editable PowerPoint deck.
Do not use SVG. Keep each explanatory paragraph as one real PowerPoint text box.
```

For ChatGPT web, upload or paste `image-to-ppt-for-web.md` as the prompt guide.

Required icon question:

```text
Icon retention: preserve_all, balanced, or minimal?
```

For multi-page jobs, also ask whether to include a validation or delivery report.

## Tools

Validate a generated deck:

```bash
python tools/validate_native_pptx.py path/to/deck.pptx
```

Match a common icon:

```bash
python tools/match_native_icon.py "automated approval workflow" --name-only
```

## License

MIT License. See [LICENSE](LICENSE).
