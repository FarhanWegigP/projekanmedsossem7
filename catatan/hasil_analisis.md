# Hasil Analisis — bahan Bab IV

Dibuat 5 Desember 2026 dari output di `data/processed/`, `data/anotasi/`, dan `data/llm/`. Semua angka di bawah diambil langsung dari file tersebut; nama file sumbernya ditulis di setiap bagian. Nama akun ditampilkan atas keputusan tim (lihat Keputusan Terbuka no. 1).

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
| Claude | 0,746 | 0,800 | 0,636 | 0,739 |
| GPT | 0,498 | 0,579 | 0,575 | 0,700 |
| Gemini | 0,728 | 0,779 | 0,656 | 0,761 |
| **Mayoritas 3 LLM** | **0,772** | **0,820** | **0,690** | **0,777** |
| Fleiss' κ antar-3 LLM | 0,577 | – | 0,599 | – |

- **Syarat Bab III terpenuhi** untuk framing dan sentimen (κ mayoritas ≥ 0,61).
- Dikeluarkan dari evaluasi:
  - framing: 15 tweet 1-1-1 dan 1 tweet tanpa label manusia (n = 284);
  - sentimen: 5 tweet 1-1-1 (n = 295).
- Label mayoritas lebih baik daripada model terbaik mana pun.

Per bahasa (pelengkap, bukan syarat):

| Bahasa | n | κ framing mayoritas | κ sentimen mayoritas |
|---|---|---|---|
| Indonesia | 230 / 237 | 0,802 | 0,706 |
| Inggris | 43 / 46 | **0,558** | 0,603 |

Framing pada tweet berbahasa Inggris berada di bawah 0,61, dan ini perlu masuk ke keterbatasan. Bab III sudah menyatakan per-bahasa hanya pelengkap.

### 1.4 Tahap 3: konsistensi (300 tweet dilabeli ulang di percakapan baru)
Sumber: `processed/evaluasi_llm_konsistensi.csv`

| Model | % sama framing | κ framing | % sama sentimen | κ sentimen |
|---|---|---|---|---|
| Claude | 84,3 | 0,805 | 86,7 | 0,777 |
| GPT | 59,3 | **0,500** | 74,0 | **0,581** |
| Gemini | 89,3 | 0,866 | 89,7 | 0,826 |

GPT paling tidak stabil dan juga paling jauh dari label manusia. Pada tahap 2 kualitas GPT turun di tengah berkas (sekitar baris 1.300–2.100) tanpa pergeseran baris. Usulan untuk keterbatasan: satu kalimat bahwa label mayoritas tetap memenuhi syarat, tetapi salah satu model kurang konsisten. Ini juga menjadi alasan memakai tiga model, bukan satu.

### 1.5 Voting seluruh korpus
Sumber: `processed/voting_ringkasan.csv`, hasil di `anotasi/label_final.csv`

| Dimensi | Tweet | 3 model sepakat | 2 model sepakat | 1-1-1 (dibuang) |
|---|---|---|---|---|
| Framing | 2.664 | 1.405 (52,7%) | 1.127 (42,3%) | **132 (5,0%)** |
| Sentimen | 2.664 | 1.641 (61,6%) | 976 (36,6%) | **47 (1,8%)** |

Tweet yang dianalisis: **2.532 untuk framing** dan **2.617 untuk sentimen**.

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
| 6 | 69 | 0,24 | **@Silberschatzz**, @ezash | "blunder maksimum… timpa brutal dan overclaiming" (700♥); @ezash: analogi kasus (2.138♥) | tidak ada yang menonjol (mendekati sebaran keseluruhan) | – |
| 7 | 65 | 0,17 | **@junwatu** | "terancamnya fondasional ekosistem perkembangan Wine… Without CodeWeavers" (1.066♥) | **fungsi_produk** | – |
| 8 | 56 | 0,06 | **@rwp1byte**, @hamardikan | Klarifikasi "That guy isn't me, we just happened to have the same name" | **lainnya** | netral |
| 9 | 55 | 0,35 | **@gibranfahrel** | "kalo emg gamau ada project yg on top of it kenapa mereka open source?" (56 tweet, 27 legalitas) | **legalitas_lisensi** | netral |
| 10 | 55 | 0,28 | **@turfaul** | "Tldr keributan…", "I don't think there's a big ethical issue here" | etika_kredit, legalitas_lisensi | **positif** |
| 11 | 53 | 0,31 | **@MorphoMenelausX** | "KALAU GA MAU DI FORK YA JANGAN GPL 3" (18 dari 23 tweet legalitas) | **legalitas_lisensi** | – |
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

