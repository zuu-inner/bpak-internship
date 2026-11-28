# 03 — Execution Roadmap (Phase 0–8)

> **Tujuan:** mengubah temuan audit menjadi urutan kerja yang bisa dieksekusi, dengan dependensi dan kriteria penerimaan yang jelas.
> **Prinsip:** identitas dulu → bukti → desain → naskah → build → aset → QA → final.
> **Status:** `DONE`, `READY`, `BLOCKED`, `NOT STARTED`.
> **Batasan:** Phase 0 tidak mengimplementasikan apa pun. Phase 1+ hanya boleh dimulai setelah roadmap ini disetujui.

## 0. Ringkasan fase

| Fase | Nama | Tujuan singkat | Status | Dependensi | Output utama |
|---|---|---|---|---|---|
| 0 | Audit & ground truth | Memetakan repo, build, naskah, desain, mirror | `DONE` | — | 6 dokumen planning |
| 1 | Resolusi identitas & ruang lingkup | Memutuskan BPAK vs LPPM dan judul final | `BLOCKED` | Keputusan user + dokumen penempatan | Decision record + identity matrix |
| 2 | Pemulihan bukti | Mengumpulkan SUS, log book, wawancara, dokumen | `BLOCKED` | Phase 1 | Evidence pack |
| 3 | Rekonsiliasi artefak desain | Menetapkan sumber desain, palet, layar, prototipe | `READY` (inventaris) | Phase 1 (untuk penamaan) | Design inventory + token map |
| 4 | Remediasi naskah | Menulis ulang bagian yang tidak konsisten | `BLOCKED` | Phase 1–3 | `.typ` revisi |
| 5 | Perbaikan build & bibliografi | Build bersih tanpa workaround | `READY` | — | Build reproducible |
| 6 | Produksi aset visual | Mengganti 18 placeholder | `READY` setelah Phase 3 | Phase 3, 4 | Gambar + figure final |
| 7 | Consistency & quality gate | QA menyeluruh | `BLOCKED` | Phase 4–6 | QA report + fixes |
| 8 | Finalisasi & handover | PDF final + arsip | `BLOCKED` | Phase 7 | PDF final + handover |

### 0.1 Jalur kritis

```
Phase 0 ──► Phase 1 ──► Phase 2 ──┐
                │                 ├──► Phase 4 ──► Phase 7 ──► Phase 8
                └──► Phase 3 ──────┘         ▲
Phase 5 (paralel, bisa kapan saja) ───────────┘
Phase 6 (setelah 3 & 4) ──────────────────────┘
```

Phase 5 tidak menunggu siapa pun. Phase 3 bisa mulai inventaris sekarang, tetapi **klaim final** menunggu Phase 1. Phase 2 dan 3 bisa berjalan paralel setelah Phase 1.

## 1. Phase 0 — Audit & ground truth

| Field | Isi |
|---|---|
| **Nomor** | 0 |
| **Tujuan** | Memetakan kondisi repo, memverifikasi build, mengaudit naskah/desain/mirror, dan menetapkan ground truth |
| **Dasar** | Permintaan audit Phase 0; `AGENTS.md`; kondisi repo |
| **Aktivitas** | Baca semua sumber; jalankan build dengan workaround; audit PDF; audit FigCraft; audit mirror; audit script; validasi metadata; susun register |
| **File** | `planning/00`–`05`; tidak ada file sumber yang diubah |
| **Data yang dibutuhkan** | Akses repo; tidak ada data eksternal |
| **Dependensi** | — |
| **Output** | 6 dokumen planning + laporan audit |
| **Kriteria penerimaan** | Semua klaim diberi label; konflik utama teridentifikasi; build terbukti; tidak ada perubahan sumber |
| **Verifikasi** | `git status`; build 53 halaman; inspeksi FigCraft; inventaris mirror |
| **Risiko** | Mirror bukan situs live; FigCraft besar; PII |
| **Status** | `DONE` |
| **Fase berikutnya** | Phase 1 |

## 2. Phase 1 — Resolusi identitas & ruang lingkup

