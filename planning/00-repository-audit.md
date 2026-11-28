# 00 — Audit Repositori (Phase 0)

> **Status:** selesai untuk Phase 0. Dokumen ini adalah catatan forensik read-only.
> **Tanggal audit:** 28 November 2026
> **Branch / HEAD:** `main` / `7187d92 refactor: metadata values`
> **Status awal working tree:** hanya `?? AGENTS.md`
> **Mode:** tidak mengubah laporan, metadata, schema, script, atau FigCraft; tidak ada commit/push/PR.
> **Label bukti:** `VERIFIED`, `SUPPORTED`, `PROPOSED`, `ASSUMPTION`, `UNKNOWN`, `CONFLICT`.

## 0. Ringkasan eksekutif

Repositori ini adalah workspace magang, bukan aplikasi: satu laporan Typst, satu file desain FigCraft, tiga script Python one-off, dan data lokal yang sebagian besar di-ignore. Build laporan **berhasil** setelah bibliography diperbaiki/ditempkan, menghasilkan **53 halaman**. Namun laporan belum layak dikumpulkan: ada **18 placeholder gambar**, **25 sel `……`**, **13 penyebutan Figma** yang tidak didukung file Figma, **6 penyebutan BPAK** yang bertabrakan dengan isi utama LPPM, serta tabel SUS dan log book yang kosong.

Temuan paling serius bukan sekadar typo: bagian **Ucapan Terima Kasih** memiliki blok **104 kata yang identik** dengan `.temp/example_report.docx` (laporan BPAK mahasiswa lain), dan `assets/images/structure-organization.jpeg` **byte-identical** dengan `word/media/image2.jpeg` di docx tersebut. Artinya front matter dan satu aset masih membawa identitas proyek BPAK/CMS dari contoh laporan, sementara Bab I–V menulis proyek UI/UX website LPPM. Ini adalah **konflik identitas dan integritas konten**, bukan sekadar perbedaan istilah.

File desain `data/designs/lppm-website.figcraft` berisi **7 layar** (5 layar utama + 2 layar detail/direktori), **5.056 layer**, **22 gambar**, tetapi **0 style, 0 variable, 0 component, 0 instance**. Tidak ditemukan interaction prototipe pada sampel tombol/nav; pengaturan prototipe hanya `device: None`, `responsive: false`, kanvas 1280×720. Palet aktual memakai **42 warna solid**; **9 dari 10 token warna** di tabel laporan tidak ada di file desain.

## 1. Metadata audit

| Item | Nilai |
|---|---|
| Tanggal | 28 November 2026 |
| Branch | `main` |
| HEAD | `7187d92 refactor: metadata values` |
| Remote | `origin/main` |
| Tracked files | 20 |
| Status awal | `?? AGENTS.md` |
| Status akhir Phase 0 | `?? AGENTS.md`, `?? planning/` |
| Build tool | Typst 0.15.1 |
| PDF hasil verifikasi | 53 halaman, 839.685 byte (sementara, sudah dihapus) |
| FigCraft | `data/designs/lppm-website.figcraft`, dokumen “LLPM ITPLN” |
| Mode audit | read-only; build memakai salinan bibliography sementara |

## 2. Inventaris repositori

### 2.1 File tracked (20)

| Area | File |
|---|---|
| Root | `.gitignore` |
| Desain | `data/designs/lppm-website.figcraft` |
| Schema | `data/schema/metadata.schema.json` |
| Laporan | `internship_report/main.typ`, `config.typ`, `metadata.typ` |
| Layout/util | `internship_report/layout/grid.typ`, `internship_report/utils/strfmt.typ` |
| Halaman | `pages/001-cover.typ` … `pages/009-bab_5.typ` (9 file) |
| Script | `scripts/mirror_wordpress.py`, `scripts/scrape_simpelmas.py`, `scripts/unpack_docx.py` |

Tidak ada `README`, `requirements.txt`, test, linter, CI, atau package manifest.

