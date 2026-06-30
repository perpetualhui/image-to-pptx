# Native Text Policy

PowerPoint text must be native PowerPoint text.

Do not ask PowerPoint to infer text boxes from SVG. SVG text and browser-like line wrapping are not a stable representation for editable PowerPoint text boxes.

## Rules

- One semantic paragraph becomes one PowerPoint text box.
- Multi-line explanatory text stays inside that text box with real PowerPoint line breaks or paragraphs.
- Titles, numbers, badges, process labels, and legends that need independent placement remain independent text boxes.
- Do not split one paragraph into one text box per visual line.
- Do not merge unrelated paragraphs across cards, columns, or grid cells.

## Font Scale

Use the fixed native PowerPoint scale:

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

- Page title: `18 pt`, bold.
- Subtitle: `13.5 pt`.
- Section/module title: `13.5 pt`, bold.
- Card title: `13.5 pt`, bold.
- Main body: `12 pt`.
- Dense body: `10.5 pt`.
- Secondary notes, captions, legends: `9 pt`.
- Fine print: `7.5 pt` or `6 pt`.

## Crowded Text

When text is crowded:

- Adjust text box width, line breaks, or card spacing first.
- Reduce body text from `12 pt` to `10.5 pt` only when needed.
- Use `9 pt`, `7.5 pt`, or `6 pt` only for secondary content.
- Do not invent intermediate sizes unless the user explicitly requests them.