| Field | Isi |
|---|---|
| **Nomor** | 1 |
| **Tujuan** | Menetapkan satu identitas unit dan satu judul final, lalu memetakan semua tempat yang harus berubah |
| **Dasar** | C-01, C-07; GT-M-02/03/04; GT-N-08..20; U-01 |
| **Aktivitas** | 1) Kumpulkan surat penempatan/surat keterangan magang. 2) Wawancara singkat pembimbing: di unit mana mahasiswa ditempatkan, siapa yang menugaskan proyek LPPM, apakah BPAK terlibat. 3) Pilih Narasi A/B/C di `02-project-context.md`. 4) Tetapkan judul final (maks. 20 kata). 5) Buat identity matrix: setiap kemunculan BPAK/LPPM, lokasi, keputusan (ganti/pertahankan/jelaskan). 6) Catat di `05-decisions-log.md`. |
| **File** | `internship_report/metadata.json`; `pages/001-cover.typ`; `002-laporan_pelaksanaan.typ`; `003-lembar_pengesahan.typ`; `004-ucapan_terimakasih.typ`; `006-bab_2.typ`; `007-bab_3.typ`; `planning/05-decisions-log.md` |
| **Data yang dibutuhkan** | Surat penempatan; konfirmasi pembimbing; judul yang disetujui; keputusan apakah proyek BPAK/CMS pernah nyata |
| **Dependensi** | Phase 0 |
| **Output** | Decision record `D-xx`; identity matrix; daftar edit per file; judul final |
| **Kriteria penerimaan** | Hanya satu unit yang disebut sebagai tempat magang; setiap kemunculan BPAK punya keputusan; judul tidak memuat dua identitas yang bersaing; tidak ada `CONFLICT` identitas yang tersisa |
| **Verifikasi** | `grep -R "BPAK\|LPPM"` pada `.typ` dan `metadata.json`; review pembimbing; cek judul di cover/pengesahan |
| **Risiko** | Keputusan tertunda; pembimbing tidak sepakat; perubahan judul memicu perubahan Bab I/II; dokumen penempatan tidak ada |
| **Status** | `BLOCKED` — menunggu keputusan user dan dokumen |
| **Fase berikutnya** | Phase 2 dan Phase 3 (paralel) |

### 2.1 Skenario keputusan

| Skenario | Yang berubah | Beban kerja | Risiko |
|---|---|---|---|
| A: BPAK sebagai unit, LPPM sebagai objek | Tambah penjelasan penugasan lintas unit; pertahankan judul “untuk Mendukung Kebutuhan BPAK”; ganti aset/ucapan BPAK yang salah | Sedang | Narasi jadi lebih kompleks; harus dijelaskan dengan bukti |
| B: LPPM sebagai unit | Ganti metadata, cover, pengesahan, ucapan, Bab II 2.2.4, Bab III 3.1.2; hapus aset BPAK | Besar | Bertentangan dengan dokumen penempatan (jika ada) |
| C: Dua proyek | Pilih satu proyek utama; sisanya jadi konteks/lampiran | Besar | Bisa membingungkan pembaca; perlu alasan kuat |

**Rekomendasi awal:** jika surat penempatan menyebut BPAK, pilih A dan jelaskan hubungannya. Jika tidak ada surat dan pembimbing menyatakan LPPM, pilih B. Jangan memilih C tanpa bukti dua proyek.

## 3. Phase 2 — Pemulihan bukti

