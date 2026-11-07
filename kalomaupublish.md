# Catatan Kalau Mau Publish

Proyek: Dinamika Wacana Polemik Bridgeplay-NotProton di X
Dicatat: 6 November 2026

## Penilaian Peluang

| Target | Peluang | Catatan |
|---|---|---|
| SINTA 2 | Realistis | Metode sudah lengkap (jaringan, komunitas, framing, sentimen, kappa, chi-square), topik baru |
| Scopus Q2 | Mungkin | Perlu penguatan di bawah |
| Scopus Q1 | Berat dengan desain sekarang | Butuh kontribusi konseptual dan kasus pembanding |

## Kelemahan yang Akan Disorot Reviewer

1. **Data kecil dan hanya satu kasus.** Sekitar 2.100 tweet dari sekitar 1.500 akun selama 15 hari, jadi reviewer akan mempertanyakan generalisasinya.
2. **Analisis temporal lemah.** Waktu retweet tidak tersedia, sehingga jaringan per fase hanya berisi reply, quote, dan mention. Jaringan pada fase mereda bisa sangat jarang dan melemahkan RQ3.
3. **Validitas pelabelan LLM.** Kesepakatan antar-anotator manusia saja tidak cukup. Reviewer akan meminta data emas dan perbandingan langsung antara label LLM dan label manusia.
4. **Kontribusi masih deskriptif.** RQ sekarang menjawab "apa yang terjadi", padahal jurnal Q1/Q2 meminta "apa yang kita pelajari".

## Yang Perlu Ditambah untuk Mengejar Q2

- [ ] **Rumuskan kontribusi secara konseptual**, misalnya bagaimana konflik norma komunitas *open source* menyebar ke publik umum dan framing apa yang berubah ketika keluar dari komunitas teknis, termasuk peran akun penghubung *insider* dan *outsider*.
- [ ] **Uji ketahanan deteksi komunitas.** Jalankan Leiden dengan banyak *seed* dan laporkan stabilitasnya dengan NMI.
- [ ] **Bandingkan dengan *null model*.** Uji apakah modularitas dan E-I index lebih tinggi daripada pada jaringan acak (*configuration model*).
- [ ] **Validasi pelabelan LLM.** Siapkan data emas berlabel manusia sebanyak 300–500 tweet, lalu laporkan macro-F1 per label (rumus 2.26) dan kesepakatan antara LLM dan manusia.
- [ ] **Tambah kasus pembanding (opsional, sangat membantu).** Gunakan polemik *fork* atau atribusi *open source* lain di X untuk menjawab keberatan soal generalisasi.
- [ ] **Tulis bagian etika data.** Rujuk Williams dkk. (2017) dan Hemphill dkk. (2022), yang sudah ada di daftar pustaka, untuk menjelaskan anonimisasi akun dan pengutipan tweet.
- [ ] **Bagikan data dan kode** (ID tweet saja, sesuai ketentuan X) untuk mendukung reprodusibilitas.

## Kandidat Jurnal

Kuartil Scimago dan peringkat SINTA di bawah belum diverifikasi, jadi cek dulu sebelum submit karena peringkat bisa berubah tiap tahun.

**Internasional:**
- *Applied Network Science*. Pilihan pertama, karena Bergermann & Wolter (2023) dan Evkoski dkk. (2021) terbit di sini.
- *Social Network Analysis and Mining*
- *Journal of Computational Social Science*
- *PeerJ Computer Science*, tempat terbit Konstantinidis dkk. (2017)
- *Online Social Networks and Media*

**Nasional (SINTA 2):**
- JITEKI (Jurnal Ilmiah Teknik Elektro Komputer dan Informatika), tempat terbit Geni dkk. (2023)
- Jurnal RESTI (Rekayasa Sistem dan Teknologi Informasi)

## Strategi

1. Jadikan SINTA 2 sebagai target aman.
2. Kalau sempat menambah validasi data emas dan uji ketahanan, ajukan dulu ke *Applied Network Science*.
3. Kalau ditolak, perbaiki sesuai komentar reviewer lalu turunkan ke jurnal Q2 lain atau SINTA 2.

## Catatan Referensi untuk Naskah Jurnal

- Ganti semua preprint dengan versi terbitan. Ini sudah dilakukan untuk Kocoń, Opitz, Gilardi, dan Rathje.
- Masih perlu dicek:
  - Volume dan halaman Winter dkk. (2021)
  - Volume Sengupta dkk. (2024), yang masih *ahead-of-print*
  - Halaman Young dkk. (2021) di prosiding MSR
- Referensi lama seperti Fleiss 1971, Entman 1993, dan Brin & Page 1998 aman dipakai sebagai sumber asli teori atau rumus, tetapi pastikan bagian kajian pustaka juga banyak memuat studi 5 tahun terakhir.