### 2.2 Input lokal yang di-ignore tetapi wajib

| Path | Peran | Status |
|---|---|---|
| `internship_report/metadata.json` | data judul, mahasiswa, supervisor, organisasi | ada; valid terhadap schema |
| `assets/images/logo-itpln.png` | logo cover/front matter | ada |
| `assets/images/brand-itpln.png` | gambar logo di Bab II | ada |
| `assets/images/structure-organization.jpeg` | gambar struktur organisasi | ada; **BPAK**, tidak dipakai |
| `assets/cites/cites.bib` | bibliography | ada; 17 entri |
| `internship_report/slicing/*.pdf` | referensi scan untuk `kDebug` | ada 001–007, 010, 011; tidak ada 008/009 |
| `out/mirror/*` | mirror situs | ada 4 direktori |
| `notes/vision-and-mission.txt` | catatan visi/misi | ada; **BPAK** |
| `.temp/example_report.docx` | contoh format laporan | ada; laporan BPAK mahasiswa lain |

`.gitignore` menyembunyikan `*.pdf`, `*.png`, `*.jpg`, `*.jpeg`, `*.docx`, `metadata.json`, `simpelmas_cookies.json`, `.temp/`, `out/`, `dist/`, `assets/`, `notes/`.

## 3. Build dan PDF

### 3.1 Perintah dan hasil

```sh
typst compile --root . internship_report/main.typ
```

- Tanpa `--root .`, build gagal karena front matter mereferensikan `../../assets/images/...` dan keluar dari project root.
- Tanpa perbaikan bibliography, build gagal di baris terakhir: `#bibliography("assets/cites.bib")` mencari `internship_report/assets/cites.bib`, sedangkan file asli ada di `assets/cites/cites.bib`.
- Untuk verifikasi, file bibliography disalin sementara ke `internship_report/assets/cites.bib`; build berhasil, lalu salinan dan PDF dihapus.
- Perbaikan yang disarankan (belum diterapkan): ubah `main.typ` baris 129 menjadi `#bibliography("../assets/cites/cites.bib")`.

### 3.2 Statistik PDF hasil build sementara

| Metrik | Nilai |
|---|---|
| Halaman | 53 |
| Ukuran | 839.685 byte |
| `Placeholder gambar` | 18 |
| `……` | 25 |
| `Figma` | 13 |
| `SUS` | 10 |
| `Responden` | 6 |
| `BPAK` | 6 |
| `LPPM` | 166 |
| `SIMPELMAS` | 0 |
| `Daftar Isi` | ada (halaman 6) |
| `Daftar Tabel` | ada (halaman 8) |
| `Daftar Gambar` | ada (halaman 9) |
| `Daftar Lampiran` | ada (halaman 10), kosong |
| `DAFTAR PUSTAKA` | ada (halaman 53) |

PDF metadata: title/author/subject/keywords kosong; creator `Typst 0.15.1`.

### 3.3 Peta halaman penting

| Halaman | Isi | Catatan |
|---|---|---|
| 1 | Cover | Judul LPPM “untuk Mendukung Kebutuhan BPAK”; ejaan “INSITUT” |
| 2 | Laporan pelaksanaan | Periode 1 September – 21 Desember 2026 |
| 3–4 | Lembar Pengesahan | **terpecah 2 halaman**; halaman 4 hanya nama Kaprodi/NIP |
| 5 | Ucapan Terima Kasih | memuat proyek “Aplikasi Web Repository Dokumen dengan CMS” |
| 6–10 | Daftar Isi/Tabel/Gambar/Lampiran | Daftar Lampiran kosong |
| 11–18 | Bab I | Latar belakang, ruang lingkup, tujuan, jadwal, sistematika |
| 19–30 | Bab II | Profil LPPM, tetapi 2.2.4 berjudul BPAK |
| 31–37 | Bab III | Metode UCD, lokasi BPAK, log book `……` |
| 38–50 | Bab IV | Teori, penerapan, Figma, placeholder, SUS `……` |
| 51–52 | Bab V | Kesimpulan dan saran |
| 53 | Daftar Pustaka | 16 entri; metadata entri bermasalah |