| Field | Isi |
|---|---|
| **Nomor** | 2 |
| **Tujuan** | Mengumpulkan bukti yang hilang agar Bab III–V tidak berisi `……` atau klaim tanpa dasar |
| **Dasar** | GT-N-16/17/18/24; U-02/03/04 |
| **Aktivitas** | 1) Inventaris file pribadi: kuesioner, Excel SUS, log book, foto, tangkapan layar, transkrip. 2) Rekonstruksi log book 13 baris: tanggal, kegiatan, output, bukti (path/link/foto). 3) Hitung ulang SUS dari data mentah; simpan rumus dan hasil. 4) Anonimkan responden (R1–R5), hapus nama/email/NIDN. 5) Kumpulkan bukti wawancara/pengamatan; jika tidak ada, tulis ulang sebagai “rencana” bukan “pelaksanaan”. 6) Buat evidence index. |
| **File** | `pages/007-bab_3.typ`; `pages/008-bab_4.typ`; `pages/009-bab_5.typ`; folder bukti baru (di-ignore) |
| **Data yang dibutuhkan** | Data mentah SUS; log book; transkrip/catatan; foto; dokumen pendukung |
| **Dependensi** | Phase 1 (agar tahu kegiatan mana yang relevan) |
| **Output** | Evidence pack; tabel SUS terisi; log book berbukti; daftar klaim yang harus dihapus |
| **Kriteria penerimaan** | Setiap `……` diganti data bersumber atau dihapus; 5 responden anonim; log book punya bukti untuk setiap baris; tidak ada angka yang tidak bisa dihitung ulang |
| **Verifikasi** | Hitung ulang SUS dengan rumus standar; sampling 3 baris log book; cek tidak ada PII |
| **Risiko** | Data tidak pernah ada; responden tidak dapat dihubungi; log book direkonstruksi dari ingatan (harus diberi label) |
| **Status** | `BLOCKED` — data belum tersedia; inventaris bisa mulai sekarang |
| **Fase berikutnya** | Phase 4 |

### 3.1 Aturan bukti

- Data yang direkonstruksi dari ingatan harus ditandai “rekonstruksi” dan tidak boleh dipresentasikan sebagai catatan asli.
- Jika SUS tidak punya data mentah, hapus tabel dan ganti dengan evaluasi kualitatif yang benar-benar dilakukan.
- Jangan mengisi `……` dengan angka contoh.
- Jangan menyimpan nama/email/NIDN di repo; gunakan kode responden.

## 4. Phase 3 — Rekonsiliasi artefak desain

| Field | Isi |
|---|---|
| **Nomor** | 3 |
| **Tujuan** | Menetapkan satu sumber kebenaran desain dan menyelaraskan klaim naskah dengan artefak |
| **Dasar** | C-02..C-06; GT-D-01..17; U-05/06 |
| **Aktivitas** | 1) Audit penuh 7 layar: nama, ukuran, section, CTA. 2) Ekstrak palet aktual (42 warna) dan tipografi; buat tabel token yang benar. 3) Audit interaction secara menyeluruh (bukan sampel): nav, tombol, card, tab, form. 4) Putuskan: apakah “design system” akan diformalkan (style/variable/component) atau klaim naskah yang dikualifikasi. 5) Jika ada file Figma, impor/ekspor dan bandingkan; jika tidak, ganti istilah “Figma” dengan “FigCraft” atau “alat desain”. 6) Buat peta layar → figure → caption. 7) Ekspor 7 layar ke PNG (untuk Phase 6). |
| **File** | `data/designs/lppm-website.figcraft` (read-only); `planning/03`; nanti `assets/images/` dan `pages/008-bab_4.typ` |
| **Data yang dibutuhkan** | Konfirmasi pemilik desain; link Figma (jika ada); izin ekspor |
| **Dependensi** | Phase 1 untuk penamaan; inventaris teknis bisa mulai sekarang |
| **Output** | Design inventory; token table; interaction audit; screen map; keputusan Figma/FigCraft; ekspor PNG |
| **Kriteria penerimaan** | 7 layar terdokumentasi; tabel palet naskah cocok dengan artefak; setiap figure punya layar sumber; klaim prototipe terbukti atau direvisi; tidak ada layer desain yang diubah tanpa izin |
| **Verifikasi** | `inspect_document`; `selection.colors`; `node.find`; screenshot; bandingkan tabel naskah vs token |
| **Risiko** | File 5.056 layer memperlambat audit; interaction tidak ada; ekspor besar; perubahan tak sengaja |
| **Status** | `READY` untuk inventaris; `BLOCKED` untuk klaim final |
| **Fase berikutnya** | Phase 4 dan Phase 6 |

