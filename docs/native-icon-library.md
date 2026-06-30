# Native Icon Library

This repository keeps common business-slide icons in one shared semantic library.

Files:

```text
assets/icons/native_icon_library.json
assets/icons/semantic_icon_map.json
tools/match_native_icon.py
```

The icon library is shared conceptually with the older `image-to-shape-safe-svg` skill, but this skill must not output SVG. The matcher emits native PPTX icon shape specs that a PPTX builder should draw as PowerPoint shapes or freeforms.

## Matching

Examples:

```bash
python tools/match_native_icon.py "自动化审批流程" --name-only
python tools/match_native_icon.py "risk warning" --x 1.2 --y 0.8 --size 0.35 --color "#5A0FB4"
```

The second command outputs JSON, not SVG.

## Retention Strategy

Ask the user before conversion:

- `preserve_all`: rebuild every visible source icon that can reasonably become native PowerPoint shapes.
- `balanced`: keep meaningful section/module icons and simplify decorative/repeated icons.
- `minimal`: remove most decorative icons and use typography, spacing, color, and simple markers.

## Native PPTX Rules

- Do not insert SVG icons and ask PowerPoint to convert them.
- Prefer native PowerPoint shapes/freeforms.
- If a source icon is too complex, report it as a raster exception or replace it with a simpler native marker after user approval.
- Keep icon style locked across the whole deck.
