# Catatan Rombak Metode Anotasi: 3 LLM + Voting Mayoritas

Dicatat: 5 Desember 2026
Status: **diterapkan ke dokumen** (Bab II dan Bab III, 5 Desember 2026). Backup: `backup - Final Project_2026Ganjil_2 (sebelum rombak 3 LLM).docx`.
Dokumen utama: `Final Project_2026Ganjil_2.docx`

## Keputusan

Pelabelan framing dan sentimen memakai **tiga LLM dari keluarga berbeda** dengan **voting mayoritas**, lalu label mayoritas LLM divalidasi terhadap label mayoritas tiga anotator manusia. Desain ini mengikuti Ibrahim dkk. (2026), yang sudah dibaca dari PDF-nya.

Ringkasan metode Ibrahim dkk. (2026) yang kita tiru:

| Aspek | Ibrahim dkk. (2026) | Penerapan di penelitian ini |
|---|---|---|
| Model | GPT-4o, Gemini-Pro, Claude-Opus | Claude Opus 5.5 + **GPT (versi ?)** + **Gemini (versi ?)** |
| Prompt | Prompt yang sama untuk ketiga model, berisi definisi kategori, tanpa contoh | Prompt Lampiran 1 dipakai sama persis untuk ketiga model |
| Konteks reply | Reply dilabeli bersama tweet yang dibalas | Sudah sama (tweet induk sebagai konteks) |
| Penggabungan | Mayoritas 3 LLM; kalau 1-1-1 (semua beda), tweet **dibuang** (1,1%) | Sama; jumlah tweet 1-1-1 dilaporkan |
| Validasi | 3 coder manusia, label mayoritas manusia sebagai pembanding | Sudah sama (3 peneliti, label mayoritas) |
| Ukuran | Antarmanusia α 0,79–0,92; manusia–LLM Fleiss' κ 0,86–0,89; antar-LLM α 0,61–0,80; akurasi dan macro-F1 | Antarmanusia Fleiss' κ; LLM mayoritas vs manusia mayoritas Cohen's κ ≥ 0,61 dan macro-F1; antar-LLM Fleiss' κ |

Catatan: Ibrahim memakai Krippendorff's α untuk antarmanusia dan antar-LLM. Kita tetap memakai Fleiss' κ karena rumusnya sudah ada di Bab II (persamaan 2.20–2.24), jadi tidak perlu menambah rumus baru.

## Yang masih harus diputuskan tim

- [x] Dua model lain: GPT + Gemini (keputusan user). [ ] Nama versi persis dan tanggal dicatat di `data/llm/log_pelabelan.csv` saat pelabelan.
- [x] Cara menjalankan: lewat aplikasi agentik masing-masing pengembang, bukan API (keputusan user). Nama aplikasi tidak ditulis di dokumen. Temperature tidak perlu: Claude Opus 5.5 memang tidak menerima parameter temperature, dan Ibrahim tidak menjadikannya syarat.
- [x] Uji konsistensi dua putaran tetap dipakai untuk setiap model pada data validasi, ditambah Fleiss' κ antar-LLM.

## Perubahan Bab I

Tidak ada. Bab I tidak menyebut model atau jumlah anotator (sudah dicek).

## Perubahan Bab II

> **Update 5 Desember 2026:** poin 1, 2, dan 4 sudah diterapkan ke dokumen (paragraf setelah Bermejo + 4 entri Daftar Pustaka, semua klaim dicek ke PDF di `paper/`). Pangakis & Wolken (poin 3) tidak dipakai. Catatan: file "Wisdom of Instruction-Tuned..." yang diunduh tim ternyata salinan PDF Ibrahim; sudah diganti dengan PDF Plaza-del-Arco asli dari ACL Anthology.

1. [x] **Paragraf baru di subbab LLM sebagai anotator (setelah paragraf Bermejo):** voting beberapa LLM.
   - Ibrahim dkk. (2026): tiga LLM (GPT-4o, Gemini-Pro, Claude-Opus), voting mayoritas, tweet tanpa mayoritas dibuang (1,1%), divalidasi tiga coder; kesepakatan manusia–LLM Fleiss' κ 0,86–0,89, akurasi 90,2–92,2%.
   - Plaza-del-Arco dkk. (2024): label gabungan beberapa LLM rata-rata 4,2 poin F1 lebih tinggi daripada rata-rata satu LLM.
2. [x] **Kalimat pembatas di paragraf yang sama:** voting tidak menjamin label benar. Khatiwada dkk. (2025) mendapati kappa antar-model besar mendekati nol pada kategori subjektif, sehingga label mayoritas tetap harus dibandingkan dengan label manusia.
3. [ ] (Opsional) Pangakis & Wolken (2025) untuk memperkuat alasan validasi manusia: sekitar sepertiga dari 27 tugas anotasi GPT-4 menyimpang jauh dari label manusia.
4. [x] Daftar Pustaka: tambah Ibrahim 2026, Plaza-del-Arco 2024, Khatiwada 2025, dan Pangakis & Wolken 2025 kalau dipakai.
5. Yang **tidak** berubah: Fleiss, Cohen/McHugh, Landis & Koch, Törnberg, macro-F1, Bermejo (tetap relevan untuk Claude).

