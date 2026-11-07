"""Convert a DOCX document to Markdown and extract embedded images."""

from __future__ import annotations

import argparse
import re
import shutil
import zipfile
from pathlib import Path
from xml.etree import ElementTree as ET


W = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"
R = "http://schemas.openxmlformats.org/officeDocument/2006/relationships"
PR = "http://schemas.openxmlformats.org/package/2006/relationships"
NS = {"w": W, "a": "http://schemas.openxmlformats.org/drawingml/2006/main", "r": R}


def tag(name: str) -> str:
    return f"{{{W}}}{name}"


def clean_text(text: str) -> str:
    return re.sub(r"[ \t]+", " ", text.replace("\u00a0", " ")).strip()


def read_relationships(zf: zipfile.ZipFile) -> dict[str, str]:
    root = ET.fromstring(zf.read("word/_rels/document.xml.rels"))
    result = {}
    for rel in root:
        rid = rel.attrib.get("Id")
        target = rel.attrib.get("Target", "")
        if rid and target.startswith("media/"):
            result[rid] = "word/" + target
    return result


def run_markdown(run: ET.Element, image_map: dict[str, str], image_count: list[int]) -> str:
    parts: list[str] = []
    for node in run.iter():
        if node.tag == tag("t"):
            parts.append(node.text or "")
        elif node.tag == tag("tab"):
            parts.append("\t")
        elif node.tag == tag("br"):
            parts.append("\n")
        elif node.tag == f"{{{NS['a']}}}blip":
            rid = node.attrib.get(f"{{{R}}}embed")
            if rid in image_map:
                image_count[0] += 1
                image_name = image_map[rid]
                parts.append(f"\n![Gambar {image_count[0]}](images/{image_name})\n")

    value = "".join(parts)
    props = run.find("w:rPr", NS)
    if props is not None and value.strip():
        bold = props.find("w:b", NS) is not None
        italic = props.find("w:i", NS) is not None
        if bold:
            value = f"**{value}**"
        if italic:
            value = f"*{value}*"
    return value


def paragraph_markdown(paragraph: ET.Element, image_map: dict[str, str], image_count: list[int]) -> str:
    parts = []
    for node in paragraph:
        if node.tag == tag("r"):
            parts.append(run_markdown(node, image_map, image_count))
        elif node.tag == tag("hyperlink"):
            for run in node.iter(tag("r")):
                parts.append(run_markdown(run, image_map, image_count))
        elif node.tag == tag("fldSimple"):
            for run in node.iter(tag("r")):
                parts.append(run_markdown(run, image_map, image_count))

    value = "".join(parts).strip()
    ppr = paragraph.find("w:pPr", NS)
    style = ""
    if ppr is not None:
        style_node = ppr.find("w:pStyle", NS)
        if style_node is not None:
            style = style_node.attrib.get(tag("val"), "")

    heading = re.search(r"(?:Heading|heading)([1-6])", style)
    if heading and value:
        return f"{'#' * int(heading.group(1))} {value}"
    if style.lower() in {"title", "judul"} and value:
        return f"# {value}"
    return value


def table_markdown(table: ET.Element, image_map: dict[str, str], image_count: list[int]) -> str:
    rows: list[list[str]] = []
    for row in table.findall("w:tr", NS):
        cells = []
        for cell in row.findall("w:tc", NS):
            paragraphs = [paragraph_markdown(p, image_map, image_count) for p in cell.findall("w:p", NS)]
            cells.append("<br>".join(x for x in paragraphs if x).replace("|", "\\|"))
        if cells:
            rows.append(cells)
    if not rows:
        return ""
    width = max(len(row) for row in rows)
    rows = [row + [""] * (width - len(row)) for row in rows]
    output = ["| " + " | ".join(rows[0]) + " |", "| " + " | ".join("---" for _ in range(width)) + " |"]
    output.extend("| " + " | ".join(row) + " |" for row in rows[1:])
    return "\n".join(output)


def convert(source: Path, output_dir: Path) -> Path:
    output_dir.mkdir(parents=True, exist_ok=True)
    image_dir = output_dir / "images"
    image_dir.mkdir(exist_ok=True)

    with zipfile.ZipFile(source) as zf:
        relationships = read_relationships(zf)
        image_map: dict[str, str] = {}
        for rid, target in relationships.items():
            original = Path(target).name
            destination = image_dir / original
            destination.write_bytes(zf.read(target))
            image_map[rid] = original

        document = ET.fromstring(zf.read("word/document.xml"))
        body = document.find("w:body", NS)
        if body is None:
            raise ValueError("word/document.xml tidak memiliki body")

        blocks = []
        image_count = [0]
        for child in body:
            if child.tag == tag("p"):
                value = paragraph_markdown(child, image_map, image_count)
                if value:
                    blocks.append(value)
            elif child.tag == tag("tbl"):
                value = table_markdown(child, image_map, image_count)
                if value:
                    blocks.append(value)

    markdown = "---\n sumber: " + str(source) + "\n---\n\n" + "\n\n".join(blocks) + "\n"
    destination = output_dir / f"{source.stem}.md"
    destination.write_text(markdown, encoding="utf-8")
    return destination


def main() -> int:
    parser = argparse.ArgumentParser(description="Konversi DOCX ke Markdown + ekstrak gambar.")
    parser.add_argument("source", type=Path)
    parser.add_argument("output_dir", type=Path)
    args = parser.parse_args()
    result = convert(args.source, args.output_dir)
    print(f"Selesai: {result}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
