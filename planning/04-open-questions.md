# 04 — Open Questions

> **Tujuan:** mendaftar pertanyaan yang harus dijawab sebelum implementasi, agar tidak ada keputusan yang diambil berdasarkan tebakan.
> **Aturan:** pertanyaan `P0` memblokir Phase 1/2; `P1` memblokir Phase 4; `P2` bisa diselesaikan menjelang QA.
> **Cara menjawab:** tulis jawaban + bukti di `05-decisions-log.md`, lalu ubah status di sini.

## 0. Ringkasan

| Prioritas | Jumlah | Dampak jika tidak dijawab |
|---|---:|---|
| P0 | 5 | Phase 1 tidak bisa mulai; judul dan front matter tidak bisa ditulis |
| P1 | 11 | Bab III–V tidak bisa dipertanggungjawabkan |
| P2 | 8 | Kualitas dan legalitas menurun, tetapi tidak memblokir |

**Status 28 Nov 2026:** seluruh P0 sudah dijawab (Q-01..Q-05). Q-07/Q-08/Q-09/Q-10/Q-11/Q-12/Q-13/Q-14 juga sudah dijawab. Sisa yang masih terbuka dan memblokir: Q-16, Q-17, Q-19, Q-20.

**Temuan baru (setelah Q-05 dijawab):** 6 placeholder gambar tidak bisa diisi tanpa data baru — portofolio LPPM (2), struktur organisasi (2), _user persona_, _wireframe_ Beranda, dan hasil peninjauan. Klaim _wireframe_ belum punya artefak pendukung (`GT-N-40`). Pertanyaan baru **Q-29** didaftarkan di bawah.

## 1. P0 — Pemblokir utama

### Q-01 — Di unit mana mahasiswa sebenarnya ditempatkan?

- **Mengapa penting:** menentukan identitas seluruh laporan; saat ini metadata menyebut BPAK, naskah menyebut LPPM.
- **Bukti yang dibutuhkan:** surat penempatan/surat keterangan magang; konfirmasi pembimbing lapangan; email penugasan.
- **Opsi:**
  - A. BPAK (LPPM hanya objek).
  - B. LPPM.
  - C. Dua unit (jelaskan pembagiannya).
- **Default jika tidak dijawab:** **jangan menulis**; hentikan Phase 1. Jangan memilih berdasarkan jumlah kemunculan kata.
- **Pemilik:** mahasiswa + pembimbing lapangan.
- **Memblokir:** Phase 1, 2, 4.
- **STATUS: `CLOSED`** — 28 Nov 2026, opsi **A (BPAK)**. Lihat **D-16**, **D-17**.
- **Jawaban:** mahasiswa magang di BPAK; LPPM hanya objek perancangan. Tidak ada surat penempatan, jadi status bukti tetap `SUPPORTED` sampai ada konfirmasi tertulis pembimbing.

### Q-02 — Apa judul final laporan?

- **Mengapa penting:** judul muncul di cover, pengesahan, metadata, dan referensi silang.
- **Bukti yang dibutuhkan:** judul yang disetujui pembimbing; keputusan Q-01.
- **Opsi:**
  - A. “Perancangan UI/UX Website LPPM ITPLN untuk Mendukung Kebutuhan Bagian Pengembangan Akademik (BPAK)” — pertahankan.
  - B. “Perancangan UI/UX Website LPPM Institut Teknologi PLN” — hapus BPAK.
  - C. Judul lain yang disetujui.
- **Default:** tunda; jangan mengubah judul sebelum Q-01.
- **Pemilik:** mahasiswa + pembimbing magang.
- **Memblokir:** Phase 1, 4.
- **STATUS: `CLOSED`** — 28 Nov 2026, opsi **A dipertahankan sementara**. Lihat **D-19**.
- **Jawaban:** judul memuat BPAK (unit) + LPPM (objek) sehingga konsisten dengan D-16; keputusan final tetap milik pembimbing.

