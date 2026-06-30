from __future__ import annotations

import argparse
import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
ICON_DIR = ROOT / "assets" / "icons"
LIBRARY_PATH = ICON_DIR / "native_icon_library.json"
MAP_PATH = ICON_DIR / "semantic_icon_map.json"


def load_json(path: Path) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))


def pick_icon(query: str, library: dict, mapping: dict) -> str:
    text = query.casefold()
    aliases = mapping.get("aliases", {})
    matches = []
    for alias, icon_name in aliases.items():
        if alias.casefold() in text and icon_name in library["icons"]:
            matches.append((len(alias), alias, icon_name))
    if matches:
        matches.sort(reverse=True)
        return matches[0][2]

    best_name = mapping.get("default_icon", "workflow")
    best_score = 0
    for name, spec in library["icons"].items():
        score = 0
        if name.casefold() in text:
            score += 3
        for tag in spec.get("tags", []):
            if str(tag).casefold() in text:
                score += 2
        if score > best_score:
            best_name = name
            best_score = score
    return best_name


def to_native_shape_spec(icon_name: str, library: dict, x: float, y: float, size: float, color: str) -> dict:
    icon = library["icons"][icon_name]
    return {
        "type": "native_icon",
        "name": icon_name,
        "coordinate_system": library.get("coordinate_system", "24x24"),
        "x": x,
        "y": y,
        "size": size,
        "stroke": color,
        "stroke_width": round((float(library.get("stroke_width", 1.8)) / 24.0) * size, 3),
        "fill": "none",
        "pptx_strategy": "draw_as_native_shapes_or_freeforms",
        "editable": True,
        "elements": icon.get("elements", []),
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Match a semantic label to a native PPTX icon shape spec.")
    parser.add_argument("query", help="Semantic label or short phrase, such as automation, risk, workflow, or 数据")
    parser.add_argument("--x", type=float, default=0, help="Top-left x coordinate in slide units chosen by the builder")
    parser.add_argument("--y", type=float, default=0, help="Top-left y coordinate in slide units chosen by the builder")
    parser.add_argument("--size", type=float, default=48, help="Icon box size in slide units chosen by the builder")
    parser.add_argument("--color", default="#333333", help="Stroke color")
    parser.add_argument("--name-only", action="store_true", help="Only print the matched icon name")
    args = parser.parse_args()

    library = load_json(LIBRARY_PATH)
    mapping = load_json(MAP_PATH)
    icon_name = pick_icon(args.query, library, mapping)
    if args.name_only:
        print(icon_name)
    else:
        print(json.dumps(to_native_shape_spec(icon_name, library, args.x, args.y, args.size, args.color), ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
