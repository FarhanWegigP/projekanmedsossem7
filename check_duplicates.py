"""Check duplicate papers across all paper folders.

Usage:
    python check_duplicates.py
    python check_duplicates.py --root .

The checker reports three kinds of duplicates:
  - exact: identical PDF bytes (SHA-256)
  - doi:   same DOI, even when filenames differ
  - title: same normalized title, when a title can be extracted

Exit code is 1 when at least one duplicate group is found, otherwise 0.
"""

from __future__ import annotations

import argparse
import hashlib
import re
import sys
import unicodedata
from collections import defaultdict
from dataclasses import dataclass
from pathlib import Path

import pymupdf


DOI_RE = re.compile(r"\b10\.\d{4,9}/[^\s\"<>]+", re.IGNORECASE)
BOILERPLATE_RE = re.compile(
    r"jstor|terms (and|&) conditions|content downloaded|all rights reserved|"
    r"copyright|licensed use|this article is|to cite this article|journal homepage|"
    r"creative commons|permission to make|downloaded from|collaborating with|"
    r"digital archive|forms of scholarship|not-for-profit service",
    re.IGNORECASE,
)
STOPWORDS = {
    "a", "an", "and", "for", "in", "of", "on", "or", "the", "to", "with",
    "as", "by", "from", "is", "are", "via", "using", "based",
}


@dataclass
class Paper:
    path: Path
    digest: str
    doi: str | None
    title: str | None


def normalize(value: str) -> str:
    value = unicodedata.normalize("NFKD", value).encode("ascii", "ignore").decode()
    value = value.lower().replace("&", " and ")
    value = re.sub(r"[^a-z0-9]+", " ", value)
    return re.sub(r"\s+", " ", value).strip()


def title_key(value: str) -> str:
    words = [word for word in(normalize(value).split()) if word not in STOPWORDS]
    return " ".join(words)


def file_hash(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def extract_metadata(path: Path) -> tuple[str | None, str | None]:
    """Extract DOI and a conservative title candidate from the first pages."""
    with pymupdf.open(path) as document:
        text = "\n".join(page.get_text() for page in document[:2])

    # Prefer an explicit DOI URL. PDF text extraction often inserts spaces in
    # DOI suffixes (for example ``tacl a 00459``), so remove internal spaces
    # only from the short DOI URL fragment, not from arbitrary page text.
    doi = None
    doi_url = re.search(r"(?:doi\.org/|doi:\s*)(10\.\d{4,9}/[^\s]+(?:\s+[a-z0-9]+){0,4})", text, re.I)
    if doi_url:
        doi = re.sub(r"\s+", "", doi_url.group(1)).rstrip(".,;:)").lower()
    else:
        doi_match = DOI_RE.search(text)
        if doi_match:
            doi = doi_match.group(0).rstrip(".,;:)").lower()

    lines = [re.sub(r"\s+", " ", line).strip() for line in text.splitlines()]
    lines = [line for line in lines if line]

    # Halaman sampul arsip (JSTOR dsb.): judul berada tepat sebelum "Author(s):".
    for prev, line in zip(lines, lines[1:]):
        if line.lower().startswith("author(s):") and len(title_key(prev).split()) >= 3:
            return doi, title_key(prev)

    candidates = []
    for line in lines[:40]:
        key = title_key(line)
        if not key or len(key.split()) < 4:
            continue
        if len(line) > 240 or "abstract" in key or "university" in key:
            continue
        if re.search(r"@|https?://|\b(received|accepted|published)\b", line, re.I):
            continue
        # Teks standar penerbit/arsip (halaman sampul JSTOR, lisensi, dsb.)
        # sama persis di banyak paper, jadi jangan dipakai sebagai judul.
        if BOILERPLATE_RE.search(line):
            continue
        candidates.append((len(key.split()), line))

    # The longest plausible early line is usually the title; avoid using author lines.
    title = max(candidates, key=lambda item: item[0])[1] if candidates else None
    return doi, title_key(title) if title else None


def paper_files(root: Path) -> list[Path]:
    return sorted(
        path for folder in root.iterdir()
        if folder.is_dir() and folder.name.lower().startswith("paper")
        and folder.name.lower() != "paper_parsed"
        for path in folder.rglob("*.pdf")
    )


def duplicate_groups(papers: list[Paper], attribute: str) -> list[list[Paper]]:
    groups: dict[str, list[Paper]] = defaultdict(list)
    for paper in papers:
        value = getattr(paper, attribute)
        if value:
            groups[value].append(paper)
    return [group for group in groups.values() if len(group) > 1]


def print_groups(label: str, groups: list[list[Paper]], root: Path) -> int:
    if not groups:
        return 0
    print(f"\n[{label}] {len(groups)} grup duplikat")
    for number, group in enumerate(groups, 1):
        print(f"  Grup {number}:")
        for paper in group:
            print(f"    - {paper.path.relative_to(root)}")
    return len(groups)


def main() -> int:
    parser = argparse.ArgumentParser(description="Cek duplikasi semua PDF paper.")
    parser.add_argument("--root", type=Path, default=Path("."), help="Folder project (default: .)")
    args = parser.parse_args()
    root = args.root.resolve()

    paths = paper_files(root)
    if not paths:
        print("Tidak ada PDF di folder yang namanya diawali 'paper'.")
        return 0

    papers: list[Paper] = []
    for path in paths:
        try:
            doi, title = extract_metadata(path)
            papers.append(Paper(path, file_hash(path), doi, title))
        except Exception as error:
            print(f"[WARN] gagal membaca {path.relative_to(root)}: {error}", file=sys.stderr)

    print(f"Memeriksa {len(papers)} PDF dari folder paper* ...")
    total = 0
    total += print_groups("EXACT FILE (SHA-256)", duplicate_groups(papers, "digest"), root)
    total += print_groups("DOI", duplicate_groups(papers, "doi"), root)
    total += print_groups("JUDUL", duplicate_groups(papers, "title"), root)

    if total:
        print(f"\nDitemukan {total} grup duplikat. Pisahkan atau hapus salinannya.")
        return 1
    print("\nTidak ditemukan duplikat.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