### Q-03 — Apakah proyek “Aplikasi Web Repository Dokumen dengan CMS” pernah dikerjakan?

- **Mengapa penting:** ucapan terima kasih menyebut proyek itu; jika tidak pernah ada, blok 104 kata harus dihapus total.
- **Bukti:** kode/repo proyek, surat tugas, tangkapan layar, atau konfirmasi bahwa itu hanya template.
- **Opsi:** A. Pernah (jadikan konteks/lampiran); B. Tidak pernah (hapus); C. Tidak yakin (hapus, jangan pertahankan klaim).
- **Default:** hapus dan tulis ulang ucapan yang relevan dengan LPPM/UI-UX.
- **Pemilik:** mahasiswa.
- **Memblokir:** Phase 1, 4.
- **STATUS: `CLOSED`** — 28 Nov 2026, opsi **B (hapus)**. Lihat **D-18**.
- **Jawaban:** Ucapan Terima Kasih ditulis ulang; klaim “Aplikasi Web Repository Dokumen dengan CMS” dan blok 104 kata yang identik dengan docx contoh dihapus. Artefak repo tidak menunjukkan proyek CMS.

### Q-04 — Apakah ada dokumen resmi penempatan?

- **Mengapa penting:** satu-satunya bukti kuat untuk Q-01; juga untuk lampiran.
- **Bukti:** surat penempatan, surat balasan instansi, kartu magang, log book resmi.
- **Opsi:** A. Ada (scan + lampirkan); B. Tidak ada (gunakan konfirmasi tertulis pembimbing).
- **Default:** minta konfirmasi tertulis; jangan mengarang.
- **Pemilik:** mahasiswa.
- **Memblokir:** Phase 1, 8 (lampiran).
- **STATUS: `CLOSED`** — 28 Nov 2026, opsi **B (tidak ada surat penempatan)**. Lihat **D-17**.
- **Jawaban:** bukti unit = konfirmasi pengguna; diserahkan sebagai `SUPPORTED` sampai pembimbing memberi pernyataan tertulis.

### Q-05 — Alat desain mana yang menjadi sumber kebenaran: Figma atau FigCraft?

- **Mengapa penting:** 13 kemunculan “Figma” di laporan, tetapi artefak satu-satunya adalah `.figcraft`.
- **Bukti:** file `.fig`, link tim Figma, riwayat versi, atau konfirmasi bahwa desain dibuat di FigCraft.
- **Opsi:**
  - A. Figma (impor/ekspor ke Figma; perbarui artefak).
  - B. FigCraft (ganti istilah di laporan).
  - C. Keduanya (jelaskan alur: FigCraft → Figma atau sebaliknya).
- **Default:** ganti istilah menjadi “FigCraft” dan kualifikasi klaim prototipe.
- **Pemilik:** mahasiswa + pembimbing.
- **Memblokir:** Phase 3, 4.
- **STATUS: `CLOSED`** — 28 Nov 2026, opsi **B (FigCraft)**. Lihat **D-20**.
- **Jawaban:** konfirmasi langsung pengguna; tidak ada file `.fig` maupun link Figma di repo.

## 2. P1 — Pemblokir konten

### Q-06 — Apakah ada file/link Figma yang bisa diakses?

- **Mengapa penting:** jika ada, klaim “Figma” bisa dipertahankan dan prototipe bisa diperiksa.
- **Bukti:** URL `figma.com/...`, file `.fig`, izin akses.
- **Opsi:** A. Ada; B. Tidak ada; C. Ada tetapi tidak bisa dibagikan.
- **Default:** anggap tidak ada; gunakan FigCraft.
- **Pemilik:** mahasiswa.
- **Memblokir:** Phase 3.
- **STATUS: `CLOSED`** — 28 Nov 2026, opsi **B (tidak ada file/link Figma)**. Lihat **D-20**.

### Q-07 — Di mana data mentah SUS?

