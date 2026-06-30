#!/usr/bin/env python3
"""Slice a generated icon grid sheet into individual PNG files."""

from __future__ import annotations

import argparse
import math
import re
from pathlib import Path

try:
    from PIL import Image
except ImportError as exc:
    raise SystemExit("Pillow is required. Install it with: python3 -m pip install pillow") from exc


def parse_labels(value: str | None, labels_file: str | None) -> list[str]:
    if labels_file:
        labels = [line.strip() for line in Path(labels_file).read_text(encoding="utf-8").splitlines()]
    elif value:
        labels = [item.strip() for item in re.split(r"[,，\n]", value)]
    else:
        raise SystemExit("Provide --labels or --labels-file.")
    labels = [label for label in labels if label]
    if not labels:
        raise SystemExit("No labels found.")
    return labels


def safe_name(label: str, index: int) -> str:
    name = re.sub(r"[\\/:*?\"<>|\s]+", "_", label).strip("._")
    return name or f"icon_{index + 1:02d}"


def build_contact_sheet(images: list[Image.Image], cols: int, out_path: Path) -> None:
    if not images:
        return
    thumb_w, thumb_h = images[0].size
    rows = math.ceil(len(images) / cols)
    sheet = Image.new("RGBA", (cols * thumb_w, rows * thumb_h), (0, 0, 0, 0))
    for index, image in enumerate(images):
        x = (index % cols) * thumb_w
        y = (index // cols) * thumb_h
        sheet.alpha_composite(image.convert("RGBA"), (x, y))
    sheet.save(out_path)


def parse_qa_sizes(value: str) -> list[int]:
    sizes: list[int] = []
    for item in re.split(r"[,，\s]+", value.strip()):
        if not item:
            continue
        try:
            size = int(item)
        except ValueError as exc:
            raise SystemExit(f"Invalid QA preview size: {item}") from exc
        if size <= 0:
            raise SystemExit("QA preview sizes must be greater than 0.")
        sizes.append(size)
    return sizes


def main() -> None:
    parser = argparse.ArgumentParser(description="Slice an equal grid icon sheet into PNG files.")
    parser.add_argument("sheet", help="Path to the generated grid image.")
    parser.add_argument("--labels", help="Comma/newline separated output labels in reading order.")
    parser.add_argument("--labels-file", help="Text file with one output label per line.")
    parser.add_argument("--cols", type=int, required=True, help="Number of grid columns.")
    parser.add_argument("--rows", type=int, help="Number of grid rows. Defaults to enough rows for labels.")
    parser.add_argument("--size", type=int, default=160, help="Final square icon size in px. Default: 160.")
    parser.add_argument("--out-dir", default="icons_out", help="Directory for sliced PNG files.")
    parser.add_argument("--margin", type=int, default=0, help="Outer sheet margin in px before the grid starts.")
    parser.add_argument("--gutter", type=int, default=0, help="Gutter width in px between grid cells.")
    parser.add_argument("--preview", action="store_true", help="Also write preview.png contact sheet.")
    parser.add_argument(
        "--qa-sizes",
        default="65",
        help="Comma-separated small preview sizes to write when --preview is used. Default: 65.",
    )
    args = parser.parse_args()

    if args.cols <= 0:
        raise SystemExit("--cols must be greater than 0.")
    if args.size <= 0:
        raise SystemExit("--size must be greater than 0.")

    labels = parse_labels(args.labels, args.labels_file)
    rows = args.rows or math.ceil(len(labels) / args.cols)
    if rows <= 0:
        raise SystemExit("--rows must be greater than 0.")
    if len(labels) > args.cols * rows:
        raise SystemExit("More labels than grid cells.")

    sheet_path = Path(args.sheet)
    out_dir = Path(args.out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)

    with Image.open(sheet_path) as source:
        source = source.convert("RGBA")
        usable_w = source.width - (2 * args.margin) - ((args.cols - 1) * args.gutter)
        usable_h = source.height - (2 * args.margin) - ((rows - 1) * args.gutter)
        if usable_w <= 0 or usable_h <= 0:
            raise SystemExit("Margin/gutter values leave no usable image area.")
        cell_w = usable_w / args.cols
        cell_h = usable_h / rows

        outputs: list[Image.Image] = []
        for index, label in enumerate(labels):
            col = index % args.cols
            row = index // args.cols
            left = round(args.margin + col * (cell_w + args.gutter))
            top = round(args.margin + row * (cell_h + args.gutter))
            right = round(left + cell_w)
            bottom = round(top + cell_h)
            icon = source.crop((left, top, right, bottom))
            icon = icon.resize((args.size, args.size), Image.Resampling.LANCZOS)
            output_path = out_dir / f"{safe_name(label, index)}.png"
            icon.save(output_path)
            outputs.append(icon)

    if args.preview:
        build_contact_sheet(outputs, min(args.cols, len(outputs)), out_dir / "preview.png")
        for qa_size in parse_qa_sizes(args.qa_sizes):
            qa_outputs = [
                image.resize((qa_size, qa_size), Image.Resampling.LANCZOS)
                for image in outputs
            ]
            build_contact_sheet(qa_outputs, min(args.cols, len(qa_outputs)), out_dir / f"preview_{qa_size}.png")

    print(f"Sliced {len(labels)} icons into {out_dir}")


if __name__ == "__main__":
    main()
