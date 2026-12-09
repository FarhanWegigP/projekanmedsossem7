"""
Paper extractor: PDF -> markdown teks murah + gambar terpisah.

Script ini otomatis membaca semua folder di sebelahnya yang namanya diawali
"paper" (paper, paperBAB1, paperBAB2, ...), termasuk subfolder di dalamnya.
Folder "paper_parsed" (hasil) otomatis dilewati.

Struktur:
    paperBAB1/*.pdf               <- taruh PDF di sini
    paperBAB2/*.pdf
    paper_parsed/
        paperBAB1/
            text/<nama>.md        <- versi murah untuk dibaca AI
            images/<nama>/*.png   <- gambar hasil ekstrak
        paperBAB2/...

Cara pakai:
    pip install pymupdf4llm
    python extract.py                     # proses PDF baru di semua folder paper*
    python extract.py --only paperBAB2    # hanya folder tertentu
    python extract.py --force             # proses ulang semua
    python extract.py --keep-refs         # jangan buang daftar pustaka
"""
import argparse
import hashlib
import re
import shutil
import sys
from collections import Counter
from pathlib import Path

import pymupdf
import pymupdf4llm

BASE = Path(__file__).parent
PARSED_DIR = BASE / "paper_parsed"
SOURCE_PREFIX = "paper"

# Deteksi OCR otomatis: halaman dianggap "kosong" kalau teksnya kurang dari
# OCR_MIN_CHARS karakter; OCR menyala kalau >= OCR_EMPTY_RATIO halaman kosong.
OCR_MIN_CHARS = 50
OCR_EMPTY_RATIO = 0.3
# Kalau markdown < 30% panjang teks PDF, anggap parsing gagal dan pakai teks mentah.
FALLBACK_MIN_RATIO = 0.3
# Kalau > 5% karakter rusak (U+FFFD/private-use), anggap font PDF rusak.
GARBLED_MAX_RATIO = 0.05

DOI_RE = re.compile(r"\b(10\.\d{4,9}/[^\s\"<>]+)", re.I)
REF_RE = re.compile(
    r"\n[#*\s]*(references|daftar pustaka|bibliography)[*\s:]*(\n|(?=[-\s]*\[?1[\].]))",
    re.I,
)
DOI_URL_RE = re.compile(r"doi\.org/(10\.\d{4,9}/[^\s\"<>]+)", re.I)
REF_HEADING_RE = re.compile(r"^#{1,6}\s*\**\s*(references|daftar pustaka|bibliography)\b[^\n]*$", re.I | re.M)
APPENDIX_RE = re.compile(
    r"^#{1,6}\s*\**\s*((?i:appendix|appendices|lampiran|supplementary)|[A-H](\.\d+)?\s+\S)", re.M
)
PIC_RE = re.compile(r"<!-- Start of picture text -->(.*?)<!-- End of picture text -->", re.S)
GARBAGE_MARK = "[teks rusak dari gambar/tabel dibuang]"
# Halaman dianggap tidak tertangkap kalau < 50% barisnya muncul di markdown.
PAGE_MIN_COVERAGE = 0.5
# Di bawah ini teks dianggap tidak terbaca (font PDF tanpa peta Unicode).
MIN_LETTER_RATIO = 0.5


def safe_name(stem: str) -> str:
    return re.sub(r"[^\w\-]+", "_", stem).strip("_")


# Windows membatasi path 260 karakter. pymupdf4llm menamai gambar dengan nama
# file PDF secara utuh, sehingga judul paper yang panjang muncul dua kali di
# path gambar dan proses gagal. Nama folder gambar dipendekkan, dan PDF dibuka
# dari memori dengan nama pendek agar nama file gambarnya juga pendek.
IMG_DIR_MAX = 60
IMG_PREFIX = "hal"


def image_dir_name(name: str) -> str:
    if len(name) <= IMG_DIR_MAX:
        return name
    return f"{name[:IMG_DIR_MAX - 7].rstrip('_')}_{hashlib.sha1(name.encode()).hexdigest()[:6]}"