## Perubahan Bab III

1. [x] **3.6.3 Pelabelan dengan LLM: ditulis ulang.**
   - Satu model menjadi tiga model dengan prompt yang sama; label akhir = voting mayoritas.
   - Tweet 1-1-1 dikeluarkan dari analisis dan jumlahnya dilaporkan.
   - Kesepakatan antar-LLM diukur dengan Fleiss' κ (persamaan 2.20–2.24).
   - Kalimat "model *proprietary* dapat berubah" berlaku untuk ketiga model; versi dan tanggal pelabelan dicatat untuk masing-masing.
   - Uji dua putaran: diputuskan (lihat di atas).
2. [x] **Paragraf syarat model:** "label LLM" menjadi "label mayoritas ketiga LLM". Ambang κ ≥ 0,61 terhadap label mayoritas manusia tetap, terpisah untuk framing dan sentimen. Kappa tiap model terhadap manusia juga dilaporkan supaya terlihat model mana yang paling lemah.
3. [x] **Gambar 3.3 (alur pelabelan):** tambah langkah "Labeli dengan tiga LLM → voting mayoritas → buang 1-1-1". Gambar dibuat ulang (SVG + PNG di `data/bab3/gambar/`).
4. [x] **3.6.1 Unit pelabelan:** ditambah angka 104 tweet tidak dapat dilabeli (2.664 dari 2.768 dapat dilabeli). Aturan tweet tanpa mayoritas LLM ditulis di 3.6.3, bukan 3.6.1.
8. [x] **3.6.4:** penulis tweet di luar komunitas mana pun (isolate) digabung ke kelompok lain-lain, sama dengan strata sampel di 3.6.2.
5. [x] **3.8 Perangkat Penelitian:** sebut ketiga model beserta versinya.
6. [x] **Lampiran 1:** judul dan pengantar menyebut prompt dipakai untuk ketiga model. Isi prompt tidak perlu berubah.
7. Yang **tidak** berubah: anotasi manual (3 peneliti, 400 tweet, 100 pengembangan + 300 validasi, Fleiss' κ ≥ 0,61), tweet induk sebagai konteks, codebook Tabel 3.3, analisis jaringan.

## Paper yang perlu diunduh ke `paper/`

| No | Paper | Status | Link |
|---|---|---|---|
| 1 | Ibrahim, Khan, Zaki & Rahwan (2026). *Analyzing Political Stances on Twitter/X in the Lead-up to the 2024 U.S. Election*. PoliticalNLP 2026, hlm. 58–63 | **Wajib** (dasar metode) | DOI: https://doi.org/10.63317/4u7ev5y7votg · PDF: https://aclanthology.org/2026.politicalnlp-1.6.pdf |
| 2 | Plaza-del-Arco, Nozza & Hovy (2024). *Wisdom of Instruction-Tuned Language Model Crowds. Exploring Model Label Variation*. NLPerspectives @ LREC-COLING 2024, hlm. 19–30 | **Wajib** | Tidak ada DOI. PDF: https://aclanthology.org/2024.nlperspectives-1.2.pdf |
| 3 | Khatiwada, Wang, Barner & Mauriello (2025). *Towards a Multi-modal Multi-Label Election-Context Repository for Classifying Misinformation*. ICWSM 2025 Workshop | Disarankan (pembatas) | DOI belum ditemukan. PDF: https://workshop-proceedings.icwsm.org/pdf/2025_26.pdf |
| 4 | Pangakis & Wolken (2025). *Keeping Humans in the Loop: Human-Centered Automated Annotation with Generative AI*. ICWSM 2025, hlm. 1471–1492 | Opsional | Halaman: https://ojs.aaai.org/index.php/ICWSM/article/view/35883 (DOI kemungkinan 10.1609/icwsm.v19i1.35883, cek di halaman itu) |

Setelah diunduh, PDF dibaca utuh untuk memverifikasi kutipan sebelum ditulis ke Bab II.

## Ditunda: rencana cadangan chi-square (dicatat 5 Desember 2026)

Uji coba dengan data palsu: chi-square unit akun × framing hanya 54% sel bernilai harapan ≥ 5 (syarat 80%). User memilih **uji likelihood ratio (G²)** sesuai saran McHugh (2013), tetapi keputusan ini **ditunda** sampai data asli ada. Kalau syaratnya ternyata terpenuhi, rencana cadangan tidak perlu ditulis.

Kalau syarat gagal pada data asli:
- [ ] Unduh Agresti (2013) *Categorical Data Analysis* ed. 3 ke `paper/` sebagai sumber rumus G².
- [ ] Cek apakah Agresti menilai G² lebih buruk daripada X² untuk sampel kecil. Kalau ya, pilih ulang: gabung kategori atau uji eksak.
- [ ] Tambah rumus G² ke Bab II dan kalimat cadangan ke Bab III 3.6.4.