- **Mengapa penting:** tabel SUS saat ini seluruhnya `……`; Bab V menyimpulkan tujuan tercapai.
- **Bukti:** Google Forms/Excel, jawaban per responden, rumus skor, tanggal pengujian.
- **Opsi:** A. Ada lengkap; B. Ada sebagian; C. Tidak ada.
- **Default:** hapus tabel SUS dan ganti dengan evaluasi kualitatif yang benar-benar dilakukan.
- **Pemilik:** mahasiswa.
- **Memblokir:** Phase 2, 4.
- **STATUS: `CLOSED`** — 28 Nov 2026, opsi **C (tidak ada)**. Lihat **D-21**.
- **Jawaban:** tabel SUS dihapus; SUS tetap dijelaskan sebagai konsep teori tanpa diklaim sebagai hasil kegiatan.

### Q-08 — Siapa 5 responden SUS dan bagaimana rekrutmennya?

- **Mengapa penting:** validitas klaim; juga etika (persetujuan).
- **Bukti:** kriteria responden, jumlah, tanggal, metode (tatap muka/online).
- **Opsi:** A. Dosen/peneliti; B. Mahasiswa; C. Campuran; D. Tidak terdokumentasi.
- **Default:** tulis “responden tidak terdokumentasi” dan turunkan klaim.
- **Pemilik:** mahasiswa.
- **Memblokir:** Phase 2, 4.
- **STATUS: `CLOSED`** — 28 Nov 2026, opsi **D (tidak terdokumentasi)** karena tidak ada hasil pengujian SUS. Lihat **D-21**.

### Q-09 — Apakah log book punya bukti untuk setiap baris?

- **Mengapa penting:** 13 baris, semua kolom Bukti `……`.
- **Bukti:** foto, file, tautan, tanda tangan pembimbing.
- **Opsi:** A. Semua ada; B. Sebagian; C. Tidak ada.
- **Default:** kurangi baris yang tidak berbukti; tandai rekonstruksi.
- **Pemilik:** mahasiswa.
- **Memblokir:** Phase 2, 4.
- **STATUS: `CLOSED`** — 28 Nov 2026, opsi **C (tidak ada bukti per baris)**. Lihat **D-22**.
- **Jawaban:** kolom Bukti dihapus dari tabel rekap kegiatan; 13 baris kegiatan dipertahankan sebagai rekap, bukan sebagai bukti terverifikasi.

### Q-10 — Apakah wawancara/pengamatan pengguna benar-benar dilakukan?

- **Mengapa penting:** Bab III/IV mengklaim wawancara, pengamatan, dan masukan pengguna.
- **Bukti:** catatan, rekaman, transkrip, foto sesi, daftar pertanyaan.
- **Opsi:** A. Ada; B. Ada tapi tidak terdokumentasi; C. Tidak dilakukan.
- **Default:** tulis sebagai “rencana” atau hapus klaim.
- **Pemilik:** mahasiswa.
- **Memblokir:** Phase 2, 4.
- **STATUS: `CLOSED`** — 28 Nov 2026, opsi **B (dilakukan, tanpa catatan)**. Lihat **D-23**.
- **Jawaban:** klaim dikualifikasi menjadi komunikasi informal + observasi website; tidak ada klaim kuesioner/transkrip.

### Q-11 — Apakah “design system” akan diformalkan?

- **Mengapa penting:** FigCraft punya 0 style, 0 variable, 0 component, 0 instance.
- **Bukti:** keputusan desain; waktu; tooling.
- **Opsi:**
  - A. Formalkan (buat style/variable/component di FigCraft).
  - B. Kualifikasi sebagai “panduan visual” dan jelaskan komponen manual.
  - C. Hapus klaim design system.
- **Default:** B — paling jujur dengan artefak saat ini.
- **Pemilik:** mahasiswa + pembimbing.
- **Memblokir:** Phase 3, 4.
- **STATUS: `CLOSED`** — 28 Nov 2026, opsi **B (kualifikasi, tidak diformalkan)**. Lihat **D-25**.
- **Jawaban:** laporan menyatakan pedoman ditata manual di FigCraft, belum disimpan sebagai komponen siap pakai; style/variable/component tidak dibuat.