def source_folders(only: list[str] | None) -> list[Path]:
    """Folder sumber = folder di BASE yang diawali 'paper', kecuali folder hasil."""
    folders = [
        d for d in sorted(BASE.iterdir())
        if d.is_dir()
        and d.name.lower().startswith(SOURCE_PREFIX)
        and d.resolve() != PARSED_DIR.resolve()
    ]
    if only:
        wanted = {o.lower() for o in only}
        folders = [d for d in folders if d.name.lower() in wanted]
    return folders


def _clean_doi(doi: str) -> str:
    doi = re.sub(r"/-/DCSupplemental.*$", "", doi, flags=re.I)
    return doi.rstrip(".,;)]")


def find_doi(pdf_path: Path) -> str:
    """Cari DOI di 2 halaman pertama (berguna untuk sitasi Bab 2).

    DOI yang paling sering muncul sebagai tautan doi.org dipilih, karena DOI
    pertama di halaman sering milik materi suplemen, bukan artikelnya."""
    with pymupdf.open(pdf_path) as doc:
        text = " ".join(doc[i].get_text() for i in range(min(2, len(doc))))
    # DOI patah di akhir baris, mis. '10.1073/pnas.\n2305016120'
    text = re.sub(r"(10\.\d{4,9}/[^\s\"<>]*[./_-])\n(\d)", r"\1\2", text)
    # MIT Press (TACL, Computational Linguistics): garis bawah terbaca spasi,
    # mis. '10.1162/coli a 00502' -> '10.1162/coli_a_00502'
    text = re.sub(r"(10\.1162/[a-z]+) ([a-z]) (\d{5})", r"\1_\2_\3", text)
    cands = [_clean_doi(d) for d in DOI_URL_RE.findall(text)]
    if not cands:
        cands = [
            _clean_doi(m.group(1)) for m in DOI_RE.finditer(text)
            if "suppl" not in text[max(0, m.start() - 25):m.start()].lower()
        ]
    cands = [c for c in cands if len(c) > 12]
    return Counter(cands).most_common(1)[0][0] if cands else "-"


