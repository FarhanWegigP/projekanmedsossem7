# Projek_AMEDSOS — Tools Parsing Paper

Kumpulan tools untuk mengubah PDF paper menjadi teks markdown yang lebih murah dibaca AI. Taruh PDF di folder `paper/` (atau folder lain berawalan `paper`), lalu jalankan pipeline.

## Untuk AI / asisten yang membaca folder ini

**Baca hasil parsing di `paper_parsed/`, jangan buka PDF aslinya secara langsung.**

- Teks paper ada di `paper_parsed/<nama-folder>/text/<nama-paper>.md`.
- Di bagian atas tiap file `.md` ada `sumber` (lokasi PDF asli) dan `doi`. Pakai DOI itu untuk sitasi, bukan link web. Kalau `doi: -`, DOI tidak ditemukan otomatis, jadi tanyakan atau cek manual, jangan mengarang.
- Gambar tidak disematkan di teks. Posisinya ditandai `[Gambar: paperBABx/images/<nama>/<file>.png]`. Caption asli paper tetap ada sebagai teks di dekat penanda itu. Buka file gambarnya hanya kalau isi gambar (grafik, diagram, arsitektur) memang dibutuhkan untuk menjawab.
- Daftar pustaka paper sudah dibuang untuk menghemat token. Kalau perlu, jalankan ulang dengan `--keep-refs`.
- Hasil parsing bisa kurang rapi untuk rumus dan tabel rumit, dan paper hasil scan (OCR) lebih rentan salah baca. Kalau ada angka atau rumus yang penting dan terlihat janggal, cek ke PDF aslinya untuk bagian itu saja.
- Jangan mengedit isi `paper_parsed/`. Folder itu dibuat ulang oleh script.
- Baca baris `peringatan:` di header. Paper hasil scan tanpa Tesseract tidak punya teks, jadi isinya dibaca dari gambar `halaman-*.png` di folder gambarnya. Paper dengan font rusak (mis. *The PageRank Citation Ranking*) perlu PDF pengganti.
- Penanda `<!-- teks mentah halaman N ... -->` berarti sebagian isi halaman itu (biasanya tabel besar) tidak tertangkap parser, sehingga teks mentah halaman tersebut ditambahkan di bawahnya.
- `[teks rusak dari gambar/tabel dibuang]` menandai teks di dalam gambar atau tabel yang fontnya tidak terbaca. Lihat gambarnya kalau isinya dibutuhkan.
- Daftar pustaka dibuang, tetapi lampiran (Appendix) sesudahnya tetap disimpan.

## Struktur

```
Final Project_2026Ganjil_2.docx   <- dokumen utama (Bab I-III), selalu edit file ini
FileProjek/                        <- proposal tugas + versi_lama/ (draf Bab 1-2 dan versi 21 Nov)
catatan/                           <- catatan revisi, rombak 3 LLM, rencana publikasi
paper/                             <- PDF referensi (nama file = judul paper)
paper_parsed/paper/                <- hasil parsing (dibuat otomatis, jangan diedit)
extract.py, check_duplicates.py,
docx_to_md.py, run_pipeline.*      <- tools parsing paper
data/                              <- pengumpulan data dan analisis (lihat data/PROSES_DATA_DAN_ANALISIS.md)
    raw/, processed/               <- data mentah (ber-ID asli, jangan dibagikan) dan hasil olahan
    anotasi/                       <- sampel 400 tweet, lembar anotasi A1-A3, hasil kappa
        kosong/                    <- lembar anotasi kosong
    llm/                           <- acuan korpus, peta ID samaran (rahasia), hasil label LLM
    bab3/                          <- prompt pelabelan, gambar Bab III, backup/ dan arsip/ dokumen
D:\projekanmedsossem7_anotasi_llm\  <- lembar Excel untuk LLM (di luar repo, per tahap dan model)
```

## Menambah paper baru