### 3.4 Cacat layout yang terlihat

- **Lembar Pengesahan** halaman 3–4: blok tanda tangan Kaprodi terpisah ke halaman 4 hanya berisi satu nama dan NIP. Judul juga terduplikasi karena template menggabungkan nama organisasi + judul yang sudah memuat BPAK.
- **Halaman 44:** heading “Perancangan Desain Ui/Ux Pada Figma” — titleize mengubah “UI/UX” menjadi “Ui/Ux”.
- **Halaman 50:** tabel SUS seluruhnya `……`; placeholder grafik menyusul.
- **Halaman 35–36:** kolom “Bukti” log book seluruhnya `……`.
- **Halaman 25–28, 31, 42, 44–50:** 18 placeholder gambar.
- **Halaman 10:** Daftar Lampiran kosong; tidak ada attachment.

## 4. Audit naskah laporan

### 4.1 Identitas yang bertabrakan

| Lokasi | Teks/Perilaku | Bukti |
|---|---|---|
| Cover | “PERANCANGAN UI/UX WEBSITE LPPM ITPLN UNTUK MENDUKUNG KEBUTUHAN BAGIAN PENGEMBANGAN AKADEMIK (BPAK)” | PDF hlm. 1 |
| Metadata | `others.intership-organization.full-name` = “Bagian Pengembangan Akademik”; `short-name` = “BPAK” | `metadata.json` |
| Lembar Pengesahan | “LAPORAN PELAKSANAAN KERJA MAGANG DI BAGIAN PENGEMBANGAN AKADEMIK …” | PDF hlm. 3 |
| Ucapan Terima Kasih | “Seluruh staf Bagian Pengembangan Akademik (BPAK) … proyek pengembangan Aplikasi Web Repository Dokumen dengan Content Management System (CMS)” | `004-ucapan_terimakasih.typ` baris 57–58 |
| Bab II 2.2.4 | Heading “Portofolio BAGIAN PENGEMBANGAN AKADEMIK ITPLN”, isi tentang LPPM | PDF hlm. 24; `006-bab_2.typ` baris 149 |
| Bab III 3.1.2 | “Nama Instansi: Insitut Teknologi PLN (BAGIAN PENGEMBANGAN AKADEMIK)” | PDF hlm. 32 |
| Bab I–V | Seluruh isi utama menulis LPPM, bukan BPAK | 166 kemunculan “LPPM” vs 6 “BPAK” |

**Klasifikasi:** `CONFLICT`. Belum bisa diputuskan apakah proyek sebenarnya berada di BPAK (dan LPPM hanya objek) atau di LPPM (dan BPAK adalah sisa template). Keputusan ini memblokir hampir semua perbaikan berikutnya.

### 4.2 Indikasi kontaminasi template

- `.temp/example_report.docx` berisi 660 paragraf, 102 tabel, 12 section, 10 inline shape; 101.337 karakter / 13.959 kata.
- Blok **104 kata** Ucapan Terima Kasih laporan **identik** dengan docx tersebut (setelah normalisasi spasi). Ini bukan kemiripan frasa biasa; ini salinan berurutan.
- `assets/images/structure-organization.jpeg` (89.899 byte, SHA-256 prefix `943e1c28fcec146e`) **byte-identical** dengan `word/media/image2.jpeg` di docx.
- Docx berisi 106 kemunculan “BPAK”, 40 “Bagian Pengembangan Akademik”, 4 “Aplikasi Web Repository”, 49 “CMS”, **0 “LPPM”**.
- Gambar tersebut adalah struktur organisasi BPAK (Manager BPAK, Deputi Manager Pengembangan Kurikulum, Deputi Manager Sistem Pembelajaran), bukan LPPM.
- `notes/vision-and-mission.txt` juga berisi **Visi/Misi BPAK**, bukan LPPM.

