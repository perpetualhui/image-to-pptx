from __future__ import annotations

import argparse
import json
import re
import zipfile
from pathlib import Path
from xml.etree import ElementTree as ET


NS = {
    "p": "http://schemas.openxmlformats.org/presentationml/2006/main",
    "a": "http://schemas.openxmlformats.org/drawingml/2006/main",
}

ALLOWED_FONT_SIZES_100PT = {1800, 1350, 1200, 1050, 900, 750, 600}


def read_xml(package: zipfile.ZipFile, name: str) -> ET.Element | None:
    try:
        data = package.read(name)
    except KeyError:
        return None
    return ET.fromstring(data)


def inspect_pptx(path: Path) -> dict:
    result = {
        "file": str(path),
        "is_pptx_zip": False,
        "has_presentation_xml": False,
        "slide_count": 0,
        "native_text_shapes": 0,
        "text_paragraphs": 0,
        "text_runs": 0,
        "manual_line_breaks": 0,
        "picture_shapes": 0,
        "embedded_svg_assets": 0,
        "slides_with_text": 0,
        "slides_with_pictures": 0,
        "estimated_text_fragmentation_ratio": None,
        "explicit_font_sizes_outside_scale": [],
        "quality_signals": {},
        "hard_errors": [],
        "policy_warnings": [],
    }

    if not path.exists():
        result["hard_errors"].append("file_not_found")
        return result

    if not zipfile.is_zipfile(path):
        result["hard_errors"].append("not_a_valid_pptx_zip")
        return result

    result["is_pptx_zip"] = True

    with zipfile.ZipFile(path) as package:
        names = package.namelist()
        result["has_presentation_xml"] = "ppt/presentation.xml" in names
        if not result["has_presentation_xml"]:
            result["hard_errors"].append("missing_ppt_presentation_xml")

        content_types = package.read("[Content_Types].xml").decode("utf-8", errors="ignore") if "[Content_Types].xml" in names else ""
        svg_names = [name for name in names if name.lower().endswith(".svg")]
        if re.search(r"image/svg\+xml", content_types, re.I):
            result["embedded_svg_assets"] += 1
        result["embedded_svg_assets"] += len(svg_names)
        if result["embedded_svg_assets"]:
            result["hard_errors"].append("embedded_svg_assets_present")

        slide_names = sorted(
            name for name in names
            if re.fullmatch(r"ppt/slides/slide\d+\.xml", name)
        )
        result["slide_count"] = len(slide_names)
        if not slide_names:
            result["hard_errors"].append("no_slides_found")

        outside_sizes = set()
        for slide_name in slide_names:
            root = read_xml(package, slide_name)
            if root is None:
                continue
            slide_text_shapes = len(root.findall(".//p:sp[p:txBody]", NS))
            slide_pictures = len(root.findall(".//p:pic", NS))
            result["native_text_shapes"] += slide_text_shapes
            result["picture_shapes"] += slide_pictures
            result["text_paragraphs"] += len(root.findall(".//a:p", NS))
            result["text_runs"] += len(root.findall(".//a:r", NS))
            result["manual_line_breaks"] += len(root.findall(".//a:br", NS))
            if slide_text_shapes:
                result["slides_with_text"] += 1
            if slide_pictures:
                result["slides_with_pictures"] += 1
            for node in root.findall(".//a:rPr", NS) + root.findall(".//a:defRPr", NS):
                raw = node.get("sz")
                if not raw:
                    continue
                try:
                    size = int(raw)
                except ValueError:
                    continue
                if size not in ALLOWED_FONT_SIZES_100PT:
                    outside_sizes.add(size)

        result["explicit_font_sizes_outside_scale"] = sorted(outside_sizes)
        if result["text_paragraphs"]:
            result["estimated_text_fragmentation_ratio"] = round(result["native_text_shapes"] / result["text_paragraphs"], 3)
        result["quality_signals"] = {
            "native_text_present": result["native_text_shapes"] > 0,
            "no_embedded_svg": result["embedded_svg_assets"] == 0,
            "font_scale_clean": not outside_sizes,
            "picture_heaviness": round(result["picture_shapes"] / max(result["slide_count"], 1), 3),
            "text_box_density": round(result["native_text_shapes"] / max(result["slide_count"], 1), 3),
        }
        if outside_sizes:
            result["policy_warnings"].append("font_sizes_outside_fixed_scale")
        if result["native_text_shapes"] == 0:
            result["policy_warnings"].append("no_native_text_shapes_detected")
        if result["slide_count"] and result["slides_with_text"] < result["slide_count"]:
            result["policy_warnings"].append("some_slides_have_no_native_text")

    return result


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate native editable PPTX reconstruction constraints.")
    parser.add_argument("target", help="PPTX file to inspect")
    parser.add_argument("--json", action="store_true", help="Print machine-readable JSON")
    args = parser.parse_args()

    result = inspect_pptx(Path(args.target))
    if args.json:
        print(json.dumps(result, ensure_ascii=False, indent=2))
    else:
        print(f"{result['file']}:")
        print(f"  is_pptx_zip: {result['is_pptx_zip']}")
        print(f"  slide_count: {result['slide_count']}")
        print(f"  native_text_shapes: {result['native_text_shapes']}")
        print(f"  text_paragraphs: {result['text_paragraphs']}")
        print(f"  estimated_text_fragmentation_ratio: {result['estimated_text_fragmentation_ratio']}")
        print(f"  embedded_svg_assets: {result['embedded_svg_assets']}")
        print(f"  explicit_font_sizes_outside_scale: {result['explicit_font_sizes_outside_scale']}")
        print(f"  quality_signals: {result['quality_signals']}")
        print(f"  hard_errors: {result['hard_errors']}")
        print(f"  policy_warnings: {result['policy_warnings']}")
    return 1 if result["hard_errors"] else 0


if __name__ == "__main__":
    raise SystemExit(main())