def strip_references(md: str) -> str:
    """Buang daftar pustaka. Kalau sesudahnya ada lampiran, lampiran dipertahankan.

    Judul References berupa heading markdown dicari mulai 20% naskah, karena
    pada paper dengan lampiran panjang daftar pustaka bisa berada di paruh
    pertama. Tanpa heading, pola lama dipakai dan hanya di paruh akhir naskah:
    dokumen non-akademik (mis. lampiran undang-undang) bisa menyebut kata itu di
    awal sebagai isi, sehingga pencarian dari awal salah tembak."""
    heads = list(REF_HEADING_RE.finditer(md, len(md) // 5))
    if heads:
        m = heads[-1]
        nxt = APPENDIX_RE.search(md, m.end())
        return md[: m.start()] + (md[nxt.start():] if nxt else "")
    m = REF_RE.search(md, len(md) // 2)
    return md[: m.start()] if m else md


def _norm(s: str) -> str:
    return re.sub(r"[^a-z0-9]", "", s.lower())


def page_coverage(raw: str, md: str) -> float:
    """Proporsi baris teks PDF (yang cukup panjang) yang muncul di markdown halaman itu."""
    lines = [_norm(l) for l in raw.split("\n") if len(_norm(l)) > 25]
    if len(lines) < 5:
        return 1.0
    body = _norm(md)
    return sum(l[:25] in body for l in lines) / len(lines)


def letter_ratio(text: str) -> float:
    """Proporsi huruf Latin dasar di antara karakter non-spasi. Teks normal
    sekitar 0,7-0,8; PDF dengan font tanpa peta Unicode menghasilkan huruf
    Latin-1 acak (mis. '³¬G·(Ê') sehingga rasionya jauh lebih rendah."""
    body = re.sub(r"\[Gambar:[^\]]*\]|<!--.*?-->|\s+", "", text, flags=re.S)
    if not body:
        return 1.0
    return len(re.findall(r"[A-Za-z]", body)) / len(body)


def drop_garbage(md: str) -> str:
    """Buang teks rusak dari gambar dan tabel yang fontnya tanpa peta Unicode."""
    md = PIC_RE.sub(lambda m: "" if garbled_ratio(m.group(1)) > GARBLED_MAX_RATIO else m.group(0), md)
    out: list[str] = []
    for line in md.split("\n"):
        if len(line.strip()) > 10 and garbled_ratio(line) > 0.3:
            if not out or out[-1] != GARBAGE_MARK:
                out.append(GARBAGE_MARK)
        else:
            out.append(line)
    return "\n".join(out)


def needs_ocr(pdf_path: Path) -> tuple[bool, str]:
    """Deteksi paper hasil scan: banyak halaman tanpa text layer.
    Return (butuh_ocr, alasan untuk log)."""
    with pymupdf.open(pdf_path) as doc:
        total = len(doc)
        empty = sum(1 for page in doc if len(page.get_text().strip()) < OCR_MIN_CHARS)
    if total and empty / total >= OCR_EMPTY_RATIO:
        return True, f"{empty}/{total} halaman tanpa teks (kemungkinan scan)"
    return False, f"{empty}/{total} halaman tanpa teks"


def paper_name(pdf_path: Path, src_folder: Path) -> str:
    """Nama unik di dalam folder sumber (subfolder ikut jadi prefix)."""
    rel = pdf_path.relative_to(src_folder).with_suffix("")
    return safe_name("_".join(rel.parts))


def garbled_ratio(text: str) -> float:
    """Proporsi karakter rusak: U+FFFD, private-use area, atau control char."""
    body = re.sub(r"\[Gambar:[^\]]*\]|!\[[^\]]*\]\([^)]+\)|\s+", "", text)
    if not body:
        return 0.0
    bad = sum(
        1 for c in body
        if c == "�" or 0xE000 <= ord(c) <= 0xF8FF or ord(c) < 32
    )
    return bad / len(body)


def md_body_len(md: str) -> int:
    """Panjang teks markdown tanpa link/penanda gambar."""
    return len(re.sub(r"!\[[^\]]*\]\([^)]+\)|\[Gambar:[^\]]*\]", "", md).strip())


def tidy(t: str) -> str:
    """Rapikan teks mentah per halaman: sambung kata terpotong dan baris tunggal."""
    t = re.sub(r"(\w)-\s*\n\s*(\w)", r"\1\2", t)
    t = re.sub(r"[ \t]*\n(?!\n)[ \t]*", " ", t)
    return re.sub(r"[ \t]{2,}", " ", t).strip()


def pages_to_md(pages_text: list[str]) -> str:
    return "\n\n".join(
        f"<!-- halaman {i} -->\n{tidy(t)}" for i, t in enumerate(pages_text, 1) if t.strip()
    )


def ocr_pages(pdf_path: Path) -> list[str]:
    """OCR penuh tiap halaman (butuh Tesseract)."""
    out = []
    with pymupdf.open(pdf_path) as doc:
        for page in doc:
            tp = page.get_textpage_ocr(full=True, dpi=300)
            out.append(page.get_text(textpage=tp))
    return out


def process(pdf_path: Path, src_folder: Path, keep_refs: bool) -> list[str]:
    name = paper_name(pdf_path, src_folder)

    out_root = PARSED_DIR / src_folder.name
    text_dir = out_root / "text"
    img_folder = out_root / "images" / image_dir_name(name)
    if img_folder.exists():
        shutil.rmtree(img_folder)  # hasil lama dari --force, dibuat ulang
    img_folder.mkdir(parents=True, exist_ok=True)

    warnings: list[str] = []
    scan_tanpa_ocr = False
    use_ocr, reason = needs_ocr(pdf_path)
    if use_ocr and not shutil.which("tesseract"):
        print(f"  [OCR] dibutuhkan ({reason}) tapi Tesseract belum terpasang.")
        use_ocr = False
        scan_tanpa_ocr = True
    elif use_ocr:
        print(f"  [OCR] menyala otomatis: {reason}")
    else:
        print(f"  [OCR] tidak perlu: {reason}")

    with pymupdf.open(stream=pdf_path.read_bytes(), filetype="pdf") as doc:
        chunks = pymupdf4llm.to_markdown(
            doc,
            filename=IMG_PREFIX,
            write_images=True,
            image_path=str(img_folder),
            image_format="png",
            header=False,
            footer=False,
            use_ocr=use_ocr,
            page_chunks=True,
        )
        raw_pages = [page.get_text() for page in doc]

    # Halaman yang isinya tidak tertangkap (mis. tabel besar dibaca sebagai
    # gambar) dilengkapi dengan teks mentah halaman itu.
    low = [
        i for i, ch in enumerate(chunks)
        if not use_ocr and i < len(raw_pages) and page_coverage(raw_pages[i], ch["text"]) < PAGE_MIN_COVERAGE
    ]
    if chunks and len(low) >= len(chunks) / 2:
        # Hampir semua halaman gagal (mis. scan JSTOR dengan lapisan teks OCR
        # yang dibaca sebagai gambar utuh): pakai teks mentah seluruhnya.
        print(f"  [FALLBACK] {len(low)}/{len(chunks)} halaman tidak tertangkap -> pakai teks mentah per halaman")
        md = pages_to_md(raw_pages)
    else:
        parts = []
        for i, ch in enumerate(chunks):
            text = ch["text"]
            if i in low:
                text += (f"\n\n<!-- teks mentah halaman {i + 1}: sebagian isi halaman ini tidak "
                         f"tertangkap parser -->\n{tidy(raw_pages[i])}\n")
                print(f"  [HALAMAN {i + 1}] isi tidak tertangkap -> ditambah teks mentah")
            parts.append(text)
        md = "\n\n".join(parts)

    # Paper scan tanpa OCR: simpan gambar tiap halaman supaya isinya masih bisa
    # dibaca langsung (oleh manusia atau AI yang bisa membaca gambar).
    if scan_tanpa_ocr:
        with pymupdf.open(pdf_path) as doc:
            for page in doc:
                page.get_pixmap(dpi=150).save(img_folder / f"halaman-{page.number + 1:03d}.png")
        warnings.append(f"PDF hasil scan ({reason}) dan Tesseract belum terpasang, teks tidak bisa "
                        f"diambil. Baca gambar halaman di {src_folder.name}/images/{img_folder.name}/halaman-*.png, "
                        "atau pasang Tesseract lalu jalankan ulang dengan --force")
    with pymupdf.open(pdf_path) as doc:
        pages_text = [page.get_text() for page in doc]
    raw_len = sum(len(t) for t in pages_text)

    # Kasus 1: font PDF rusak (tidak punya peta Unicode), teks keluar sebagai
    # karakter acak. Satu-satunya jalan adalah OCR ulang dari gambar halaman.
    if garbled_ratio(md) > GARBLED_MAX_RATIO:
        if shutil.which("tesseract"):
            print(f"  [FONT RUSAK] {garbled_ratio(md):.0%} karakter rusak -> OCR ulang semua halaman")
            md = pages_to_md(ocr_pages(pdf_path))
        else:
            warnings.append("teks rusak (font PDF tanpa peta Unicode). Ganti PDF dari sumber lain, "
                            "atau pasang Tesseract lalu jalankan ulang dengan --force")

    # Kasus 2: scan lama (mis. JSTOR) dibaca sebagai gambar utuh per halaman
    # sehingga text layer OCR-nya terbuang. Kalau markdown jauh lebih pendek
    # dari teks yang ada di PDF, pakai teks mentah per halaman.
    elif raw_len and md_body_len(md) < FALLBACK_MIN_RATIO * raw_len:
        print(f"  [FALLBACK] markdown hanya {md_body_len(md)}/{raw_len} karakter "
              "-> pakai teks mentah per halaman")
        md = pages_to_md(pages_text)

    # Cek akhir: apa pun jalurnya, tandai kalau hasil masih meragukan.
    if raw_len and md_body_len(md) < FALLBACK_MIN_RATIO * raw_len:
        warnings.append(f"teks hasil hanya {md_body_len(md)}/{raw_len} karakter dari PDF")
    if garbled_ratio(md) > GARBLED_MAX_RATIO and not warnings:
        warnings.append(f"{garbled_ratio(md):.0%} karakter masih rusak")
    elif not scan_tanpa_ocr and letter_ratio(md) < MIN_LETTER_RATIO:
        warnings.append(f"teks tidak terbaca (hanya {letter_ratio(md):.0%} huruf Latin, font PDF tanpa "
                        "peta Unicode). Ganti PDF dari sumber lain atau OCR ulang")
        md = drop_garbage(md)
    else:
        # Font naskah sehat: sisa karakter rusak hanya dari teks di dalam
        # gambar atau tabel, jadi bagian itu saja yang dibuang.
        md = drop_garbage(md)

    # link gambar -> placeholder teks pendek (murah, tapi file-nya masih bisa dicari)
    def repl(m):
        fname = Path(m.group(1)).name
        return f"[Gambar: {src_folder.name}/images/{img_folder.name}/{fname}]"

    md = re.sub(r"!\[[^\]]*\]\(([^)]+)\)", repl, md)

    if not keep_refs:
        md = strip_references(md)

    md = re.sub(r"\n{3,}", "\n\n", md).strip()

    doi = find_doi(pdf_path)
    if doi == "-":  # paper scan: cari di teks hasil OCR
        m = DOI_RE.search(md[:5000])
        if m:
            doi = m.group(1).rstrip(".,;)")
    header = f"---\nsumber: {pdf_path.relative_to(BASE)}\ndoi: {doi}\n"
    for w in warnings:
        header += f"peringatan: {w}\n"
    header += "---\n\n"
    text_dir.mkdir(parents=True, exist_ok=True)
    (text_dir / f"{name}.md").write_text(header + md + "\n", encoding="utf-8")

    n_img = len(list(img_folder.glob("*.png")))
    if n_img == 0:
        img_folder.rmdir()
    for w in warnings:
        print(f"  [PERINGATAN] {w}")
    print(f"  ok: {name}.md ({n_img} gambar)")
    return warnings


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--only", nargs="+", help="hanya proses folder ini (mis. paperBAB2)")
    ap.add_argument("--force", action="store_true", help="proses ulang semua PDF")
    ap.add_argument("--keep-refs", action="store_true", help="jangan buang daftar pustaka")
    args = ap.parse_args()

    folders = source_folders(args.only)
    if not folders:
        print(f"Tidak ada folder berawalan '{SOURCE_PREFIX}' di {BASE}")
        return 0

    total = 0
    flagged: list[tuple[str, list[str]]] = []
    for folder in folders:
        pdfs = sorted(folder.rglob("*.pdf"))
        todo = [
            p for p in pdfs
            if args.force
            or not (PARSED_DIR / folder.name / "text" / f"{paper_name(p, folder)}.md").exists()
        ]
        print(f"[{folder.name}] {len(pdfs)} PDF, {len(todo)} baru")
        for p in todo:
            print(f"- {p.relative_to(folder)}")
            try:
                warns = process(p, folder, args.keep_refs)
                total += 1
                if warns:
                    flagged.append((f"{folder.name}/{p.relative_to(folder)}", warns))
            except Exception as e:
                print(f"  GAGAL: {e}")
                flagged.append((f"{folder.name}/{p.relative_to(folder)}", [f"gagal diproses: {e}"]))
    print(f"Selesai, {total} paper diproses")
    if flagged:
        print(f"\n!! {len(flagged)} paper perlu dicek manual:")
        for path, warns in flagged:
            for w in warns:
                print(f"   - {path}: {w}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