**Klasifikasi:** `VERIFIED` untuk kemiripan/byte-identik; `CONFLICT` untuk kelayakan dipakai di laporan LPPM. Ini harus diselesaikan sebelum laporan dianggap aman secara integritas.

### 4.3 Bukti yang kosong

| Bagian | Kondisi | Dampak |
|---|---|---|
| Bab III log book | 13 baris tanggal/kegiatan, semua kolom Bukti `……` | Tidak ada bukti pelaksanaan |
| Bab IV evaluasi | Klaim wawancara, pengujian calon pengguna, pengamatan, masukan | Tidak ada catatan/transkrip/data |
| Bab IV SUS | 5 responden, skor/kategori `……`, rata-rata `……` | Klaim kuantitatif tidak bisa dipertahankan |
| Bab IV gambar | 12 gambar desain/evaluasi masih placeholder | Tidak ada bukti visual |
| Bab II struktur | 4 gambar struktur/portofolio masih placeholder | Tidak ada struktur LPPM |
| Bab V | “tujuan kegiatan magang dapat tercapai” | Tidak didukung data evaluasi |

### 4.4 Klaim yang perlu diverifikasi ulang

- “Website LPPM dikelola menggunakan sistem manajemen konten” — mirror menunjukkan WordPress 7.1.5 + WooCommerce 7.4.0 + WPBakery + Slider Revolution; `SUPPORTED`.
- “Struktur menu belum sepenuhnya menggambarkan pengelompokan informasi” — mirror homepage hanya punya menu Beranda/Tentang LPPM; `SUPPORTED` untuk mirror, tetapi tidak membuktikan seluruh situs live.
- “Keterbatasan sarana pencarian dan penyaringan” — homepage justru punya 2 form pencarian (`s`); tidak ada filter. Klaim “terbatas” `SUPPORTED`, klaim “tidak ada pencarian” akan `CONFLICT`.
- “Penyajian daftar penelitian dan pengabdian belum disertai halaman detail yang memadai” — mirror tidak memuat halaman riset/pengabdian sama sekali; `UNKNOWN` untuk situs live.
- “LPPM memiliki bidang penelitian, pengabdian, HKI/inkubasi, publikasi/penerbitan” — tidak ada sumber LPPM spesifik; `UNKNOWN`/`SUPPORTED` lemah.
- “Capaian SINTA Klaster Utama 2026” — ada sitasi, tetapi metadata bibliografi entri [3] salah judul; `SUPPORTED` dengan catatan.
- “Mahasiswa ditempatkan di unit pengelola sistem informasi dan website LPPM” — tidak ada surat/penempatan; `UNKNOWN`.
- “Studi pembanding LP2M UM” — mirror LP2M UM ada, tetapi laporan tidak menyebut/cite LP2M UM; `SUPPORTED` sebagai praktik, `UNKNOWN` sebagai sitasi.

## 5. Data lokal dan aset

### 5.1 Metadata

| Item | Nilai | Catatan |
|---|---|---|
| `version` | `0.1.0` | sesuai pola schema |
| `document.title` | “Perancangan UI/UX Website LPPM ITPLN untuk Mendukung Kebutuhan Bagian Pengembangan Akademik (BPAK)” | konflik identitas |
| `document.city/date` | Jakarta / `21-12-2026` | format D-M-YYYY |
| `student.degree/faculty/major` | S1 / Telematika Energi / Teknik Informatika | — |
| `supervisor` | 3 entri | role: Pembimbing Lapangan, Pembimbing Magang, Kepala Program Studi |
| Duplikasi `lecture-id` | 1 | dua supervisor memakai ID 10 karakter yang sama; schema tidak menjaga uniqueness |
| `others.intership-organization` | “Bagian Pengembangan Akademik” / “BPAK” | ejaan key memang `intership` (satu `n`) |
| `others.institute.full-name` | “Insitut Teknologi PLN” | typo; seharusnya “Institut” |
| `others.institute.short-name` | “ITPLN” | — |
| Periode | `1-9-2026` – `21-12-2026` | log book berakhir 27-11-2026 |
| `document.keywords` | tidak ada | opsional |