### 4.1 Keputusan yang harus diambil di Phase 3

| Keputusan | Opsi | Dampak |
|---|---|---|
| Sumber desain | FigCraft saja / Figma saja / keduanya | Menentukan istilah di Bab III/IV |
| Design system | Formalkan style/variable/component / kualifikasi sebagai “panduan visual” | Menentukan klaim dan tabel |
| Palet | Pakai 42 warna aktual / defensikan palet tabel | Menentukan figure dan narasi |
| Prototipe | Audit penuh dan buat interaction / hapus klaim “interaktif” | Menentukan Bab IV/V |
| Layar | 7 layar / hanya 6 yang disebut laporan | Menentukan kelengkapan |

## 5. Phase 4 — Remediasi naskah

| Field | Isi |
|---|---|
| **Nomor** | 4 |
| **Tujuan** | Menulis ulang bagian yang tidak konsisten, tidak lengkap, atau tidak terbukti |
| **Dasar** | Phase 1–3; C-01..C-09; GT-N |
| **Aktivitas** | 1) Front matter: cover, pengesahan, ucapan, metadata. 2) Bab I: latar belakang, ruang lingkup, tujuan, jadwal, sistematika. 3) Bab II: sejarah, visi/misi, struktur, portofolio — pakai sumber LPPM, bukan BPAK. 4) Bab III: metode UCD, lokasi, log book, kendala. 5) Bab IV: teori, penerapan, desain, evaluasi. 6) Bab V: kesimpulan berbasis bukti. 7) Perbaiki sitasi dan istilah. 8) Jelaskan SIM-LPPM/SIMPELMAS jika relevan. |
| **File** | `pages/001`–`009`; `metadata.json`; `config.typ` (hanya jika perlu) |
| **Data yang dibutuhkan** | Identity matrix; evidence pack; design inventory |
| **Dependensi** | Phase 1, 2, 3 |
| **Output** | Naskah revisi yang konsisten |
| **Kriteria penerimaan** | 0 `……`; 0 placeholder; 0 konflik BPAK/LPPM; 0 klaim Figma yang tidak didukung; setiap angka punya sumber; struktur bab tetap sesuai pedoman |
| **Verifikasi** | Build; grep istilah; baca ulang per bab; bandingkan dengan register |
| **Risiko** | Scope creep; kehilangan suara penulis; pembimbing menolak perubahan besar; kelelahan |
| **Status** | `BLOCKED` |
| **Fase berikutnya** | Phase 5/6/7 |

### 5.1 Urutan penulisan yang disarankan

1. Metadata + cover + pengesahan (identitas).
2. Ucapan + Bab II 2.2.4 + Bab III 3.1.2 (sisa BPAK).
3. Bab III log book (bukti).
4. Bab IV desain + evaluasi (angka).
5. Bab V kesimpulan (turunan).
6. Bab I latar belakang (selaraskan dengan temuan).
7. Daftar Pustaka.

## 6. Phase 5 — Perbaikan build & bibliografi

| Field | Isi |
|---|---|
| **Nomor** | 5 |
| **Tujuan** | Build bersih dan reproducible tanpa salinan workaround |
| **Dasar** | GT-R-03/04; GT-B-01..08 |
| **Aktivitas** | 1) Ubah `main.typ:129` menjadi `#bibliography("../assets/cites/cites.bib")` (atau pindahkan file secara permanen). 2) Perbaiki entri `itpln:budaya_riset_dan_publikasi_ilmiah` agar judulnya benar. 3) Lengkapi `itpln:lppm`. 4) Hapus/pertahankan `typst_docs` dengan keputusan. 5) Jalankan build dari keadaan bersih. 6) Dokumentasikan perintah di `AGENTS.md`. |
| **File** | `internship_report/main.typ`; `assets/cites/cites.bib`; `AGENTS.md` |
| **Data yang dibutuhkan** | Tidak ada |
| **Dependensi** | — (bisa paralel) |
| **Output** | Build sukses tanpa workaround; bibliography akurat |
| **Kriteria penerimaan** | `typst compile --root . internship_report/main.typ` sukses dari clean state; 0 warning sitasi hilang; jumlah halaman wajar |
| **Verifikasi** | Hapus PDF, build ulang, bandingkan; cek Daftar Pustaka |
| **Risiko** | Path relatif berbeda di lingkungan lain; perubahan entri menggeser nomor sitasi |
| **Status** | `READY` |
| **Fase berikutnya** | Phase 7 |

