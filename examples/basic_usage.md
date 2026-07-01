# Basic Usage

Prompt:

```text
Use $image-to-pptx to rebuild these slide screenshots into a native editable PowerPoint deck.
Do not use SVG. Keep each explanatory paragraph as one real PowerPoint text box.
```

Ask before reconstruction:

```text
Icon retention: preserve_all, balanced, or minimal?
```

For multi-page input, also ask:

```text
Do you want a validation or delivery report in addition to the PPTX?
```

Default output:

```text
pptx_native/
`-- reconstructed_deck.pptx
```