Validasi terhadap `data/schema/metadata.schema.json`: **VALID**. Schema mewajibkan `version`, `document`, `student`; `supervisor` opsional; tidak ada `additionalProperties: false`; tidak ada validasi uniqueness `lecture-id`.

### 5.2 Aset gambar

| File | Ukuran | Status |
|---|---:|---|
| `brand-itpln.png` | 277.978 | dipakai di Bab II (logo ITPLN) |
| `logo-itpln.png` | 64.490 | dipakai cover/front matter |
| `structure-organization.jpeg` | 89.899 | **BPAK**, tidak dipakai, byte-identical dengan docx contoh |

Tidak ada screenshot halaman website LPPM, screenshot desain, atau foto kegiatan. Semua figure desain memakai `kFigPlaceholder`.

### 5.3 Slicing

- Ada: `001.pdf`–`007.pdf`, `010.pdf`, `011.pdf`.
- Tidak ada: `008.pdf`, `009.pdf`.
- Referensi: `001`–`004` untuk front matter; `010` untuk Bab I–IV; `011` untuk Bab V.
- Semua referensi yang dipakai ada; `008/009` tidak direferensikan, jadi bukan build blocker, tetapi menunjukkan urutan scan referensi tidak lengkap.

### 5.4 Bibliography

- 17 entri; 16 dipakai; semua key yang dipakai resolve.
- `typst_docs` tidak dipakai.
- `itpln:student_research2` dan `itpln:budaya_riset_dan_publikasi_ilmiah` memiliki **judul yang sama** (“ITPLN Selenggarakan Student Research Kedua…”) meskipun URL berbeda; entri kedua seharusnya artikel SINTA.
- `itpln:lppm` tidak memiliki judul di entri (hanya nama lembaga/URL).
- Sitasi `@itpln:budaya_riset_dan_publikasi_ilmiah` dipakai untuk klaim SINTA di Bab II, tetapi judul entri menunjuk artikel Student Research; ini metadata error, bukan bukti klaim salah.
- 16 entri muncul di Daftar Pustaka; entri [2] dan [3] tampil dengan judul identik.

## 6. Audit FigCraft

File: `data/designs/lppm-website.figcraft` (dokumen “LLPM ITPLN”, 1 page “Page 1”).

| Metrik | Nilai |
|---|---|
| Layer total | 5.056 |
| Gambar | 22 |
| Style | 0 |
| Variable | 0 |
| Component | 0 |
| Instance | 0 |
| Text layer | 1.404 |
| Button (nama mengandung “Button”) | 131 |
| Warna solid unik | 42 |
| Lebar frame | 1.280 |
| Tinggi frame | 3.965–6.605 |
| Prototype device | `None` |
| Prototype responsive | `false` |
| Prototype custom size | 1280×720 |

### 6.1 Layar

| Layar | ID | Ukuran | Isi utama |
|---|---|---:|---|
| Beranda | 3 | 1280×4297,75 | Hero + search, featured innovation, directory tabs, announcements, partners, CTA, stats |
| Riset & Pengabdian | 582 | 1280×5350,75 | Hero, dua pilar, 4 CoE, workflow SIM-LPPM, showcase, quick access, CTA |
| Prototipe & Produk Inovasi | 1227 | 1280×4684 | Showroom grid, partnership workflow, filter/scope controls |
| Mitra & Konsorsium | 1969 | 1280×6605,25 | Skema kolaborasi, direktori mitra, konsorsium, alur pengajuan, formulir |
| Pengumuman | 2857 | 1280×4526 | Spotlight call, feed 70/30, search/category filter, CTA |
| Detail Repositori & Open Access Viewer | 3577 | 1280×5058,75 | Header paper, metric strip, body 70/30, commercialization CTA |
| Direktori Riset & Pengabdian | 4295 | 1280×3965 | Banner, body, SIM-LPPM CTA, search/tabs/sort |