### Q-12 — Palet mana yang benar: tabel laporan atau warna FigCraft?

- **Mengapa penting:** 9 dari 10 warna tabel tidak ditemukan di 42 warna solid FigCraft.
- **Bukti:** design token asli, file palet, atau keputusan untuk memakai palet baru.
- **Opsi:**
  - A. Pakai palet FigCraft (`#00236F`, `#444651`, `#006398`, dst.).
  - B. Perbarui FigCraft agar sesuai tabel.
  - C. Jelaskan bahwa tabel adalah usulan, bukan implementasi.
- **Default:** A — selaraskan tabel dengan artefak.
- **Pemilik:** mahasiswa.
- **Memblokir:** Phase 3, 4.
- **STATUS: `CLOSED`** — 28 Nov 2026, opsi **A (pakai palet FigCraft)**. Lihat **D-26**.
- **Jawaban:** 11 token warna diekstrak langsung dari artefak (bukan dari ingatan) dan ditulis ulang di Tabel 4.2.

### Q-13 — Apakah prototipe benar-benar interaktif?

- **Mengapa penting:** laporan mengklaim prototipe interaktif; sampel tidak menunjukkan interaction.
- **Bukti:** audit penuh FigCraft; rekaman layar; link prototipe.
- **Opsi:** A. Ya (buktikan); B. Sebagian; C. Tidak (ganti klaim).
- **Default:** C sampai terbukti.
- **Pemilik:** mahasiswa.
- **Memblokir:** Phase 3, 4.
- **STATUS: `CLOSED`** — 28 Nov 2026, opsi **C (tidak ada interaksi; klaim diganti)**. Lihat **D-27**.
- **Jawaban:** pemeriksaan node FigCraft menemukan 0 `interactions`; bagian 4.2.6 diubah menjadi “Penyusunan Alur Navigasi dan Rancangan Prototipe” dan tidak mengklaim prototipe interaktif.

### Q-14 — Apakah layar “Direktori Riset & Pengabdian” bagian dari deliverable?

- **Mengapa penting:** desain punya 7 layar; laporan mendaftar 6.
- **Bukti:** keputusan lingkup; apakah layar itu final.
- **Opsi:** A. Ya (tambahkan ke Bab IV); B. Tidak (keluarkan dari desain/daftar).
- **Default:** A — lebih lengkap.
- **Pemilik:** mahasiswa.
- **Memblokir:** Phase 3, 4, 6.
- **STATUS: `CLOSED`** — 28 Nov 2026, opsi **A (ya)**. Lihat **D-28**, **D-29**.
- **Jawaban:** grup “Detail” berisi dua frame berbeda, jadi laporan sekarang mencantumkan 8 halaman (6 frame utama + 2 frame dalam grup), bukan 6.

### Q-15 — Apa hubungan SIM-LPPM (desain) dengan SIMPELMAS (repo)?

- **Mengapa penting:** desain memakai SIM-LPPM 24 kali; laporan tidak menyebut keduanya.
- **Bukti:** dokumen arsitektur, penjelasan LPPM, atau keputusan penamaan.
- **Opsi:** A. SIM-LPPM = nama baru SIMPELMAS; B. Dua sistem berbeda; C. Tidak relevan untuk laporan.
- **Default:** C — jangan jelaskan yang tidak diketahui; gunakan istilah desain apa adanya.
- **Pemilik:** LPPM/mahasiswa.
- **Memblokir:** Phase 4 (ringan).
- **STATUS: `CLOSED`** — 28 Nov 2026, opsi **C (tidak relevan untuk laporan)**.
- **Jawaban:** istilah “SIM-LPPM” di artefak tidak dijelaskan sebagai hubungan resmi dengan SIMPELMAS; laporan memakai nama halaman asli apa adanya.

### Q-16 — Apakah situs LPPM live bisa diakses untuk verifikasi?

