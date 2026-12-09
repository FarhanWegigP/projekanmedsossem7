# Catatan Revisi Bab 1–2

File yang direvisi: `FileProjek/Bab 1-2 Revisi v6 - Polemik Bridgeplay-NotProton copy.docx` (versi terbaru yang dipakai)
Dicek: 7 November 2026
Status: **belum direvisi**

Cara pakai: setiap poin ditulis dalam format **Cari → Ganti**, jadi bisa langsung dikerjakan dengan Find & Replace (Ctrl+H) di Word. Centang poin yang sudah dikerjakan.

Urutan prioritas:
- **A** wajib, karena isinya salah
- **B–D** klaim, subjek kalimat, dan batasan
- **E–F** konsistensi dan salah ketik
- **G** gaya (opsional)

---

## A. Wajib (isinya salah)

### A1. Tiga sitasi tidak cocok dengan Daftar Pustaka

Teks Bab 1–2 masih dari v6, sedangkan Daftar Pustaka sudah dari v7. Ketiga sitasi ini sudah dicek ke PDF aslinya di folder `paper/`.

- [ ] **Bab 2, subbab BERT/IndoBERT**
  - Cari: `Yulianti (2023) mendapati`
  - Ganti: `Geni dkk. (2023) mendapati`
  - Alasan: penulis pertama paper ini Lenggo Geni, sedangkan Yulianti penulis kedua.
- [ ] **Bab 2, paragraf opinion leader (setelah Winter dkk.)**
  - Cari: `Hans dan Muñoz (2019)`
  - Ganti: `Riquelme dkk. (2019)`
  - Alasan: penulis pertamanya Fabián Riquelme. Hans adalah penulis ketiga dan Muñoz penulis kelima.
- [ ] **Bab 1 latar belakang paragraf 4 dan Bab 2 subbab sentralitas (2 tempat)**
  - Cari: `Rehman dkk. (2020)`
  - Ganti: `Rehman dkk. (2023)`
  - Alasan: artikel ini terbit online tahun 2020, tetapi volume 14 dan halaman 15301–15313 baru diberikan tahun 2023. Daftar Pustaka memakai 2023.

### A2. Klaim Traag dkk. (2019) salah istilah

Paper Traag menyebut "up to 25% of the communities are badly connected and up to 16% are disconnected". Jadi angka 25% itu untuk komunitas yang **terhubung buruk**, bukan yang **terputus**.

- [ ] **Bab 2, paragraf Louvain–Leiden**
  - Cari: `Louvain dapat menghasilkan komunitas yang tidak terhubung secara internal. Traag dkk. (2019) menemukan kondisi tersebut pada 25% komunitas dalam pengujian mereka.`
  - Ganti: `Louvain dapat menghasilkan komunitas yang terhubung buruk, dan Traag dkk. (2019) menemukan kondisi tersebut pada hingga 25% komunitas dalam pengujian mereka, bahkan hingga 16% komunitas terputus sama sekali.`

### A3. Sumber rumus PageRank

**Masalahnya:** teks menyebut Brin dan Page (1998), tetapi rumus 2.8 memakai pembagi n, sedangkan rumus asli Brin dan Page tidak.

| Sumber | Rumus | Total PageRank |
|---|---|---|
| Brin dan Page (1998) | PR(A) = (1 − d) + d · Σ PR(T)/C(T) | n |
| Persamaan 2.8 (Gleich, 2015) | PR(u) = (1 − α)/n + α · Σ PR(v)/N_v | 1 |

Kedua rumus menghasilkan **urutan peringkat yang sama** dan hanya berbeda skala. Namun penguji yang membuka paper Brin dan Page akan melihat rumus yang berbeda, lalu mengira ada salah kutip.

**Solusinya:** Brin dan Page (1998) dipakai untuk definisi dan konsep, yaitu penjelajah acak dan α = 0,85. Rumusnya dikutip ke Gleich (2015), *SIAM Review*.

Gleich menulis rumusnya dalam bentuk matriks, **x** = α**Px** + (1 − α)**v** (Definisi 2.1), dengan syarat total **x** sama dengan 1. Persamaan 2.8 adalah bentuk per node dari rumus itu dengan dua kondisi:
- Vektor **v** seragam, yaitu 1/n untuk setiap node.
- **P** berisi peluang pindah 1/N_v pada graf tanpa bobot, atau proporsi bobot edge pada graf berbobot.

- [ ] **Ganti kalimat pembuka sebelum persamaan 2.8 menjadi:**
  `Brin dan Page (1998) memperkenalkan PageRank untuk mesin pencari Google dengan membayangkan penjelajah acak yang terus mengikuti tautan, lalu sesekali bosan dan berpindah ke halaman acak dengan peluang 1 − α, dan mereka menetapkan α sebesar 0,85. Gleich (2015) merumuskan PageRank sebagai distribusi stasioner penjelajah acak tersebut, yang untuk setiap node dapat dihitung dengan persamaan berikut.`
