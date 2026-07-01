# Icon Policy

Ask for icon retention before reconstruction:

- `preserve_all`: rebuild every visible icon that can reasonably become native PowerPoint shapes.
- `balanced`: keep meaningful section, module, risk, capability, and conclusion icons; simplify repeated decoration.
- `minimal`: remove most decoration and use simple markers, spacing, and typography.

Use:

```bash
python tools/match_native_icon.py "risk warning" --name-only
```

The matcher returns native PPTX icon specs, not SVG.

Rules:

- Prefer native shapes or freeforms.
- Keep one icon style across a deck.
- Ask or use a simple marker when a semantic match is weak.
- Use raster only for logos, photos, maps, UI screenshots, or very detailed source art.