- **Mengapa penting:** mirror hanya 8 HTML; klaim masalah pengguna butuh bukti.
- **Bukti:** akses situs, tangkapan layar terbaru, atau izin crawl.
- **Opsi:** A. Bisa; B. Tidak bisa; C. Hanya mirror.
- **Default:** gunakan mirror dan tulis batasannya.
- **Pemilik:** mahasiswa.
- **Memblokir:** Phase 4 (klaim latar belakang).

### Q-17 — Dari mana sumber struktur, visi, dan misi LPPM?

- **STATUS: sebagian dijawab** — 28 Nov 2026. Struktur **BPAK** (unit tempat magang) sudah terisi dari bagan di `out/example_report` → **D-30**, `SUPPORTED`. Bagan **LPPM** dan **struktur institusi** masih kosong karena tidak ada di repo maupun di laporan contoh. Visi/misi LPPM tetap memakai visi/misi institusi yang tersitasi (`@itpln:visi_dan_misi`); visi/misi BPAK sendiri tersedia di laporan contoh tetapi **belum dipakai** karena belum terverifikasi (lihat D-30).

- **Mengapa penting:** aset yang ada adalah BPAK; empat figure LPPM masih placeholder.
- **Bukti:** dokumen resmi LPPM, halaman tentang, wawancara, atau publikasi.
- **Opsi:** A. Dokumen resmi; B. Website; C. Tidak tersedia.
- **Default:** gunakan sumber publik yang bisa dikutip; jangan pakai file BPAK.
- **Pemilik:** LPPM/mahasiswa.
- **Memblokir:** Phase 2, 4, 6.

### Q-18 — Apakah entri bibliografi SINTA akan dikoreksi?

- **Mengapa penting:** dua entri berjudul sama; satu dipakai untuk klaim SINTA.
- **Bukti:** artikel asli, URL, metadata.
- **Opsi:** A. Koreksi judul; B. Ganti entri; C. Hapus klaim.
- **Default:** A.
- **Pemilik:** mahasiswa.
- **Memblokir:** Phase 5 (ringan).

### Q-19 — Bagaimana memperbaiki data supervisor?

- **Mengapa penting:** dua `lecture-id` sama; satu nama mungkin salah; typo “Insitut”.
- **Bukti:** data HR/Prodi.
- **Opsi:** A. Perbaiki ID; B. Kosongkan ID yang duplikat; C. Biarkan (tidak disarankan).
- **Default:** minta data yang benar; jangan mengarang NIP.
- **Pemilik:** mahasiswa/Prodi.
- **Memblokir:** Phase 1, 8.

### Q-20 — Apakah laporan perlu lampiran?

- **Mengapa penting:** Daftar Lampiran kosong; pembaca mungkin mengharapkan kuesioner/log book.
- **Bukti:** keputusan pembimbing; data yang tersedia.
- **Opsi:** A. Ya (kuesioner, log book, surat); B. Tidak.
- **Default:** A jika data tersedia; jika tidak, kosongkan dengan sadar.
- **Pemilik:** mahasiswa.
- **Memblokir:** Phase 8.

### Q-29 — Apakah artefak _wireframe_ benar-benar ada?

- **Mengapa penting:** Bab IV mengklim proses _wireframe_ tetapi tidak ada file _wireframe_ di repo; jika tidak ada, kalimat harus direvisi (bukan dibiarkan sebagai klaim tanpa bukti).
- **Bukti:** berkas _wireframe_ (PNG/PDF/`figcraft`), tangkapan layar, atau konfirmasi bahwa tahap itu dilakukan di atas kertas.
- **Opsi:** A. Ada artefak; B. Dilakukan tanpa disimpan digital; C. Tidak dilakukan.
- **Default:** tanyakan ke pengguna; status sementara `ASSUMPTION`.
- **Pemilik:** mahasiswa.
- **Memblokir:** Phase 4, 6.

## 3. P2 — Kualitas dan legalitas

### Q-21 — Apakah konten mirror boleh dipakai sebagai gambar/lampiran?

