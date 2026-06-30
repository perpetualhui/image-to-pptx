# Basic Usage

Prompt:

```text
Use $image-to-pptx to rebuild these slide screenshots into a native editable PowerPoint deck.
Do not use SVG. Each explanatory paragraph must be a real PowerPoint text box.
```

Required first response before conversion:

```text
Do you want me to preserve all source icons, or should decorative/repeated icons be simplified?
Choices: preserve_all, balanced, minimal.
```

For multi-page conversion, also ask:

```text
Do you want a validation/delivery report in addition to the PPTX?
```

Expected output by default:

```text
pptx_native/
`-- reconstructed_deck.pptx
```

Do not output SVG or ZIP files unless the user explicitly asks.