Layar 3577 dan 4295 berada dalam group `Detail Riset& Penelitian` (id 3576). Jadi total **7 layar**, bukan 6 seperti daftar halaman di Bab IV.

### 6.2 Warna

42 warna solid; yang paling dominan:

| Warna | Target | Catatan |
|---|---:|---|
| `#00236F` | 457 | brand/primary gelap |
| `#FFFFFF` | 449 | surface |
| `#444651` | 439 | teks nav/body |
| `#64748B` | 279 | muted |
| `#006398` | 235 | aksen biru |
| `#EAEDFF` | 109 | teks hero |
| `#131B2E` | 109 | heading gelap |
| `#10B981` | 104 | success |
| `#F2F3FF` | 95 | surface blue |
| `#F1F5F9` | 69 | surface soft |
| `#5BB8FE` | 42 | aksen terang |
| `#172554` | 25 | hero background |
| `#FAF8FF` | 20 | page background |

Tabel palet di Bab IV memakai `#002a78`, `#001f61`, `#45d48a`, `#0d2b6b`, `#596273`, `#7d8493`, `#f8f8ff`, `#f1f3ff`, `#e7e9f3`; **9 dari 10 nilai tidak ditemukan** di file desain. Hanya `#FFFFFF` yang cocok. Ini `CONFLICT` antara tabel dan artefak desain.

### 6.3 Tipografi dan ikon

- `Plus Jakarta Sans` terverifikasi pada hero (48/18 px), nav (14 px), body (12–14 px).
- `JetBrains Mono` muncul pada label kecil (“RESEARCH LABORATORIES”, 12 px).
- Tidak ditemukan text layer dengan font `Material Symbols Outlined`; ikon pencarian di search component adalah `VECTOR`. Klaim “ikon menggunakan Material Symbols Outlined” **belum terbukti**; bisa jadi ikon vektor, bukan font.
- Tidak ditemukan teks “Lorem”; tidak ada lorem ipsum.

### 6.4 Prototipe dan komponen

- `node.find type COMPONENT` → 0; `INSTANCE` → 0.
- `proto.settings` → device `None`, responsive `false`, custom 1280×720; tidak ada flow yang terdeteksi.
- Sampel `Submit Button` (id 35), `Button` (id 1367), nav `Link` (id 568) tidak memiliki `interactions`.
- Tidak ditemukan interaction pada struktur yang diperiksa. Klaim “prototipe interaktif yang menghubungkan antar halaman” **belum terbukti** untuk file ini.
- Tidak ada frame mobile/tablet; semua layar 1280 px. Ini konsisten dengan saran Bab V yang menyebut pengujian berbagai ukuran layar sebagai pekerjaan lanjutan, tetapi tidak konsisten dengan klaim prototipe “siap dioperasikan”.

### 6.5 Konten SIM-LPPM

Ada 24 text node yang menyebut `SIM-LPPM`, termasuk workflow penelitian/pengabdian dan CTA “Institutional Action Banner (SIM-LPPM Portal CTA)”. Laporan **tidak pernah** menyebut SIM-LPPM (0 kemunculan) dan tidak menjelaskan hubungannya dengan SIMPELMAS. Ini gap konten yang perlu diputuskan.

## 7. Mirror dan SIMPELMAS

### 7.1 `out/mirror/lppm-itpln`