- [ ] **Setelah keterangan variabel persamaan 2.8, tambahkan:**
  `Jumlah PageRank seluruh node sama dengan 1, sehingga nilai PR(u) dapat dibaca sebagai peluang penjelajah acak berada di node u.`
- [ ] Kalau sudah ada kalimat lain yang menyebut "Gleich (2015) merumuskan PageRank…", gabungkan supaya tidak dobel.
- [ ] Pastikan keterangan variabel memakai simbol yang sama dengan rumusnya (α, bukan d).

---

## B. Klaim yang terlalu kuat

Analisis insider/outsider sudah dihapus, jadi tidak boleh ada klaim tentang "publik di luar komunitas teknologi" yang tidak dibuktikan oleh data.

- [ ] **B1. Latar belakang paragraf 2, kalimat terakhir**
  - Cari: `kenaikan sebesar ini menandakan bahwa percakapan tersebut menjangkau publik di luar komunitas teknologi.`
  - Ganti: `kenaikan sebesar ini menandakan bahwa perdebatan tersebut meluas jauh melampaui diskusi di repositori.`
  - Alasan: dari data volume tweet, yang bisa ditunjukkan hanyalah bahwa percakapan meluas, bukan siapa penggunanya. Kata "menandakan" juga lebih kuat daripada versi sebelumnya ("mengisyaratkan").
- [ ] **B2. Bab 2.1, paragraf celah penelitian**
  - Cari: `Konflik yang berlanjut ke media sosial umum, tempat pengguna di luar komunitas pengembang ikut menanggapi, belum diteliti.`
  - Ganti: `Konflik yang berlanjut ke media sosial umum belum tercakup dalam penelitian-penelitian tersebut.`
  - Alasan: klaim "belum diteliti" bisa dibantah penguji dengan satu paper saja. Frasa "pengguna di luar komunitas pengembang" juga sudah tidak dianalisis.

---

## C. Kalimat yang subjeknya keliru

- [ ] **C1. Bab 2.2, paragraf Williams dkk.**
  - Cari: `Peneliti juga menyarankan agar tweet`
  - Ganti: `Williams dkk. (2017) juga menyarankan agar tweet`
  - Alasan: kalimat aslinya terbaca seolah kalian yang menyarankan, padahal sarannya dari Williams dkk.

---

## D. Batasan masalah

- [ ] **D1. Tambahkan poin ke-6 di 1.5 Batasan Masalah:**
  `Penelitian ini tidak mengidentifikasi latar belakang atau identitas pemilik akun.`
  - Alasan: poin ini mengantisipasi pertanyaan penguji "user-nya siapa saja?" setelah analisis insider/outsider dihapus, dan juga sejalan dengan etika data di Bab 2.2.

---

## E. Konsistensi Bab 2

- [ ] **E1. Istilah "terdahulu" vs "terkait".** Judul subbab sudah menjadi "Penelitian Terkait", tetapi subbab 2.14 masih memakai "terdahulu".
  - Cari: `Penelitian terdahulu pada Tabel 2.1` → Ganti: `Penelitian terkait pada Tabel 2.1`
  - Cari: `dengan penelitian terdahulu yang paling dekat` → Ganti: `dengan penelitian terkait yang paling dekat`
- [ ] **E2. Isi Tabel 2.1 dan Tabel 2.2 tidak sama.**
  - Zhou dkk. (2020) ada di Tabel 2.2, tetapi tidak ada di Tabel 2.1.
  - Nasution dkk. (2025) ada di Tabel 2.1, tetapi tidak ada di Tabel 2.2.
  - Pilih salah satu:
    - Tambahkan Zhou ke Tabel 2.1 dan Nasution ke Tabel 2.2.
    - Hapus Zhou dari Tabel 2.2 dan Nasution dari Tabel 2.1.
  - Kalau Zhou ditambahkan ke Tabel 2.1, isi kolomnya:
    - Judul: *How has forking changed in the last 20 years? A study of hard forks on GitHub* (Zhou dkk., 2020)
    - Masalah: perubahan cara pandang terhadap hard fork
    - Tujuan: mengkaji motivasi dan dampak hard fork di GitHub
    - Metode: 15.306 hard fork di GitHub dan 18 wawancara
    - Hasil: hard fork kini kerap dipandang positif dan tidak bersaing dengan proyek asal
    - Keterkaitan: dasar konteks fork dalam polemik Bridgeplay-NotProton
  - Kalau Nasution ditambahkan ke Tabel 2.2, isi barisnya:
    - Media sosial umum ✓
    - Sentimen ✓
    - Aspek lain kosong
- [ ] **E3. Kapitalisasi di Tabel 2.2**
  - Cari: `Analisis Temporal`
  - Ganti: `Analisis temporal`, supaya seragam dengan "Deteksi komunitas".

---

## F. Salah ketik

