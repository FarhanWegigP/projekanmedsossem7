# Hasil Analisis — bahan Bab IV

Dibuat 5 Desember 2026 dari output di `data/processed/`, `data/anotasi/`, dan `data/llm/`. **Diperbarui 9 Desember 2026:** label LLM tahap 2 (korpus) dan tahap 3 (ulang validasi) diganti dengan hasil pelabelan ulang 9 Desember 2026 untuk ketiga model, dengan prompt final yang sama (v1). Semua angka di bagian 1 dan 3, serta kolom framing dan sentimen di bagian 2.2, sudah dihitung ulang dari label baru. Angka jaringan (bagian 0, 2.1, 2.3, dan 4) tidak berubah. Semua angka di bawah diambil langsung dari file tersebut; nama file sumbernya ditulis di setiap bagian. Nama akun ditampilkan atas keputusan tim (lihat Keputusan Terbuka no. 1).

Urutan mengikuti rumusan masalah. Fokus analisis adalah **jaringan, komunitas, dan framing**; sentimen hanya pelengkap yang dibaca bersama framing.

---

## 0. Gambaran data

Sumber: `processed/tweets.csv`, `processed/sebaran_harian.csv`, `processed/statistik_lapis.csv`

| Ukuran | Nilai |
|---|---|
| Tweet | 2.768 (100 tweet awal, 2.455 reply, 213 quote) |
| Akun penulis | 939 |
| Bahasa | Indonesia 2.191 (79,2%), Inggris 385 (13,9%), lainnya 192 |
| Tweet yang dapat dilabeli | 2.664 (104 hanya tautan/media/emoji) |
| Periode | 21 Okt – 3 Nov 2026; 99,1% tweet jatuh pada 21–27 Okt |
| Puncak | 24 Okt: 1.596 tweet (57,7%) dari 626 akun aktif |

Lapis jaringan:

| Lapis | Akun | Edge berarah | Interaksi | Self-loop dibuang |
|---|---|---|---|---|
| Gabungan | 1.655 | 4.164 | 5.562 | 287 |
| **Reply, quote, mention (utama)** | **952** | **2.645** | **3.920** | **281** |
| Retweet | 916 | 1.577 | 1.642 | 6 |

---

## 1. Validitas label (dilaporkan sebelum RM2)

### 1.1 Label manusia
Sumber: `anotasi/kappa_manusia.csv`

| Dimensi | Fleiss' κ (400 tweet) | Pengembangan (100) | Validasi (300) | Cohen A1–A2 | A1–A3 | A2–A3 |
|---|---|---|---|---|---|---|
| Framing | **0,854** | 0,842 | 0,857 | 0,789 | 0,932 | 0,842 |
| Sentimen | **0,793** | 0,712 | 0,819 | 0,705 | 0,922 | 0,751 |

Kedua dimensi memenuhi syarat κ ≥ 0,61. Ada satu tweet (S287, data validasi) tanpa mayoritas framing: lainnya / penggunaan_ai / fungsi_produk. Tweet ini belum didiskusikan (lihat Keputusan Terbuka no. 4); saat ini ia dikeluarkan dari evaluasi framing.

### 1.2 Tahap 1: pengembangan prompt (100 tweet)
Sumber: `llm/evaluasi_pengembangan.csv` dan arsip evaluasi v0

| Prompt | κ framing (mayoritas LLM) | κ sentimen (mayoritas LLM) |
|---|---|---|
| v0 (awal, Lampiran 1) | 0,735 | 0,637 |
| v1 (final) | 0,809 | 0,617 |

Kesalahan sistematis pada v0 yang diperbaiki di v1:
- fungsi_produk sering terlewat (manusia 17, LLM 8);
- positif sering terlewat (manusia 14, LLM 6);
- bantahan dilabeli negatif.

Per model pada v1:

| Model | κ framing | κ sentimen |
|---|---|---|
| Claude | 0,823 | 0,690 |
| GPT | 0,621 | 0,451 |
| Gemini | 0,786 | 0,601 |

### 1.3 Tahap 2: seluruh tweet, dievaluasi pada 300 tweet validasi
Sumber: `processed/evaluasi_llm.csv`

| Pembanding | κ framing | macro-F1 framing | κ sentimen | macro-F1 sentimen |
|---|---|---|---|---|
| Claude | 0,754 | 0,801 | 0,651 | 0,748 |
| GPT | 0,758 | 0,802 | 0,664 | 0,762 |
| Gemini | 0,737 | 0,795 | 0,638 | 0,746 |
| **Mayoritas 3 LLM** | **0,776** | **0,819** | **0,669** | **0,760** |
| Fleiss' κ antar-3 LLM | 0,862 | – | 0,864 | – |