## 7. Phase 6 — Produksi aset visual & pemetaan figure

| Field | Isi |
|---|---|
| **Nomor** | 6 |
| **Tujuan** | Mengganti 18 placeholder dengan gambar nyata dan merapikan penomoran |
| **Dasar** | GT-N-02/22/23; GT-D-04; Phase 3 |
| **Aktivitas** | 1) Ekspor 7 layar penuh + crop detail. 2) Pilih gambar untuk Bab II (struktur LPPM — butuh sumber baru), Bab III (proses/metode), Bab IV (desain + evaluasi). 3) Ganti `kFigPlaceholder` dengan `image(...)`. 4) Tulis caption yang menjelaskan, bukan mengulang judul. 5) Pastikan `figure.kind` benar. 6) Cek Daftar Gambar. 7) Optimalkan ukuran file. |
| **File** | `assets/images/` (baru); `pages/006`, `007`, `008`; `main.typ` (outline) |
| **Data yang dibutuhkan** | Ekspor desain; foto/struktur LPPM; izin |
| **Dependensi** | Phase 3; Phase 4 (teks yang merujuk figure) |
| **Output** | 18 gambar final; figure numbering rapi |
| **Kriteria penerimaan** | 0 “Placeholder gambar”; setiap figure dirujuk di teks; Daftar Gambar lengkap; tidak ada gambar BPAK yang salah konteks |
| **Verifikasi** | Build; hitung figure; buka PDF halaman demi halaman; cek outline |
| **Risiko** | Gambar terlalu besar; crop tidak konsisten; nomor bergeser; resolusi rendah |
| **Status** | `READY` setelah Phase 3 |
| **Fase berikutnya** | Phase 7 |

## 8. Phase 7 — Consistency & quality gate

| Field | Isi |
|---|---|
| **Nomor** | 7 |
| **Tujuan** | Memastikan seluruh dokumen konsisten, lengkap, dan layak diserahkan |
| **Dasar** | Semua fase sebelumnya |
| **Aktivitas** | 1) Terminology check: BPAK/LPPM, Figma/FigCraft, SIM-LPPM/SIMPELMAS, UI/UX. 2) Cross-reference check: “lihat Gambar X”, “Tabel Y”. 3) Numbering check: bab, subbab, figure, tabel. 4) Citation check: semua sitasi resolve, tidak ada duplikat. 5) Layout check: pengesahan, page break, heading, caption. 6) PDF metadata. 7) Daftar Isi/Tabel/Gambar/Lampiran. 8) Cek tidak ada PII. 9) Uji baca 10 menit oleh orang lain. |
| **File** | Semua file laporan |
| **Data yang dibutuhkan** | Naskah final |
| **Dependensi** | Phase 4, 5, 6 |
| **Output** | QA checklist; daftar perbaikan; PDF kandidat |
| **Kriteria penerimaan** | 100% checklist; 0 `……`; 0 placeholder; 0 konflik identitas/alat; semua daftar konsisten; pengesahan tidak terpecah |
| **Verifikasi** | Grep otomatis + inspeksi visual + build ulang |
| **Risiko** | Perubahan terlambat; kelelahan; halaman bergeser |
| **Status** | `BLOCKED` |
| **Fase berikutnya** | Phase 8 |

### 8.1 Checklist minimum