| ✓ | Cari | Ganti | Lokasi |
|---|---|---|---|
| [ ] | `meihat` | `melihat` | Bab 2.1 |
| [ ] | `Brideplay` | `Bridgeplay` | Bab 2.1 dan Tabel 2.1 baris 5 (2 tempat) |
| [ ] | `menyadiakan` | `menyediakan` | Bab 2.2 |
| [ ] | `sebagai berikut..` | `sebagai berikut.` | Bab 2.4, clustering lokal |
| [ ] | `Selain density keterhubungan` | `Selain density, keterhubungan` | Bab 2.4 |
| [ ] | `2018-2020` | `2018–2020` (en dash, Ctrl+Num minus) | Paragraf Evkoski |
| [ ] | `dkk,` | `dkk.,` | Tabel 2.1 kolom Judul (6 tempat) |
| [ ] | `'Evolution of topics` | `Evolution of topics` | Tabel 2.1 baris 4, ada apostrof nyasar |
| [ ] | `'A Twitter network` | `A Twitter network` | Tabel 2.1 baris 5, ada apostrof nyasar |

---

## G. Gaya penulisan (opsional)

Poin ini mengikuti aturan yang dipakai sejak draf awal, yaitu kalimat tidak dibuka dengan konektor dan tidak ada titik dua di tengah kalimat. Isinya tidak salah, jadi kalau dosen tidak mempermasalahkan, bagian ini boleh dilewati.

### G1. Sembilan kalimat dibuka dengan konektor

Cara memperbaikinya adalah meleburkan kalimat itu ke kalimat sebelumnya dengan konjungsi (tetapi, sehingga, meskipun, sementara) atau menyusun ulang kalimatnya.

- [ ] "Meski demikian, konflik dalam proyek open source…" (Bab 2.1)
- [ ] "Dengan demikian, penelitian-penelitian tersebut…" (Bab 2.1)
- [ ] "Namun, skala data dan anonimitas pengguna…" (Bab 2.2)
- [ ] "Oleh karena itu, density dihitung…" (Bab 2.4)
- [ ] "Dengan demikian, pembagian berdasarkan jumlah edge keluar…" (PageRank berbobot)
- [ ] "Namun, Fortunato dan Hric (2016) mengingatkan…" (modularitas)
- [ ] "Oleh karena itu, nilai modularitas perlu dinilai…" (modularitas)
- [ ] "Meskipun efisien, Louvain…" (Leiden). Kalimat ini otomatis berubah kalau A2 dikerjakan.
- [ ] "Sementara itu, Konstantinidis dkk. (2017)…" (perbandingan algoritma)

Contoh perbaikan:
- Sebelum: `…pada graf berarah tanpa self-loop, setiap pasangan node dapat memiliki dua edge dengan arah yang berbeda. Oleh karena itu, density dihitung menggunakan persamaan berikut.`
- Sesudah: `…pada graf berarah tanpa self-loop, setiap pasangan node dapat memiliki dua edge dengan arah yang berbeda, sehingga density dihitung menggunakan persamaan berikut.`

### G2. Dua titik dua di tengah kalimat

- [ ] Cari: `ke dalam enam tipe: polarized crowds` → Ganti: `ke dalam enam tipe, yaitu polarized crowds`
- [ ] Cari: `melalui dua tahap berulang: memindahkan` → Ganti: `melalui dua tahap berulang, yaitu memindahkan`

---

## Sudah benar (tidak perlu diubah)

- Kalimat insider/outsider di latar belakang paragraf 8 sudah dihapus, dan tidak ada sisa kata insider, outsider, atau normis.
- Tujuan 2 sudah cocok dengan RQ2.
- Isi tanda ✓ di Tabel 2.2 sudah sesuai dengan versi sebelumnya.
- Angka Nasution dkk. (2025) sudah dicocokkan dengan Figure 1 di papernya: Llama 3.1 8B macro-F1 0,782, Llama 3.2 3B 0,370, ChatGPT-4 0,845.
- Daftar Pustaka (54 entri, Harvard) sudah ada. Setelah A1 dikerjakan, semua sitasi di teks akan cocok dengan Daftar Pustaka.

## Daftar Pustaka yang masih perlu dicek manual

- [ ] **Winter dkk. (2021):** volume 24(11) dan halaman 1533–1550 diambil dari proposal, karena PDF yang ada masih versi online-first.
- [ ] **Sengupta dkk. (2024):** masih "ahead-of-print". Cek apakah sudah ada volume dan nomornya.
- [ ] **Young dkk. (2021):** halaman 242–250 di prosiding MSR 2021 belum dicek ke versi IEEE, karena PDF yang ada versi arXiv.

## Setelah semua selesai

- [ ] Simpan sebagai versi baru, misalnya `Bab 1-2 Revisi v8 - Polemik Bridgeplay-NotProton.docx`.
- [ ] Cek ulang tampilan rumus dan nomor persamaan di Word.
- [ ] Perbarui `kalomaupublish.md`. Poin "akun penghubung insider dan outsider" di checklist Q2 diganti menjadi "akun penghubung antarkomunitas".