- **Syarat Bab III terpenuhi** untuk framing dan sentimen (κ mayoritas ≥ 0,61).
- Dikeluarkan dari evaluasi:
  - framing: 3 tweet 1-1-1 dan 1 tweet tanpa label manusia (n = 296);
  - sentimen: 2 tweet 1-1-1 (n = 298).
- Label mayoritas sedikit lebih baik daripada model terbaik mana pun (framing 0,776 vs GPT 0,758; sentimen 0,669 vs GPT 0,664).
- Ketiga model kini setara terhadap label manusia (selisih κ antarmodel ≤ 0,03), dan kesepakatan antar-LLM tinggi (Fleiss' κ ≈ 0,86).

Per bahasa (pelengkap, bukan syarat):

| Bahasa | n | κ framing mayoritas | κ sentimen mayoritas |
|---|---|---|---|
| Indonesia | 238 / 239 | 0,807 | 0,663 |
| Inggris | 46 / 47 | **0,588** | 0,723 |

Framing pada tweet berbahasa Inggris masih di bawah 0,61, dan ini perlu masuk ke keterbatasan. Bab III sudah menyatakan per-bahasa hanya pelengkap.

### 1.4 Tahap 3: konsistensi (300 tweet dilabeli ulang di percakapan baru)
Sumber: `processed/evaluasi_llm_konsistensi.csv`

| Model | % sama framing | κ framing | % sama sentimen | κ sentimen |
|---|---|---|---|---|
| Claude | 87,0 | 0,837 | 89,7 | 0,828 |
| GPT | 86,7 | 0,833 | 90,0 | 0,833 |
| Gemini | 84,3 | 0,803 | 87,3 | 0,790 |

Ketiga model konsisten antarputaran (κ 0,79–0,84 untuk kedua dimensi). Tidak ada lagi model yang jauh lebih lemah daripada model lain.

### 1.5 Voting seluruh korpus
Sumber: `processed/voting_ringkasan.csv`, hasil di `anotasi/label_final.csv`

| Dimensi | Tweet | 3 model sepakat | 2 model sepakat | 1-1-1 (dibuang) |
|---|---|---|---|---|
| Framing | 2.664 | 2.232 (83,8%) | 413 (15,5%) | **19 (0,7%)** |
| Sentimen | 2.664 | 2.330 (87,5%) | 329 (12,3%) | **5 (0,2%)** |

Tweet yang dianalisis: **2.645 untuk framing** dan **2.659 untuk sentimen**.

---

## 2. RM1: Komunitas dan akun penghubung

### 2.1 Kualitas pembagian komunitas
Sumber: `statistik_lapis.csv`, `baseline_acak_*.csv`, `stabilitas_*.csv`

| Ukuran | Nilai |
|---|---|
| Modularitas Leiden (berbobot) | **0,560**. Di atas ambang penerimaan 0,4, di bawah 0,6 (belum "benar-benar terpisah") |
| Komunitas | 17, terdiri atas 12 komunitas ≥ 10 akun (938 akun, 98,5%) dan 5 komunitas kecil berisi 2–4 akun |
| Modularitas tanpa bobot (untuk uji z) | 0,5225 |
| Jaringan acak, configuration model (20 jaringan) | rata-rata 0,4737, sd 0,0036, rentang 0,4662–0,4787 |
| **Skor z** | **13,66**. Modularitas asli jauh di atas semua jaringan acak |
| NMI Leiden seed 42 vs 10 seed lain | 0,851–0,941 |
| NMI Leiden vs Louvain | 0,844 |
| Jumlah komunitas ≥ 10 di semua pembagian | 12–14 |

Kesimpulan: struktur komunitasnya nyata dan bukan kebetulan (z = 13,66), serta stabil lintas seed dan algoritma (NMI ≥ 0,84). Pemisahannya sedang, tidak tajam (Q < 0,6).

Lapis pembanding:
- lapis gabungan: Q = 0,539, z = 4,80;
- lapis retweet: Q = 0,552, z = **−6,40**. Modularitas retweet tidak lebih tinggi daripada jaringan acak.

### 2.2 Profil 12 komunitas
Sumber: `komunitas_*.csv`, `node_metrik_*.csv`, label_final

E-I index: −1 berarti tertutup, +1 berarti terbuka. Framing menonjol = sel χ² positif terbesar pada uji tweet (lihat 3.3).

| K | Akun | E-I | Akun pusat (PageRank) | Isi tweet akun pusat | Framing menonjol | Sentimen menonjol |
|---|---|---|---|---|---|---|
| 1 | 198 | 0,01 | **@raymondchins**, @aptabeenhere, @BukanYahya | Thread rilis Bridgeplay; @aptabeenhere: "ini bukan contribute… lu ganti namanya" (1.019♥) | reputasi_tokoh, etika_kredit | negatif |
| 2 | 112 | 0,06 | **@overclocked_cat**, @SifNoiraeth, @lynxluna | "Sekelas Raymond Chin loh…" soal influencer meremehkan compsci (1.345♥) | **reputasi_tokoh** | negatif |
| 3 | 85 | 0,03 | **@orpheuskaze**, @bukanpamanmu, @AAidityas | "Bahkan sekelas Raymon Chin overclaim", "Sering bersuara soal anti korupsi…" | **reputasi_tokoh**, lainnya | – |
| 4 | 83 | 0,21 | **@depapp**, @ainunnajib, @grok | "oh jadi ini tekbro yang lagi rame-rame itu?" (1.825♥); @ainunnajib: "gak ada masalah license" | lainnya | netral |
| 5 | 76 | −0,10 | **@txtpersahaman** | Thread ringkasan "raymond chin lagi panen hujatan…" (658♥) | reputasi_tokoh, legalitas_lisensi | – |
| 6 | 69 | 0,24 | **@Silberschatzz**, @ezash | "blunder maksimum… timpa brutal dan overclaiming" (700♥); @ezash: analogi kasus (2.138♥) | tidak ada yang menonjol (mendekati sebaran keseluruhan; sel terbesar penggunaan_ai +4,3) | – |
| 7 | 65 | 0,17 | **@junwatu** | "terancamnya fondasional ekosistem perkembangan Wine… Without CodeWeavers" (1.066♥) | **fungsi_produk** | – |
| 8 | 56 | 0,06 | **@rwp1byte**, @hamardikan | Klarifikasi "That guy isn't me, we just happened to have the same name" | **lainnya** | netral |
| 9 | 55 | 0,35 | **@gibranfahrel** | "kalo emg gamau ada project yg on top of it kenapa mereka open source?" (56 tweet, 33 legalitas) | **legalitas_lisensi** | netral |
| 10 | 55 | 0,28 | **@turfaul** | "Tldr keributan…", "I don't think there's a big ethical issue here" | etika_kredit, legalitas_lisensi | **positif** |
| 11 | 53 | 0,31 | **@MorphoMenelausX** | "KALAU GA MAU DI FORK YA JANGAN GPL 3" (17 dari 23 tweet legalitas) | **legalitas_lisensi** | – |
| 12 | 31 | 0,00 | **@gading_coder**, @levifikri | "dia bukan ngefork btw… clone -> bikin repo baru" | etika_kredit, penggunaan_ai | – |

**Temuan kunci RM1:**
- Komunitas terbentuk di sekitar satu akun yang tweet atau thread-nya ramai ditanggapi. Setiap komunitas pada dasarnya adalah percakapan di bawah satu akun pusat.
- Komunitas yang menonjolkan legalitas lisensi (K9, K11, sebagian K10) berbeda dari komunitas yang menonjolkan etika dan reputasi (K1, K2, K3). Perbedaannya ada pada aspek yang dibahas, karena setiap komunitas tetap memuat pihak yang saling berlawanan (lihat koreksi di 3.4).
- E-I index semua komunitas besar berkisar −0,10 sampai +0,35, mendekati 0. Komunitasnya tidak tertutup: anggota hampir sama sering berinteraksi ke luar seperti ke dalam. Ini konsisten dengan Q yang sedang.
- Satu-satunya komunitas besar dengan E-I negatif adalah K5 (−0,10).

### 2.3 Akun penghubung
Sumber: `akun_penghubung_*.csv`

Semua 10 akun dengan betweenness tertinggi terhubung langsung ke ≥ 9 komunitas besar lain, sehingga semuanya memenuhi definisi akun penghubung di Bab III.

| # | Akun | Followers | Betweenness | Komunitas | Komunitas besar lain yang terhubung |
|---|---|---|---|---|---|
| 1 | @raymondchins | 75.016 | **0,417** | 1 | 11 (semua) |
| 2 | @overclocked_cat | 473 | 0,161 | 2 | 11 |
| 3 | @orpheuskaze | 22.288 | 0,094 | 3 | 11 |
| 4 | @txtpersahaman | 10.825 | 0,094 | 5 | 10 |
| 5 | @turfaul | 1.044 | 0,070 | 10 | 10 |
| 6 | @junwatu | 5.153 | 0,062 | 7 | 11 |
| 7 | @gibranfahrel | 661 | 0,061 | 9 | 9 |
| 8 | @depapp | 2.549 | 0,057 | 4 | 10 |
| 9 | @__gimmelatte | 4 | 0,047 | 7 | 9 |
| 10 | @aptabeenhere | 2.006 | 0,044 | 1 | 9 |

Catatan tafsir:
- Akun penghubung ini sebagian besar adalah **akun pusat komunitasnya sendiri** (8 dari 10), seperti yang sudah diantisipasi Bab III.
- Pembeda yang berguna adalah jumlah komunitas yang terhubung: hampir semuanya terhubung ke 9–11 komunitas. Dengan kata lain, hampir tidak ada akun yang "hanya menjembatani dua komunitas".
- @raymondchins menjadi jembatan utama walaupun hanya menulis 1 tweet di korpus (out-degree 0). Posisinya murni sebagai sasaran yang ditanggapi dari semua komunitas.
- @__gimmelatte (4 followers) dan @overclocked_cat (473 followers) menunjukkan bahwa posisi penghubung tidak ditentukan jumlah followers.

---

## 3. RM2: Framing, sentimen, dan perbedaan antarkomunitas

### 3.1 Framing yang paling banyak dibicarakan (n = 2.645)

| Framing | Tweet | % |
|---|---|---|
| **etika_kredit** | **695** | **26,3** |
| lainnya | 685 | 25,9 |
| reputasi_tokoh | 380 | 14,4 |
| legalitas_lisensi | 363 | 13,7 |
| fungsi_produk | 357 | 13,5 |
| penggunaan_ai | 165 | 6,2 |

- **Etika pemberian kredit adalah framing terbesar**, sedikit di atas kategori "lainnya" (yang bukan frame).
- Penggunaan AI, yang termasuk tuduhan awal maintainer, justru paling jarang dibahas (6,2%).

### 3.2 Kecenderungan sentimen per framing (n = 2.641 dengan kedua label)

Sentimen keseluruhan (n = 2.659): negatif 45,8%, netral 44,3%, positif 9,9%.

| Framing | Negatif | Netral | Positif |
|---|---|---|---|
| reputasi_tokoh | **80,5** | 14,5 | 5,0 |
| penggunaan_ai | **70,9** | 24,2 | 4,8 |
| etika_kredit | **63,4** | 28,1 | 8,5 |
| fungsi_produk | 24,4 | **63,5** | 12,1 |
| lainnya | 26,3 | **67,7** | 6,0 |
| legalitas_lisensi | 22,9 | 51,9 | **25,1** |

Tiga framing yang menyerang (reputasi, AI, etika) negatif sekitar 63–81%. Legalitas lisensi adalah satu-satunya framing dengan porsi positif yang berarti (25,1%), karena framing ini dipakai untuk membela fork ("GPL-3.0 membolehkan").

### 3.3 Komunitas × framing (unit tweet)
Sumber: `chisquare_tweet_framing_*.csv`

Persentase baris (n per komunitas di kolom terakhir):

| K | etika | fungsi | lainnya | legalitas | AI | reputasi | n |
|---|---|---|---|---|---|---|---|
| 1 | 32,5 | 14,2 | 22,8 | 3,8 | 6,7 | 20,0 | 416 |
| 2 | 32,2 | 6,6 | 22,0 | 4,4 | 9,7 | 25,1 | 227 |
| 3 | 25,4 | 6,0 | 34,1 | 3,4 | 3,9 | 27,2 | 232 |
| 4 | 19,9 | 15,3 | 36,7 | 7,7 | 9,2 | 11,2 | 196 |
| 5 | 12,4 | 10,7 | 17,2 | 26,0 | 4,1 | 29,6 | 169 |
| 6 | 28,4 | 12,6 | 26,3 | 12,1 | 10,0 | 10,5 | 190 |
| 7 | 20,2 | 30,5 | 27,2 | 3,3 | 6,6 | 12,2 | 213 |
| 8 | 17,4 | 6,0 | 53,0 | 11,4 | 2,7 | 9,4 | 149 |
| 9 | 20,7 | 14,4 | 22,5 | 33,3 | 2,5 | 6,7 | 285 |
| 10 | 34,6 | 15,4 | 18,8 | 18,3 | 7,2 | 5,8 | 208 |
| 11 | 28,2 | 16,5 | 13,7 | 33,7 | 3,9 | 3,9 | 255 |
| 12 | 43,2 | 1,4 | 33,8 | 5,4 | 12,2 | 4,1 | 74 |
| lain-lain | 32,3 | 22,6 | 32,3 | 0,0 | 9,7 | 3,2 | 31 |

Nilai χ² per sel bertanda. Tanda + berarti teramati lebih banyak daripada harapan, tanda − berarti lebih sedikit. Cara baca ini mengikuti McHugh (2013).

| K | etika | fungsi | lainnya | legalitas | AI | reputasi |
|---|---|---|---|---|---|---|
| 1 | +6,0 | +0,1 | −1,5 | **−29,6** | +0,2 | +9,0 |
| 2 | +3,0 | −8,0 | −1,3 | −14,4 | +4,3 | **+18,2** |
| 3 | −0,1 | −9,6 | +6,0 | −17,8 | −2,1 | **+26,4** |
| 4 | −3,0 | +0,5 | +8,9 | −5,3 | +2,7 | −1,3 |
| 5 | −12,3 | −1,0 | −5,0 | +18,7 | −1,2 | **+27,2** |
| 6 | +0,3 | −0,1 | 0,0 | −0,4 | +4,3 | −2,0 |
| 7 | −3,0 | **+45,7** | +0,1 | −16,9 | 0,0 | −0,7 |
| 8 | −4,4 | −6,1 | **+42,3** | −0,6 | −3,0 | −2,6 |
| 9 | −3,4 | +0,2 | −1,3 | **+79,9** | −6,5 | −11,8 |
| 10 | +5,5 | +0,5 | −4,1 | +3,1 | +0,3 | −10,7 |
| 11 | +0,4 | +1,7 | −14,6 | **+74,3** | −2,2 | −19,4 |
| 12 | +8,1 | −8,1 | +1,8 | −3,7 | +4,2 | −5,5 |
| lain-lain | +0,4 | +1,9 | +0,5 | −4,3 | +0,6 | −2,7 |

**Uji:**

| Unit | n | χ² | df | p | Cramér's V | Sel harapan ≥ 5 | Harapan min | Syarat |
|---|---|---|---|---|---|---|---|---|
| Tweet | 2.645 | 658,88 | 60 | 1,1 × 10⁻¹⁰¹ | **0,223** | 93,6% | 1,93 | **terpenuhi** |
| Akun | 796 (119 akun seri dibuang) | 251,70 | 60 | 2,5 × 10⁻²⁵ | 0,251 | **64,1%** | 1,70 | **tidak terpenuhi** |
| Akun, rasio kemiripan G² | 796 | 238,28 | 60 | 4,3 × 10⁻²³ | (0,245) | – | – | – |

**Temuan kunci RM2 (framing):**
- Distribusi framing berbeda antarkomunitas (signifikan pada kedua unit), dengan kekuatan hubungan lemah–sedang (V ≈ 0,22–0,25).
- Polanya jelas:
  - **legalitas_lisensi terkumpul di K9 dan K11** (sekitar 33–34% tweetnya, dibanding 13,7% keseluruhan), sementara K1 (thread Raymond Chin) justru sangat kekurangan framing legalitas;
  - **reputasi_tokoh terkumpul di K5, K3, dan K2**;
  - **fungsi_produk di K7** (thread @junwatu soal dampak ke CrossOver dan Wine);
  - **lainnya di K8** (klarifikasi salah orang).
- Komunitas-komunitas tersebut berbeda bukan hanya dalam siapa yang mereka tanggapi, tetapi juga dalam aspek polemik yang mereka angkat.

### 3.4 Komunitas × sentimen (pelengkap)
Sumber: `chisquare_tweet_sentimen_*.csv`

| K | Negatif | Netral | Positif | n |
|---|---|---|---|---|
| 1 | 56,4 | 35,3 | 8,4 | 417 |
| 2 | 62,3 | 32,9 | 4,8 | 231 |
| 3 | 48,1 | 44,2 | 7,7 | 233 |
| 4 | 34,8 | 56,1 | 9,1 | 198 |
| 5 | 54,8 | 34,5 | 10,7 | 168 |
| 6 | 55,2 | 33,9 | 10,9 | 192 |
| 7 | 38,3 | 52,3 | 9,3 | 214 |
| 8 | 33,8 | 54,7 | 11,5 | 148 |
| 9 | 30,8 | 60,1 | 9,1 | 286 |
| 10 | 31,6 | 52,2 | 16,3 | 209 |
| 11 | 51,6 | 38,4 | 10,1 | 258 |
| 12 | 45,9 | 43,2 | 10,8 | 74 |
| lain-lain | 25,8 | 41,9 | 32,3 | 31 |

| Unit | n | χ² | df | p | V | Sel harapan ≥ 5 | Syarat |
|---|---|---|---|---|---|---|---|
| Tweet | 2.659 | 161,89 | 24 | 2,0 × 10⁻²² | **0,174** | 97,4% | terpenuhi |
| Akun | 840 (77 seri dibuang) | 81,24 | 24 | 3,9 × 10⁻⁸ | 0,220 | **71,8%** | **tidak terpenuhi** |
| Akun, G² | 840 | 71,95 | 24 | 1,1 × 10⁻⁶ | (0,207) | – | – |

Sel χ² terbesar:
- negatif lebih banyak di K2 (+13,7) dan K1 (+10,0);
- netral lebih banyak di K9 (+16,2) dan K4 (+6,2);
- positif lebih banyak di K10 (+8,7) dan lain-lain (+15,8, tetapi n hanya 31).

**Bacaan bersama framing**, sesuai Bab III 3.6.1:
- K11 bersentimen negatif (51,6%) walaupun framing yang menonjol adalah legalitas lisensi.
- **Pembacaan sampel (diambil ulang 9 Des dari label baru):** 12 tweet negatif K11 diambil acak (seed 42) dari 133 tweet negatif K11.
  - 6 tweet mengecam Raymond Chin atau tindakannya (cloning bukan fork, "timpa", memotong pendapatan maintainer, "slop fork").
  - 4 tweet mengecam sesama peserta percakapan: 2 menyerang pengkritik dari sisi etika ("menghujat cuma karena ethics", "etis ga etis lu ga ada landasannya") dan 2 menyerang pembela Raymond Chin yang beralasan lisensi ("masalahnya bukan license", ejekan kepada pendukungnya).
  - 2 tweet tidak memiliki sasaran yang jelas.
  - Kesimpulan: komunitas adalah tempat perdebatan, bukan kubu yang satu suara. Ini sama dengan kesimpulan pembacaan 5 Des (label lama), tetapi rinciannya diperbarui: kecaman ke sesama peserta datang dari kedua pihak, bukan hanya ke pihak yang dianggap tidak paham lisensi.
- **Cek klaim legalitas positif (9 Des, label baru):** dari 20 tweet acak (seed 42) di antara 91 tweet legalitas_lisensi + positif, 13 membela fork secara eksplisit dengan alasan GPL/lisensi/legalitas, 5 membela fork dengan alasan kebiasaan open source (fork itu wajar, contoh LibreOffice/MariaDB), dan 2 tidak membela fork. Klaim Bab IV "sebagian besar ... membela fork dengan alasan GPL-3.0" tetap tepat.

---

## 4. RM3: Struktur jaringan dan akun berpengaruh

### 4.1 Ukuran global (lapis utama)
Sumber: `statistik_lapis.csv`

| Ukuran | Utama | Gabungan | Retweet |
|---|---|---|---|
| Density (berarah) | 0,0029 | 0,0015 | 0,0019 |
| Clustering global | 0,045 | 0,028 | 0,007 |
| Rata-rata clustering lokal | 0,331 | 0,220 | 0,015 |
| Rata-rata panjang lintasan | 3,26 | 3,34 | 3,71 |
| Diameter | 9 | 8 | 8 |
| Komponen lemah | 5 | 7 | 15 |
| Giant component | 942 (98,9%) | 1.623 (98,1%) | 864 (94,3%) |
| Sentralisasi degree | **0,324** | 0,206 | 0,168 |
| Sentralisasi in / out | 0,325 / 0,053 | 0,207 / 0,031 | 0,168 / 0,021 |
| Modularitas | 0,560 | 0,539 | 0,552 |
| Isolate (proporsi) | 16 (0,017) | 8 (0,005) | 722 (0,441) |
| **Tipe Himelboim** | **clustered (communities)** | clustered | fragmented (brand) |

Klasifikasi lapis utama menurut acuan Bab III:

| Ukuran | Nilai | Acuan | Kategori |
|---|---|---|---|
| Sentralisasi | 0,324 | 0,59 | rendah |
| Density | 0,0029 | 0,12 | rendah (dibaca hati-hati) |
| Modularitas | 0,560 | 0,29 | tinggi |
| Isolate | 0,017 | 0,19 | rendah |

Hasilnya adalah tipe **clustered (communities)**.

Tafsiran:
- Percakapan hampir seluruhnya tersambung (98,9% di giant component) dan jaraknya pendek (rata-rata 3,26 langkah).
- Percakapan itu terbagi ke dalam beberapa kelompok, dan tidak berpusat pada satu akun walaupun @raymondchins menerima 312 tanggapan.
- Sentralisasi in (0,325) jauh lebih besar daripada out (0,053), artinya ketimpangannya ada di sisi akun yang *ditanggapi*.

Klasifikasi lapis retweet sebagai fragmented hanya karena 44% akunnya isolate menurut definisi isolate yang sama. Lapis ini sebaiknya tidak ditafsirkan jauh, cukup sebagai pembanding.

### 4.2 Akun berpengaruh menurut posisi
Sumber: `node_metrik_*.csv`

| # | Akun | Followers | K | In-degree | Strength masuk | Out-degree | PageRank | Betweenness | Jangkauan IC (WC) | RT masuk |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | @raymondchins | 75.016 | 1 | **312** | **494** | 0 | **0,0742** | **0,417** | **273,9** | 35 |
| 2 | @overclocked_cat | 473 | 2 | 152 | 206 | 5 | 0,0457 | 0,161 | 151,9 | 137 |
| 3 | @turfaul | 1.044 | 10 | 69 | 132 | 40 | 0,0316 | 0,070 | 73,9 | 27 |
| 4 | @gibranfahrel | 661 | 9 | 74 | 168 | 28 | 0,0244 | 0,061 | 60,8 | 0 |
| 5 | @depapp | 2.549 | 4 | 63 | 78 | 7 | 0,0203 | 0,057 | 63,6 | 102 |
| 6 | @orpheuskaze | 22.288 | 3 | 81 | 103 | 30 | 0,0200 | 0,094 | 76,9 | 51 |
| 7 | @txtpersahaman | 10.825 | 5 | 84 | 136 | 2 | 0,0194 | 0,094 | 65,7 | 53 |
| 8 | @junwatu | 5.153 | 7 | 73 | 98 | 13 | 0,0180 | 0,062 | 69,6 | 102 |
| 9 | @MorphoMenelausX | 9.304 | 11 | 61 | 126 | 12 | 0,0177 | 0,043 | 48,0 | 3 |
| 10 | @SifNoiraeth | 6 | 2 | 38 | 47 | 12 | 0,0164 | 0,036 | 57,5 | 17 |

Top-10 per ukuran:
- **In-degree:** raymondchins, overclocked_cat, txtpersahaman, orpheuskaze, gibranfahrel, junwatu, turfaul, depapp, aptabeenhere, MorphoMenelausX
- **Strength masuk:** raymondchins, overclocked_cat, gibranfahrel, txtpersahaman, turfaul, MorphoMenelausX, orpheuskaze, junwatu, depapp, ainunnajib
- **PageRank:** raymondchins, overclocked_cat, turfaul, gibranfahrel, depapp, orpheuskaze, txtpersahaman, junwatu, MorphoMenelausX, SifNoiraeth
- **Retweet masuk (pembanding):** ezash (155), overclocked_cat (137), aptabeenhere (127), depapp (102), junwatu (102), hamardikan, Silberschatzz, txtpersahaman, orpheuskaze, angganion

### 4.3 Posisi vs jangkauan penyebaran (Independent Cascade, 10.000 simulasi)
Sumber: `pengaruh_top10_*.csv`

Isi tabel: jumlah akun yang juga masuk top-10 jangkauan, dengan rata-rata jangkauan top-10 dalam kurung.

| Ukuran posisi | p = 1% | p = 10% | Weighted cascade |
|---|---|---|---|
| (top-10 jangkauan sendiri) | 10 (2,07) | 10 (23,53) | 10 (96,70) |
| In-degree | **10** (2,07) | 9 (22,81) | 8 (93,06) |
| Strength masuk | 9 (2,07) | **10** (23,53) | 8 (92,33) |
| PageRank | 9 (2,05) | 9 (22,97) | **9** (94,19) |
| Betweenness | 9 (2,03) | 8 (21,97) | 8 (89,50) |

Lapis utama vs retweet (irisan top-10):
- in-degree: 6
- strength: 5
- PageRank: 5

**Temuan kunci RM3:**
- Pada kasus ini, ukuran posisi dan jangkauan penyebaran hampir sepenuhnya sejalan: irisan 8–10 dari 10, dan selisih rata-rata jangkauannya kecil. Akun yang banyak ditanggapi juga yang paling luas jangkauannya.
- @raymondchins unggul di semua ukuran. Pada weighted cascade, jangkauannya ~274 akun (≈ 29% lapis utama), hampir dua kali akun kedua.
- Akun kedua, **@overclocked_cat, hanya punya 473 followers**. Pengaruh di jaringan percakapan ini tidak sama dengan jumlah followers: @ainunnajib (157 rb followers) dan @ezash (293 rb) tidak masuk top-10 PageRank.
- Akun yang banyak ditanggapi tidak selalu banyak di-retweet. Irisannya hanya 5–6 dari 10.
  - @gibranfahrel (top-4 PageRank) tidak pernah di-retweet.
  - @ezash adalah akun paling banyak di-retweet (analogi 2.138♥) tetapi tidak termasuk top-10 posisi.
  - Polanya: ada akun yang memicu perdebatan dan ada akun yang kontennya disebarkan ulang.
- @grok masuk akun pusat K4 (in-degree 36), karena pengguna men-tag Grok untuk meminta penjelasan. Ini bisa disebut sebagai catatan kecil.

---

## 5. Gambar jaringan

- File: `grapha with label.png` (ada salah ketik "grapha") dan `graph.png`.
- Rekomendasi: pakai **`graph.png` (tanpa label)**. Label di versi berlabel masih berupa kode hash dan terlalu kecil untuk dibaca saat dicetak.
  - Nama akun pusat cukup disebut di keterangan gambar atau di teks.
  - Alternatifnya, saya bisa membuatkan file node baru dengan label username yang hanya muncul pada sekitar 12 akun pusat untuk diimpor ulang ke Gephi.
- Legenda yang perlu ditulis:
  - warna = komunitas Leiden;
  - ukuran node = PageRank (atau in-degree, sesuai pengaturan Gephi yang dipakai; perlu konfirmasi);
  - edge = reply, quote, atau mention berarah;
  - layout = ForceAtlas2.
- Pemetaan warna ke nomor komunitas belum saya ketahui dari gambar. Ambil dari panel Partition di Gephi, atau sebutkan warnanya ke saya.

---

## 6. Keputusan terbuka sebelum menulis

1. **Nama akun di laporan.** Bab III 3.3 saat ini menyatakan identitas dianonimkan dan hanya @raymondchins yang dikecualikan. Kalau nama akun lain ditampilkan, kalimat di Bab III 3.3 harus diubah. Pilihannya:
   - (a) tampilkan semua username;
   - (b) tampilkan username hanya untuk akun berpengaruh/penghubung, akun lain tetap anonim;
   - (c) tetap anonim dan sebut akun dengan perannya (mis. "akun pusat K9").

   Usul saya (b). Peta hash → username dibuat dari data mentah dan tidak disimpan di repo.
2. **Uji unit akun gagal syarat frekuensi harapan** (64,1% dan 71,8% < 80%). Bab III belum menyebut apa yang dilakukan dalam kasus ini.
   - McHugh (2013) menyarankan **maximum likelihood ratio chi-square** untuk data yang tidak memenuhi syarat ini. Hasilnya sudah dihitung di atas dan kesimpulannya sama (p < 0,001).
   - Perlu ditambahkan satu kalimat di Bab III 3.6.4. Kalau rumus G² mau ditulis di Bab II, sumbernya belum ada (McHugh tidak memberi rumus). Cukup menyebut uji tanpa rumus, atau cari Agresti.
3. **Batas "sel χ² besar".** McHugh membaca sel dengan χ² terbesar beserta tandanya, tetapi tidak memberi angka batas. Di Bab IV, sel cukup dibahas sebagai "yang terbesar" tanpa klaim batas signifikansi per sel.
4. **Tweet S287** (validasi, framing 1-1-1 di antara anotator manusia) perlu didiskusikan tim sesuai Bab III 3.6.2. Dampaknya ke κ sangat kecil (1 dari 300 tweet).
5. **Versi model (diputuskan):** Claude Opus 5.5, GPT 6 Luna, Gemini 4 Hydrogen. Pelabelan tahap 1 dilakukan 5 Des 2026; tahap 2 dan 3 dilabeli ulang 9 Des 2026 (label yang dipakai sekarang).

Keputusan lain: (1) username boleh ditampilkan, sehingga Bab III 3.3 diubah; (3) batas sel χ² diserahkan ke penulis, dan sel dibahas sebagai "yang terbesar" tanpa batas angka.
6. File `lembar_anotasi_llm_gpt.xlsx` adalah lembar GPT lama dan tidak dipakai dalam perhitungan. File ini dipindahkan ke `2_korpus\gpt_ditolak` agar tidak terbaca oleh `kumpul_hasil_llm.py`; yang dipakai adalah `2_korpus\gpt\lembar_anotasi_llm.xlsx`.

## 7. Usulan isi keterbatasan (Bab IV/V)

- Framing tweet berbahasa Inggris: κ mayoritas 0,588 (< 0,61).
- Sentimen paling lemah: κ mayoritas 0,669, lebih rendah daripada framing (0,776), terutama pada kelas positif (F1 0,64).
- 0,7% tweet tanpa mayoritas framing (19 tweet) dan 0,2% tanpa mayoritas sentimen (5 tweet) dibuang.
- Uji unit akun tidak memenuhi syarat frekuensi harapan, sehingga dipakai uji rasio kemiripan.
- Data retweet tidak lengkap.
- Modularitas sedang (Q < 0,6): komunitas tidak tertutup (E-I ≈ 0).