- **Mengapa penting:** mirror berisi konten pihak lain; hak cipta dan etika.
- **Bukti:** izin tertulis atau kebijakan fair use institusi.
- **Opsi:** A. Boleh dengan atribusi; B. Hanya kutipan teks; C. Tidak boleh.
- **Default:** B — kutipan singkat dengan sitasi, bukan reproduksi halaman penuh.
- **Pemilik:** mahasiswa.
- **Memblokir:** Phase 6.

### Q-22 — Apakah `AGENTS.md` akan di-commit?

- **Mengapa penting:** saat ini untracked; berisi konvensi repo.
- **Opsi:** A. Commit; B. Biarkan lokal; C. Hapus.
- **Default:** A setelah disetujui.
- **Pemilik:** user.
- **Memblokir:** Phase 8.

### Q-23 — Apakah `planning/` akan di-commit?

- **Mengapa penting:** dokumentasi audit vs artefak sementara.
- **Opsi:** A. Commit; B. Ignore; C. Arsip terpisah.
- **Default:** A — berguna sebagai jejak keputusan.
- **Pemilik:** user.
- **Memblokir:** Phase 8.

### Q-24 — Siapa yang menyetujui versi final?

- **Mengapa penting:** acceptance criteria Phase 8.
- **Bukti:** nama pembimbing/pejabat.
- **Opsi:** A. Pembimbing magang; B. Pembimbing lapangan; C. Keduanya + Kaprodi.
- **Default:** C.
- **Pemilik:** mahasiswa.
- **Memblokir:** Phase 8.

### Q-25 — Apakah ada tenggat resmi?

- **Mengapa penting:** menentukan urutan dan scope.
- **Bukti:** kalender akademik/surat.
- **Opsi:** A. Tanggal tertentu; B. Tidak ada.
- **Default:** prioritaskan Phase 1–2.
- **Pemilik:** mahasiswa.
- **Memblokir:** perencanaan.

### Q-26 — Bahasa laporan: Indonesia formal konsisten?

- **Mengapa penting:** ada campuran istilah Inggris (“design system”, “user experience”).
- **Opsi:** A. Indonesia dengan istilah teknis Inggris; B. Terjemahkan semua.
- **Default:** A, dengan glosarium.
- **Pemilik:** mahasiswa.
- **Memblokir:** Phase 4.

### Q-27 — Apakah “UI/UX” harus selalu ditulis “UI/UX”?

- **Mengapa penting:** titleize mengubah menjadi “Ui/Ux”.
- **Opsi:** A. Perbaiki show rule; B. Tulis ulang heading; C. Biarkan.
- **Default:** A/B.
- **Pemilik:** mahasiswa.
- **Memblokir:** Phase 5/7.

### Q-28 — Apakah data responden perlu persetujuan tertulis?

- **Mengapa penting:** etika penelitian; meskipun laporan magang, data manusia tetap sensitif.
- **Opsi:** A. Ada consent; B. Tidak ada (anonimkan).
- **Default:** B — anonimkan dan jangan simpan identitas.
- **Pemilik:** mahasiswa.
- **Memblokir:** Phase 2.

## 4. Triage

| Jika waktu terbatas | Kerjakan |
|---|---|
| 1 jam | Q-01, Q-02, Q-05 |
| 1 hari | Q-01..Q-05 + Q-07 + Q-09 |
| 1 minggu | Semua P0 + P1 |

## 5. Proses penutupan pertanyaan

1. Pilih pertanyaan dengan prioritas tertinggi.
2. Kumpulkan bukti (dokumen, tangkapan layar, konfirmasi tertulis).
3. Tulis jawaban di `05-decisions-log.md` dengan ID `D-xx`.
4. Perbarui status di dokumen ini menjadi `CLOSED` dan tambahkan tanggal.
5. Jika jawaban mengubah scope, perbarui `03-execution-roadmap.md`.
6. Jika jawaban tidak ditemukan, catat `DEFERRED` dan gunakan default yang sudah ditetapkan.