### 3.1 Framing yang paling banyak dibicarakan (n = 2.532)

| Framing | Tweet | % |
|---|---|---|
| lainnya | 670 | 26,5 |
| **etika_kredit** | **623** | **24,6** |
| reputasi_tokoh | 396 | 15,6 |
| legalitas_lisensi | 358 | 14,1 |
| fungsi_produk | 330 | 13,0 |
| penggunaan_ai | 155 | 6,1 |

- **Etika pemberian kredit adalah framing substantif terbesar.** Kategori "lainnya" sedikit lebih banyak, tetapi itu bukan frame.
- Penggunaan AI, yang termasuk tuduhan awal maintainer, justru paling jarang dibahas (6,1%).

### 3.2 Kecenderungan sentimen per framing (n = 2.489 dengan kedua label)

Sentimen keseluruhan (n = 2.617): negatif 48,0%, netral 43,4%, positif 8,6%.

| Framing | Negatif | Netral | Positif |
|---|---|---|---|
| reputasi_tokoh | **77,8** | 18,9 | 3,3 |
| penggunaan_ai | **73,2** | 23,5 | 3,3 |
| etika_kredit | **70,4** | 25,0 | 4,6 |
| fungsi_produk | 29,8 | **62,0** | 8,3 |
| lainnya | 26,2 | **65,8** | 8,1 |
| legalitas_lisensi | 23,1 | 53,1 | **23,7** |

Tiga framing yang menyerang (reputasi, AI, etika) negatif sekitar 70–78%. Legalitas lisensi adalah satu-satunya framing dengan porsi positif yang berarti (23,7%), karena framing ini dipakai untuk membela fork ("GPL-3.0 membolehkan").

### 3.3 Komunitas × framing (unit tweet)
Sumber: `chisquare_tweet_framing_*.csv`

Persentase baris (n per komunitas di kolom terakhir):

| K | etika | fungsi | lainnya | legalitas | AI | reputasi | n |
|---|---|---|---|---|---|---|---|
| 1 | 31,6 | 13,8 | 22,6 | 3,8 | 6,8 | 21,6 | 399 |
| 2 | 28,4 | 6,0 | 22,8 | 4,7 | 8,4 | 29,8 | 215 |
| 3 | 21,7 | 6,3 | 34,8 | 4,1 | 4,5 | 28,5 | 221 |
| 4 | 16,2 | 15,7 | 37,3 | 7,6 | 9,2 | 14,1 | 185 |
| 5 | 13,5 | 10,4 | 18,4 | 25,8 | 3,7 | 28,2 | 163 |
| 6 | 28,2 | 11,2 | 28,2 | 11,7 | 9,0 | 11,7 | 188 |
| 7 | 19,0 | 28,8 | 29,8 | 4,4 | 6,3 | 11,7 | 205 |
| 8 | 14,1 | 5,6 | 56,3 | 9,2 | 2,1 | 12,7 | 142 |
| 9 | 18,2 | 16,4 | 22,3 | 33,5 | 3,0 | 6,7 | 269 |
| 10 | 33,7 | 13,1 | 18,6 | 20,1 | 7,0 | 7,5 | 199 |
| 11 | 28,6 | 14,5 | 12,9 | 35,5 | 4,0 | 4,4 | 248 |
| 12 | 41,2 | 1,5 | 32,4 | 8,8 | 13,2 | 2,9 | 68 |
| lain-lain | 30,0 | 23,3 | 33,3 | 0,0 | 10,0 | 3,3 | 30 |

Nilai χ² per sel bertanda. Tanda + berarti teramati lebih banyak daripada harapan, tanda − berarti lebih sedikit. Cara baca ini mengikuti McHugh (2013).