| Metrik | Nilai |
|---|---|
| File | 112 |
| Ukuran | 4.928.938 byte |
| HTML | 8 |
| CMS | WordPress 7.1.5 |
| Plugin | WooCommerce 7.4.0, WPBakery, Slider Revolution, Contact Form 7, Booked, STM Configurations, STM GDPR |
| Tema | Pearl |
| Menu utama | Beranda, Tentang LPPM |
| Form | 2 form `GET` dengan input `s` (search) |
| News | `/news/` → “Nothing found” |
| Tentang | `/tentang/` → hanya “Tes Gambar Pada Page” |
| Halaman riset/pengabdian | tidak ada di mirror |

**Klasifikasi:** `VERIFIED` untuk isi mirror; `UNKNOWN` untuk kondisi situs live di luar mirror. Jangan menyimpulkan “situs live tidak punya halaman riset” hanya dari mirror.

### 7.2 `out/mirror/lp2m-um`

| Metrik | Nilai |
|---|---|
| File | 101 |
| Ukuran | 10.615.036 byte |
| HTML | 32 |
| CMS | WordPress 7.1.5 |
| Tema | Divi 5.14.0 |
| Menu | Profil, Tujuan, Visi dan Misi, Profil LP2M, Personil, Pusat-Pusat, Hasil Penelitian & Pengabdian, Daftar Penelitian, Daftar Pengabdian, Download, Seminar, Pengumuman, Berita, Direktori Kepakaran, EQUITY, Hibah Eksternal |
| Daftar Penelitian | daftar unduhan SK per tahun 2015–2026, bukan daftar entri riset dengan detail |
| Daftar Pengabdian | daftar unduhan SK per tahun 2015–2026 |
| Form search | tidak ada `<form>` di homepage; ada link `/?s=` |

Mirror ini berguna sebagai **benchmark struktur informasi**, bukan bukti bahwa LPPM ITPLN harus meniru semua fitur. Catatan: halaman daftar LP2M UM juga tidak memiliki detail entri riset; klaim “LP2M UM punya repositori detail” tidak boleh dibuat tanpa bukti.

### 7.3 `out/mirror/lp2m`

| Metrik | Nilai |
|---|---|
| File | 478 |
| Ukuran | 313.199.281 byte |
| HTML | 122 |
| Isi | Mirror penuh LP2M UM: berita, kategori, pusat, panduan, seminar, profil, daftar penelitian/pengabdian, WP REST JSON |

Ini korpus pembanding yang lebih kaya; gunakan untuk studi literatur/benchmark, bukan untuk mengklaim kondisi LPPM ITPLN.

### 7.4 `out/mirror/simpelmas`

| Metrik | Nilai |
|---|---|
| File | 13 |
| Ukuran | 2.312.733 byte |
| HTML | 2 (`index.html`, `pages/reviewer-assessment.html`) |
| Download berhasil | 10 |
| Gagal | 66 (semua 404) |
| Endpoint unik | 20 |
| Halaman | login/registrasi/reset SPA, form penilaian reviewer |

`out/analysis/simpelmas/endpoints.json` mencatat `super-admin.php?action=list_accounts` dan `accounts.csv` berisi nama/email/NIDN. **File tersebut tidak dibaca, tidak disalin, dan tidak boleh dimasukkan ke laporan/planning.** `SIMPELMAS` tidak muncul di laporan (0 kemunculan); hubungan dengan `SIM-LPPM` di desain masih `UNKNOWN`.

## 8. Audit script

| Script | Perilaku | Risiko |
|---|---|---|
| `scripts/mirror_wordpress.py` | Target `https://lp2m.um.ac.id/` → `out/mirror/lp2m`; `https://lppm.itpln.ac.id/` → `out/mirror/lppm` | Direktori aktual adalah `lp2m-um`, `lppm-itpln`, dan `lp2m` (mirror penuh). Menjalankan ulang akan menulis/merge ke nama yang berbeda, bukan memperbarui mirror yang ada. |
| `scripts/scrape_simpelmas.py` | Crawl SPA, ekstrak endpoint, di akhir memanggil `api/super-admin.php?action=list_accounts` dan menulis `accounts.csv` | PII (nama, email, NIDN). Jangan dijalankan tanpa izin eksplisit. |
| `scripts/unpack_docx.py` | Ekstrak `.temp/example_report.docx` ke `out/example_report/`, salin gambar ke `assets/images/` | Dapat menimpa/menambah aset; sumber adalah laporan mahasiswa lain. |

