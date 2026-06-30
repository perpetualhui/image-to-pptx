# Image To PPTX

Convert slide-like images, screenshots, scanned slides, diagrams, and infographic pages into native editable PowerPoint `.pptx` files.

This skill replaces the SVG-to-shape workflow for PowerPoint editing. It does not ask PowerPoint to guess text boxes from SVG text. Instead, it rebuilds the slide directly with native PowerPoint text boxes, shapes, connectors, and editable objects.

It borrows the useful parts of the older local SVG skill and `ppt-master`: semantic icon matching, icon-retention confirmation, spec-lock discipline, style anchors, quality gates, and fixed typography. It does not borrow the SVG output path.

## Why Not SVG

PowerPoint can insert SVG and convert SVG graphics into Office shapes, but that does not guarantee browser-style SVG text will become native multi-line PowerPoint text boxes. SVG `<text>` and `<tspan>` may be flattened, split, or lose line-break semantics after conversion.

For editable PPT output, generate native PPTX directly.

References:

- [SlideModel: SVG in PowerPoint](https://slidemodel.com/svg-in-powerpoint/)
- [svg2pptx on PyPI](https://pypi.org/project/svg2pptx/)

## Defaults

- Output: `.pptx`
- Default folder: `pptx_native/`
- No SVG final output
- No ZIP unless explicitly requested
- Ask before multi-page delivery reports
- Text: real PowerPoint text boxes
- Paragraph policy: one semantic paragraph per editable text box
- Font: Microsoft YaHei
- Font-size scale: `18 / 13.5 / 12 / 10.5 / 9 / 7.5 / 6 pt`
- Shared common icon library: `assets/icons/`
- Quality metrics: visual fidelity, native text integrity, PPT365 editability, human editability

## Usage

```text
Use $image-to-pptx to rebuild these slide screenshots into a native editable PowerPoint deck.
Do not use SVG. Each explanatory paragraph must be a real PowerPoint text box.
```

Before conversion, ask the icon-retention question:

```text
Do you want me to preserve all source icons, or should decorative/repeated icons be simplified?
Choices: preserve_all, balanced, minimal.
```

For multi-page conversion, ask whether to include a validation/delivery report.

## Validation

```bash
python tools/validate_native_pptx.py path/to/deck.pptx
```

JSON output:

```bash
python tools/validate_native_pptx.py --json path/to/deck.pptx
```

Icon matching:

```bash
python tools/match_native_icon.py "自动化审批流程" --name-only
```

## License

MIT License. See [LICENSE](LICENSE).