- [ ] Tidak ada “BPAK” yang tidak dijelaskan.
- [ ] Tidak ada “Figma” jika artefak bukan Figma.
- [ ] Tidak ada `……`.
- [ ] Tidak ada “Placeholder gambar”.
- [ ] Semua angka SUS bisa dihitung ulang.
- [ ] Semua figure punya caption dan rujukan.
- [ ] Semua tabel punya nomor dan rujukan.
- [ ] Daftar Pustaka akurat.
- [ ] Lembar Pengesahan satu halaman.
- [ ] Tidak ada PII.
- [ ] Build dari clean state sukses.

## 9. Phase 8 — Finalisasi & handover

| Field | Isi |
|---|---|
| **Nomor** | 8 |
| **Tujuan** | Menghasilkan PDF final, arsip sumber, dan catatan serah terima |
| **Dasar** | Phase 7 |
| **Aktivitas** | 1) Build final. 2) Set metadata PDF (judul/penulis) jika diinginkan. 3) Tanda tangan/pengesahan. 4) Arsipkan sumber + aset + bukti. 5) Update `AGENTS.md` dengan status final. 6) Commit/tag **hanya dengan izin**. 7) Serahkan PDF + tautan repo. |
| **File** | `internship_report/main.pdf`; `planning/`; `AGENTS.md` |
| **Data yang dibutuhkan** | Persetujuan pembimbing |
| **Dependensi** | Phase 7 |
| **Output** | PDF final; arsip; handover note |
| **Kriteria penerimaan** | PDF disetujui; build reproducible; tidak ada PII; git state sesuai keputusan |
| **Verifikasi** | Hash PDF; jumlah halaman; buka di viewer; cek metadata |
| **Risiko** | Perubahan mendadak; file hilang; PDF tidak terbaca di perangkat lain |
| **Status** | `BLOCKED` |
| **Fase berikutnya** | — (maintenance) |

## 10. Matriks dependensi

| Fase | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---|---|---|---|---|---|---|---|---|
| 0 | — | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ |
| 1 | | — | ✔ | ✔ | ✔ | | | | |
| 2 | | | — | | ✔ | | | | |
| 3 | | | | — | ✔ | | ✔ | | |
| 4 | | | | | — | | | ✔ | |
| 5 | | | | | | — | | ✔ | |
| 6 | | | | | | | — | ✔ | |
| 7 | | | | | | | | — | ✔ |
| 8 | | | | | | | | | — |

## 11. Definition of Ready / Done

### Definition of Ready (per fase)

- Tujuan dan output jelas.
- Data yang dibutuhkan tersedia atau ada rencana mendapatkannya.
- Dependensi selesai.
- Kriteria penerimaan terukur.
- Tidak ada keputusan identitas yang masih menggantung (khusus Phase 4+).

### Definition of Done (per fase)

- Output ada dan bisa diperiksa.
- Kriteria penerimaan terpenuhi.
- Verifikasi dilakukan dan dicatat.
- Risiko baru dicatat.
- Keputusan dicatat di `05-decisions-log.md`.
- Tidak ada PII atau artefak sementara yang tertinggal.

## 12. Change control

1. Perubahan di luar lingkup fase harus disetujui dan dicatat.
2. Perubahan yang mengubah identitas/judul harus kembali ke Phase 1.
3. Perubahan desain harus melalui Phase 3.
4. Perubahan angka evaluasi harus melalui Phase 2.
5. Tidak ada commit/push tanpa izin eksplisit.
6. Setiap build final harus dari clean state.

## 13. Estimasi relatif

| Fase | Estimasi | Catatan |
|---|---|---|
| 1 | 1–2 sesi | Tergantung dokumen dan keputusan |
| 2 | 2–4 sesi | Tergantung data yang ada |
| 3 | 2–3 sesi | File besar; audit interaction |
| 4 | 4–8 sesi | Bagian terbesar |
| 5 | 1 sesi | Perbaikan kecil |
| 6 | 2–3 sesi | Ekspor + crop + caption |
| 7 | 2–3 sesi | QA |
| 8 | 1 sesi | Final |

Estimasi ini relatif terhadap sesi kerja, bukan jam, dan akan berubah setelah Phase 1.