Tidak ada `requirements.txt`; dependensi yang terlihat: `pandas`, `urllib3`, `beautifulsoup4`/`lxml` (untuk audit ini), Python 3.10+.

## 9. Git dan kebersihan

- Tidak ada commit, push, PR, atau perubahan konfigurasi MCP.
- `AGENTS.md` dibuat di root, 59 baris, masih `??` (untracked).
- `planning/` seluruhnya baru dan untracked.
- Salinan bibliography sementara, PDF hasil build, log compile, dan PNG audit sudah dihapus.
- `internship_report/assets/` (direktori buatan audit) sudah dihapus.
- Working tree akhir Phase 0: `?? AGENTS.md`, `?? planning/`.

## 10. Temuan kritis (ringkas)

| ID | Temuan | Klasifikasi | Dampak |
|---|---|---|---|
| K-01 | Identitas BPAK vs LPPM bercampur di cover, pengesahan, ucapan, Bab II, Bab III | `CONFLICT` | Memilih salah satu mengubah judul, metadata, front matter, dan sebagian Bab I–III |
| K-02 | Ucapan Terima Kasih 104 kata identik dengan docx contoh; aset org chart byte-identical | `VERIFIED` / `CONFLICT` | Risiko integritas/plagiarisme; harus diganti |
| K-03 | 18 placeholder gambar, 25 `……`, SUS dan log book kosong | `VERIFIED` | Laporan belum lengkap dan klaim tidak terbukti |
| K-04 | 13 klaim “Figma”, tetapi artefak desain adalah FigCraft; tidak ada file/prototipe Figma | `CONFLICT` / `UNKNOWN` | Klaim alat dan prototipe tidak konsisten |
| K-05 | 9 dari 10 token palet laporan tidak ada di desain | `CONFLICT` | Tabel design system menyesatkan |
| K-06 | Tidak ada component/instance/interaction di FigCraft | `SUPPORTED` | Klaim “design system” dan “prototipe interaktif” perlu dikualifikasi |
| K-07 | Mirror LPPM hanya 8 HTML; menu 2 item; news kosong; tentang placeholder | `VERIFIED` (mirror) | Bukti kondisi situs lama terbatas; jangan overclaim |
| K-08 | Metadata: `Insitut`, duplicate `lecture-id`, org BPAK | `VERIFIED` | Perlu perbaikan data sebelum build final |
| K-09 | Bibliography: 2 entri judul sama, 1 entri tanpa judul | `VERIFIED` | Daftar Pustaka tidak akurat |
| K-10 | `structure-organization.jpeg` dan `notes/vision-and-mission.txt` adalah BPAK | `VERIFIED` | Tidak bisa dipakai untuk LPPM tanpa penggantian |

## 11. Keterbatasan audit

- Mirror bukan situs live; ketiadaan halaman di mirror tidak membuktikan ketiadaan di situs live.
- Tidak ada akses ke file Figma, link prototipe, akun Figma, atau riwayat desain.
- Tidak ada data SUS, transkrip wawancara, log book, atau bukti kegiatan.
- Tidak ada surat penempatan/surat keterangan magang; identitas unit tidak bisa dipastikan dari dokumen resmi.
- `accounts.csv` sengaja tidak dibaca; data PII tidak diverifikasi.
- FigCraft diperiksa melalui tool, bukan dengan membongkar file zip sebagai teks.
- Build verifikasi memakai salinan bibliography sementara; bukan build final.
- Tidak ada commit/push, sehingga riwayat perubahan tidak bisa dianalisis lebih jauh.
