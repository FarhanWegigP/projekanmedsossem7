# Catatan Metode Anotasi (3 LLM + Kappa)

Dicatat: 3 Desember 2026
Status: **belum diputuskan**, masih diskusi desain

## Pertanyaan awal

> Metode anotasinya gini kan? Tweet dilabeli 3 LLM, lalu dicek Cohen's kappa-nya. Kalau sudah lewat threshold, berarti LLM itu bisa dipakai sebagai anotator. Kita sudah punya referensinya belum? Kayaknya kita masih pakai satu AI sebagai anotator, belum 3. Referensinya juga belum dapat ya?

## Jawaban singkat

Arahnya sudah benar, tapi ada **dua hal yang perlu dibetulkan**.

### 1. Cohen's kappa cuma untuk 2 penilai

Kalau penilainya 3 LLM, pakai **Fleiss' kappa**. Rumusnya sudah ada di Bab 2 v7 (Fleiss, 1971). Cohen's kappa tetap terpakai nanti, waktu membandingkan label akhir LLM dengan label manusia, karena di situ penilainya cuma dua.

### 2. Kalau 3 LLM sepakat, belum tentu labelnya benar

Ini bagian paling penting. Tiga LLM bisa **sama-sama salah**, karena data latihnya mirip, apalagi di sarkasme bahasa Indonesia (Suhartono dkk. 2024 di Bab 2 sudah menunjukkan ini). Kalau yang dicek cuma kesepakatan antar-LLM, penguji gampang nanya: "Tahu dari mana labelnya benar?"

Jadi threshold-nya harus dipasang di **kesepakatan LLM dengan manusia**, bukan cuma antar-LLM. Törnberg (2024) dan Ziems dkk. (2024) yang sudah ada di Bab 2 juga bilang begitu: LLM harus divalidasi dengan label manusia.

## Alur yang disarankan

1. **Data emas (manusia).** Ambil sampel sekitar 200–300 tweet. Labeli oleh 2–3 orang tim pakai codebook yang sama. Hitung kappa antar-manusia, targetnya ≥ 0,61, yang oleh Landis dan Koch (1977) disebut "substansial". Label mayoritas manusia jadi data emas.
2. **Tiga LLM.** Sampel yang sama dilabeli 3 LLM secara zero-shot dengan temperature 0. Hitung Fleiss' kappa antar-LLM untuk melihat konsistensinya, lalu ambil label mayoritasnya.
3. **Validasi.** Bandingkan label mayoritas LLM dengan data emas pakai Cohen's kappa dan macro-F1 (rumus 2.26).
   - Kalau lolos threshold, 3 LLM ini dipakai untuk melabeli semua ~2.100 tweet.
   - Kalau tidak lolos, perbaiki prompt atau codebook, lalu uji lagi di sampel yang berbeda.
4. **Tweet yang hasilnya 1-1-1** (ketiga LLM beda semua) dicek manual oleh manusia.

## Kondisi draf sekarang (v7)

Bab 2 v7 masih menggambarkan **satu LLM**. Arahnya ke Llama 3.1 8B (dari Nasution dkk., 2025) yang dijalankan lokal dengan QLoRA, ditambah Fleiss' kappa untuk anotator manusia dan macro-F1. Belum ada penjelasan soal 3 LLM atau voting mayoritas.

## Referensi

### Sudah ada di folder `paper/` dan Daftar Pustaka

Ini sudah cukup untuk kappa dan validasi LLM dengan manusia:

- Fleiss (1971) dan McHugh (2012) untuk kappa
- Landis dan Koch (1977) untuk threshold
- Törnberg (2024), Ziems dkk. (2024), dan Gilardi dkk. (2023) untuk LLM sebagai anotator
- Nasution dkk. (2025) untuk LLM di tweet berbahasa Indonesia
- Opitz (2024) untuk macro-F1

### Belum ada: beberapa LLM dengan voting mayoritas

Kandidat dari pencarian web. Baru dilihat ringkasannya, belum dibaca full paper-nya, jadi angka di bawah perlu dicek dulu:

- [ ] **Pangakis dkk. (2023)**, *Automated Annotation with Generative AI Requires Validation*. Isinya: kinerja LLM sangat tergantung tugas, jadi harus divalidasi per tugas. Statusnya masih preprint arXiv. [arXiv 2306.00176](https://arxiv.org/abs/2306.00176)
- [ ] **Pangakis dan Wolken (2025)**, *Keeping Humans in the Loop: Human-Centered Automated Annotation with Generative AI*. Sudah terbit di ICWSM, jadi lebih aman dikutip. [AAAI ICWSM](https://ojs.aaai.org/index.php/ICWSM/article/view/35883)
- [ ] **arXiv 2307.12973.** Label gabungan beberapa LLM rata-rata sekitar 4,2 poin F1 lebih tinggi daripada satu LLM, tapi penulisnya juga bilang mayoritas tetap bisa salah. Cocok untuk menjelaskan kenapa tetap perlu data emas. [arXiv 2307.12973](https://arxiv.org/abs/2307.12973)
- [ ] **Labeling Free-text Data using Language Model Ensembles.** [arXiv 2501.08413](https://arxiv.org/pdf/2501.08413)

Kebanyakan masih preprint. Untuk skripsi, utamakan yang sudah terbit, lalu jadikan Törnberg dan Ziems sebagai rujukan utama.

## Catatan sampingan

- [ ] Paragraf latar belakang terakhir di v7 (sebelum rumusan masalah) **masih memuat kalimat "akun insider dan outsider"**, padahal di `catatanrevisi.md` tertulis sudah dihapus. Kalimat itu perlu dibuang juga.

## Langkah berikutnya

- [ ] Tentukan 3 LLM yang mau dipakai.
- [ ] Unduh PDF kandidat referensi ke `paper/`, lalu jalankan `./run_pipeline.sh`.
- [ ] Tulis paragraf metode anotasi 3 LLM untuk Bab 2 dan Bab 3.