1. Taruh PDF di salah satu folder `paper*` (buat folder baru kalau perlu, misalnya `paperBAB3`).
2. Jalankan `python extract.py`. Hanya paper yang belum diproses yang dikerjakan.
3. Hasilnya muncul di `paper_parsed/<nama-folder>/`.

## Setup awal dan menjalankan orkestrator

Di macOS/Linux, jalankan sekali dari folder project:

```bash
./run_pipeline.sh --setup
```

Setelah itu cukup `./run_pipeline.sh`. Opsinya sama: `--force`, `--keep-refs`, `--only paperBAB2`, `--skip-duplicates`.

Di Windows PowerShell, jalankan sekali dari folder project:

```powershell
.\run_pipeline.ps1 -Setup
```

Perintah tersebut membuat virtual environment `.venv` dan memasang dependency
dari `requirements.txt`. Setelah setup selesai, jalankan ekstraksi dengan:

```powershell
.\run_pipeline.ps1
```

Opsi yang tersedia:

```powershell
.\run_pipeline.ps1 -Force                 # proses ulang semua PDF
.\run_pipeline.ps1 -KeepRefs              # pertahankan daftar pustaka
.\run_pipeline.ps1 -Only Paper            # hanya folder tertentu
.\run_pipeline.ps1 -SkipDuplicates        # lewati cek duplikasi
```

Jika PowerShell memblokir script, jalankan dengan:

```powershell
powershell -ExecutionPolicy Bypass -File .\run_pipeline.ps1 -Setup
```

Setup awal: `pip install -r requirements.txt`

## Opsi script

| Perintah | Fungsi |
|---|---|
| `python extract.py` | Proses PDF baru di semua folder `paper*` |
| `python extract.py --only paperBAB2` | Hanya folder tertentu |
| `python extract.py --force` | Proses ulang semua PDF |
| `python extract.py --keep-refs` | Pertahankan daftar pustaka |

## Konversi DOCX ke Markdown

```bash
python docx_to_md.py dokumen.docx folder_output/
```

Hasilnya `folder_output/<nama>.md` plus gambar di `folder_output/images/`.

## Mengecek duplikasi

Jalankan pemeriksa berikut dari folder project:

```bash
python check_duplicates.py
```

Script memeriksa PDF di semua folder yang namanya diawali `paper` berdasarkan
hash file, DOI, dan judul. Exit code `1` berarti ditemukan duplikat.

## Catatan

- OCR menyala otomatis per paper kalau >= 30% halamannya tidak punya teks (paper scan). Statusnya dicetak di log (`[OCR] menyala otomatis` atau `[OCR] tidak perlu`). Butuh Tesseract terpasang; kalau belum, script memberi peringatan. Ambang deteksi bisa diubah di `OCR_MIN_CHARS` dan `OCR_EMPTY_RATIO` di `extract.py`.
- DOI dari paper hasil OCR bisa salah baca, jadi cek ulang sebelum dipakai untuk sitasi.
- Scan lama (mis. dari JSTOR) kadang dibaca parser sebagai gambar utuh sehingga teksnya hilang. Kalau hasil markdown kurang dari 30% teks yang ada di PDF, script otomatis memakai teks mentah per halaman (`[FALLBACK]` di log, ditandai `<!-- halaman N -->` di file `.md`).
- PDF dengan font rusak menghasilkan karakter acak. Kalau lebih dari 5% karakter rusak, script meng-OCR ulang semua halaman bila Tesseract terpasang. Kalau belum, file `.md` diberi baris `peringatan:` di header.
- Di akhir proses, semua paper yang hasilnya masih meragukan didaftar di bawah `!! N paper perlu dicek manual`. Jangan pakai teks paper itu sebelum dicek.
- Nama file hasil dibuat dari nama PDF (spasi dan simbol jadi `_`). Kalau PDF ada di subfolder, nama subfolder ikut jadi awalan.