| K | etika | fungsi | lainnya | legalitas | AI | reputasi |
|---|---|---|---|---|---|---|
| 1 | +7,9 | +0,2 | −2,3 | **−30,4** | +0,3 | +8,9 |
| 2 | +1,2 | −8,1 | −1,1 | −13,7 | +1,8 | **+27,4** |
| 3 | −0,7 | −7,6 | +5,9 | −15,8 | −0,9 | **+23,4** |
| 4 | −5,3 | +1,0 | +8,2 | −5,7 | +2,8 | −0,3 |
| 5 | −8,2 | −0,8 | −4,0 | +15,6 | −1,6 | +16,5 |
| 6 | +1,0 | −0,5 | +0,2 | −0,8 | +2,6 | −1,9 |
| 7 | −2,6 | **+39,0** | +0,8 | −13,8 | 0,0 | −2,0 |
| 8 | −6,4 | −6,0 | **+47,9** | −2,5 | −3,7 | −0,8 |
| 9 | −4,5 | +2,3 | −1,8 | **+71,0** | −4,4 | −13,8 |
| 10 | +6,6 | 0,0 | −4,7 | +5,0 | +0,3 | −8,4 |
| 11 | +1,6 | +0,4 | −17,2 | **+79,9** | −1,8 | −19,9 |
| 12 | +7,6 | −7,0 | +0,9 | −1,4 | +5,6 | −7,0 |
| lain-lain | +0,4 | +2,4 | +0,5 | −4,2 | +0,7 | −2,9 |

**Uji:**

| Unit | n | χ² | df | p | Cramér's V | Sel harapan ≥ 5 | Harapan min | Syarat |
|---|---|---|---|---|---|---|---|---|
| Tweet | 2.532 | 644,19 | 60 | 8,8 × 10⁻⁹⁹ | **0,226** | 93,6% | 1,84 | **terpenuhi** |
| Akun | 774 (117 akun seri dibuang) | 252,36 | 60 | 2,0 × 10⁻²⁵ | 0,255 | **61,5%** | 1,42 | **tidak terpenuhi** |
| Akun, rasio kemiripan G² | 774 | 252,68 | 60 | 1,7 × 10⁻²⁵ | (0,256) | – | – | – |

**Temuan kunci RM2 (framing):**
- Distribusi framing berbeda antarkomunitas (signifikan pada kedua unit), dengan kekuatan hubungan lemah–sedang (V ≈ 0,23–0,26).
- Polanya jelas:
  - **legalitas_lisensi terkumpul di K9 dan K11** (sekitar 34–36% tweetnya, dibanding 14% keseluruhan), sementara K1 (thread Raymond Chin) justru sangat kekurangan framing legalitas;
  - **reputasi_tokoh terkumpul di K2 dan K3**;
  - **fungsi_produk di K7** (thread @junwatu soal dampak ke CrossOver dan Wine);
  - **lainnya di K8** (klarifikasi salah orang).
- Komunitas-komunitas tersebut berbeda bukan hanya dalam siapa yang mereka tanggapi, tetapi juga dalam aspek polemik yang mereka angkat.

### 3.4 Komunitas × sentimen (pelengkap)
Sumber: `chisquare_tweet_sentimen_*.csv`

| K | Negatif | Netral | Positif | n |
|---|---|---|---|---|
| 1 | 59,3 | 34,4 | 6,3 | 410 |
| 2 | 64,0 | 32,0 | 3,9 | 228 |
| 3 | 48,9 | 43,2 | 7,9 | 229 |
| 4 | 35,2 | 57,1 | 7,7 | 196 |
| 5 | 57,0 | 35,2 | 7,9 | 165 |
| 6 | 56,5 | 35,5 | 8,1 | 186 |
| 7 | 40,7 | 51,7 | 7,7 | 209 |
| 8 | 32,2 | 57,7 | 10,1 | 149 |
| 9 | 34,6 | 56,8 | 8,6 | 280 |
| 10 | 34,6 | 50,7 | 14,6 | 205 |
| 11 | 57,4 | 32,4 | 10,2 | 256 |
| 12 | 43,2 | 45,9 | 10,8 | 74 |
| lain-lain | 26,7 | 40,0 | 33,3 | 30 |

| Unit | n | χ² | df | p | V | Sel harapan ≥ 5 | Syarat |
|---|---|---|---|---|---|---|---|
| Tweet | 2.617 | 171,81 | 24 | 2,7 × 10⁻²⁴ | **0,181** | 97,4% | terpenuhi |
| Akun | 837 (70 seri dibuang) | 85,57 | 24 | 7,7 × 10⁻⁹ | 0,226 | **71,8%** | **tidak terpenuhi** |
| Akun, G² | 837 | 72,79 | 24 | 8,2 × 10⁻⁷ | (0,209) | – | – |

Sel χ² terbesar:
- negatif lebih banyak di K2 (+12,2) dan K1 (+10,8);
- netral lebih banyak di K9 (+11,6) dan K4 (+8,6);
- positif lebih banyak di K10 (+8,7) dan lain-lain (+21,3, tetapi n hanya 30).

**Bacaan bersama framing**, sesuai Bab III 3.6.1:
- K11 bersentimen negatif (57,4%) walaupun framing yang menonjol adalah legalitas lisensi.
- **Koreksi (5 Des, setelah membaca 12 tweet negatif K11 yang diambil acak):** kecaman di K11 mengarah ke dua pihak. Sebagian ditujukan ke Raymond Chin, sebagian ke pihak yang dianggap tidak paham lisensi. Jadi komunitas adalah tempat perdebatan, bukan kubu yang satu suara. Klaim sebelumnya ("negatifnya ditujukan ke maintainer, bukan ke Raymond Chin") keliru.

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
2. **Uji unit akun gagal syarat frekuensi harapan** (61,5% dan 71,8% < 80%). Bab III belum menyebut apa yang dilakukan dalam kasus ini.
   - McHugh (2013) menyarankan **maximum likelihood ratio chi-square** untuk data yang tidak memenuhi syarat ini. Hasilnya sudah dihitung di atas dan kesimpulannya sama (p < 0,001).
   - Perlu ditambahkan satu kalimat di Bab III 3.6.4. Kalau rumus G² mau ditulis di Bab II, sumbernya belum ada (McHugh tidak memberi rumus). Cukup menyebut uji tanpa rumus, atau cari Agresti.
3. **Batas "sel χ² besar".** McHugh membaca sel dengan χ² terbesar beserta tandanya, tetapi tidak memberi angka batas. Di Bab IV, sel cukup dibahas sebagai "yang terbesar" tanpa klaim batas signifikansi per sel.
4. **Tweet S287** (validasi, framing 1-1-1 di antara anotator manusia) perlu didiskusikan tim sesuai Bab III 3.6.2. Dampaknya ke κ sangat kecil (1 dari 300 tweet).
5. **Versi model (diputuskan):** Claude Opus 5.5, GPT 6 Luna, Gemini 4 Hydrogen. Pelabelan dilakukan 5 Des 2026.

Keputusan lain: (1) username boleh ditampilkan, sehingga Bab III 3.3 diubah; (3) batas sel χ² diserahkan ke penulis, dan sel dibahas sebagai "yang terbesar" tanpa batas angka.
6. File `lembar_anotasi_llm_gpt.xlsx` di folder `2_korpus\gpt` masih ada. Sudah diarsipkan sebagai ditolak, jadi boleh dihapus.

## 7. Usulan isi keterbatasan (Bab IV/V)

- Framing tweet berbahasa Inggris: κ mayoritas 0,558 (< 0,61).
- GPT kurang stabil (κ antartahap 0,50 / 0,58) dan kualitasnya turun di tengah berkas. Label mayoritas tetap memenuhi syarat.
- 5,0% tweet tanpa mayoritas framing dibuang.
- Uji unit akun tidak memenuhi syarat frekuensi harapan, sehingga dipakai uji rasio kemiripan.
- Data retweet tidak lengkap.
- Modularitas sedang (Q < 0,6): komunitas tidak tertutup (E-I ≈ 0).
