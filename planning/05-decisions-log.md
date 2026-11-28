# 05 — Decisions Log

> **Tujuan:** mencatat setiap keputusan yang memengaruhi audit dan implementasi, sehingga tidak ada keputusan yang hilang atau diulang.
> **Aturan:** keputusan yang sudah dicatat tidak boleh diubah diam-diam; buat keputusan baru yang menggantikan (`supersedes`).
> **Status:** `DECIDED`, `PENDING`, `DEFERRED`, `SUPERSEDED`.

## 1. Keputusan yang sudah diambil (Phase 0)

| ID | Tanggal | Keputusan | Alasan | Bukti/dampak | Status |
|---|---|---|---|---|---|
| D-01 | 28 Nov 2026 | Phase 0 bersifat **read-only**; tidak ada implementasi | Audit harus mendahului perubahan agar tidak merusak bukti | Tidak ada file sumber yang diubah; `git status` bersih selain `AGENTS.md` dan `planning/` | `DECIDED` |
| D-02 | 28 Nov 2026 | Setiap klaim diberi label `VERIFIED`/`SUPPORTED`/`PROPOSED`/`ASSUMPTION`/`UNKNOWN`/`CONFLICT` | Membedakan fakta dan dugaan | `01-ground-truth-register.md` | `DECIDED` |
| D-03 | 28 Nov 2026 | **Tidak** menjalankan ulang `scrape_simpelmas.py` atau endpoint `list_accounts` tanpa izin eksplisit | Endpoint menghasilkan PII; crawl ulang bisa memperbesar paparan | Script tidak dijalankan; `accounts.csv` tidak dibaca | `DECIDED` |
| D-04 | 28 Nov 2026 | Tidak menyalin/menampilkan nama, email, NIDN, atau isi `accounts.csv` | Perlindungan data pribadi | Tidak ada PII di planning/laporan | `DECIDED` |
| D-05 | 28 Nov 2026 | Memakai direktori mirror aktual: `out/mirror/lppm-itpln`, `lp2m-um`, `lp2m`, `simpelmas` | Nama di script berbeda dari kenyataan | Audit tidak salah alamat | `DECIDED` |
| D-06 | 28 Nov 2026 | FigCraft adalah artefak desain aktual; klaim “Figma” dianggap `CONFLICT`, bukan otomatis salah | Mungkin ada Figma yang tidak tersedia; bukti belum cukup untuk menyimpulkan | `01` C-02; `04` Q-05/Q-06 | `DECIDED` |
| D-07 | 28 Nov 2026 | Build diverifikasi dengan salinan bibliography sementara; **tidak** mengubah `main.typ` | Menjaga read-only sambil membuktikan build | PDF 53 halaman; salinan dihapus | `DECIDED` |
| D-08 | 28 Nov 2026 | `AGENTS.md` dibuat di root, tetap untracked | Mendokumentasikan konvensi repo | 59 baris; `?? AGENTS.md` | `DECIDED` |
| D-09 | 28 Nov 2026 | File baru hanya di `planning/`; tidak ada file laporan/desain/script baru | Batasan Phase 0 | `git status` | `DECIDED` |
| D-10 | 28 Nov 2026 | Mirror dianggap **beku** (frozen evidence), bukan situs live | Menghindari crawl ulang dan overclaim | `01` GT-W-14 | `DECIDED` |
| D-11 | 28 Nov 2026 | Aset BPAK (`structure-organization.jpeg`, `notes/vision-and-mission.txt`) **tidak** dipakai untuk LPPM | Terbukti BPAK dan byte-identical dengan docx contoh | `01` GT-N-10/11/12 | `DECIDED` |
| D-12 | 28 Nov 2026 | Konflik identitas BPAK vs LPPM **tidak diputuskan** di Phase 0 | Keputusan harus berdasarkan dokumen penempatan, bukan tebakan | `04` Q-01 | `DECIDED` (untuk menunda) |
| D-13 | 28 Nov 2026 | Tidak ada commit, push, PR, atau perubahan konfigurasi MCP | Batasan Phase 0 | Riwayat git tidak berubah | `DECIDED` |
| D-14 | 28 Nov 2026 | Laporan audit akhir ditulis dalam bahasa Indonesia | Permintaan user | Akan diserahkan setelah planning | `DECIDED` |
| D-15 | 28 Nov 2026 | Roadmap memakai fase 0–8 dengan gerbang identitas di Phase 1 | Konflik identitas memblokir hampir semua pekerjaan | `03-execution-roadmap.md` | `DECIDED` |
| D-16 | 28 Nov 2026 | **Unit magang = BPAK**; LPPM adalah objek perancangan | Konfirmasi langsung pengguna; tidak ada surat penempatan | Front matter BPAK dipertahankan; Bab II/III diselaraskan; status bukti `SUPPORTED` | `DECIDED` |
| D-17 | 28 Nov 2026 | Tidak ada surat penempatan; bukti unit = pernyataan pengguna | Dokumen resmi tidak tersedia | Perlu konfirmasi tertulis pembimbing agar menjadi `VERIFIED` | `DECIDED` |
| D-18 | 28 Nov 2026 | Ucapan Terima Kasih ditulis ulang; klaim proyek CMS dihapus | Proyek adalah UI/UX LPPM, bukan CMS; blok 104 kata identik dengan docx contoh | `004-ucapan_terimakasih.typ` direvisi; build sukses | `DECIDED` |
| D-19 | 28 Nov 2026 | Judul saat ini dipertahankan sementara | Judul sudah memuat LPPM (objek) dan BPAK (unit); perubahan menunggu pembimbing | Cover, pengesahan, dan metadata konsisten | `DECIDED` (sementara) |
| D-20 | 28 Nov 2026 | **Alat desain = FigCraft**; semua istilah “Figma” diganti | Konfirmasi pengguna; satu-satunya artefak adalah `lppm-website.figcraft` | 13 klaim Figma diganti di 5 file; 0 “Figma” di PDF; entri `figma_docs` dihapus dari bib | `DECIDED` |
| D-21 | 28 Nov 2026 | Data SUS **tidak ada** → tabel SUS dihapus, evaluasi disebut kualitatif | Tidak ada data mentah; lisensi riset tidak mendukung angka yang tidak terhitung | `008-bab_4.typ` direvisi; `sauro2016quantifying` tetap dipakai sebagai teori, bukan hasil | `DECIDED` |
| D-22 | 28 Nov 2026 | Log book **tanpa bukti per baris** → kolom Bukti dihapus, tabel direkam ulang sebagai rekap | Tidak ada dokumen pendukung; 25 `……` dihilangkan semuanya | `007-bab_3.typ`; 0 `……` di seluruh PDF | `DECIDED` |
| D-23 | 28 Nov 2026 | Riset pengguna **dilakukan tanpa catatan** → klaim dikualifikasi sebagai komunikasi informal | Konfirmasi pengguna; tidak ada transkrip/foto/riwayat wawancara | “wawancara” → “komunikasi informal dengan pembimbing lapangan” | `DECIDED` |
| D-24 | 28 Nov 2026 | Evaluasi = **review internal**, bukan pengujian terstruktur | Tidak ada data pengujian calon pengguna | Bab IV 4.2.5 ditulis ulang; aksen “review bersama pembimbing” | `DECIDED` |
| D-25 | 28 Nov 2026 | Design system **tidak diformalkan** di FigCraft; disebut pedoman tertulis | FigCraft: 0 style, 0 variable, 0 component | Pernyataan eksplisit di `008-bab_4.typ` — klaim tidak dilebihkan | `DECIDED` |
| D-26 | 28 Nov 2026 | Palet laporan **ditimpa** oleh warna asli FigCraft | 9 dari 10 nilai lama tidak ada di artefak | Tabel 4.2 memakai 11 token asli: `#00236F`, `#172554`, `#006398`, `#10B981`, `#F59E0B`, `#131B2E`, `#64748B`, `#FFFFFF`, `#FAF8FF`, `#F2F3FF`, `#E2E7FF` | `DECIDED` |
| D-27 | 28 Nov 2026 | **Prototipe interaktif tidak diklaim**; FigCraft tidak membawa interaction | Audit node: 0 `interactions` pada seluruh frame | Bocaan 10 baris diganti “penyusunan alur navigasi” | `DECIDED` |
| D-28 | 28 Nov 2026 | 7 layar FigCraft **diekspor** sebagai gambar dan dipotong menjadi 18 bagian | Layar panjang 1304×3900–6600 px; potong menjaga keterbacaan | `scripts/slice_design_screens.py` + `assets/images/lppm-*.png` (gitignored) | `DECIDED` |
| D-29 | 28 Nov 2026 | Nama layar ke-6/7 dipisah sesuai artefak | Grup “Detail” berisi 2 frame berbeda | “Detail Repositori & Open Access Viewer” + “Direktori Riset & Pengabdian” | `DECIDED` |
| D-30 | 28 Nov 2026 | Bagan struktur BPAK dari `out/example_report` **dipakai**, sisanya tidak | Laporan contoh (mahasiswa lain) hanya sah sebagai acuan format; satu-satunya materi institusional di dalamnya adalah bagan + deskripsi unit BPAK — unit tempat magang kita (D-16) | Gambar 2.5 terisi dari `assets/images/bpak-struktur-organisasi.jpeg`; status bukti `SUPPORTED` (sumber sekunder, bukan dokumen resmi) | `DECIDED` |
| D-31 | 28 Nov 2026 | 5 gambar lain di `out/example_report` **ditolak** | `image3.jpg` (bagan alir CMS), `image4.jpeg` (UML), `image5.jpeg` (arsitektur), `image6/image7.jpeg` (ERD) adalah artefak proyek CMS mahasiswa lain, bukan proyek magang ini | Tidak dipakai;encegahin klaim CMS yang sudah dihapus di D-18 | `DECIDED` |
| D-32 | 28 Nov 2026 | Foto dan nama tiga staf BPAK tetap ada di bagan | Bagan bersifat institusional dan mencerminkan unit tempat magang; nama “Dody” sudah ada di lembar pengesahan | Ditandai untuk konfirmasi pengguna; bila pembimbing ingin disamarkan, bagan bisa diproses ulang | `DECIDED` (menunggu konfirmasi) |

## 2. Keputusan yang menunggu (belum boleh dianggap final)

| ID | Pertanyaan | Opsi | Rekomendasi | Pemilik | Memblokir |
|---|---|---|---|---|---|
| PD-01 | Unit magang: BPAK, LPPM, atau dua unit? | A/B/C | Ikuti surat penempatan; jika tidak ada, konfirmasi tertulis pembimbing | Mahasiswa + pembimbing lapangan | Phase 1, 2, 4 |
| PD-02 | Judul final | A/B/C | Jika PD-01 = BPAK → A; jika LPPM → B | Mahasiswa + pembimbing magang | Phase 1, 4 |
| PD-03 | Alat desain: Figma, FigCraft, atau keduanya? | A/B/C | FigCraft, kecuali ada file/link Figma | Mahasiswa | Phase 3, 4 |
| PD-04 | Data SUS: pakai, rekonstruksi, atau hapus? | A/B/C | Hapus jika tidak ada data mentah | Mahasiswa | Phase 2, 4 |
| PD-05 | Design system: formalkan atau kualifikasi? | A/B/C | Kualifikasi sebagai panduan visual | Mahasiswa + pembimbing | Phase 3, 4 |
| PD-06 | Palet: tabel laporan atau warna FigCraft? | A/B/C | Warna FigCraft | Mahasiswa | Phase 3, 4 |
| PD-07 | Layar ke-7: masukkan atau keluarkan? | A/B | Masukkan | Mahasiswa | Phase 3, 4, 6 |
| PD-08 | SIM-LPPM vs SIMPELMAS: jelaskan atau biarkan? | A/B/C | Biarkan istilah desain; jangan mengarang hubungan | LPPM/mahasiswa | Phase 4 |
| PD-09 | Commit `AGENTS.md` dan `planning/`? | A/B/C | Commit setelah disetujui | User | Phase 8 |
| PD-10 | Siapa penyetuju final? | A/B/C | Pembimbing magang + lapangan + Kaprodi | Mahasiswa | Phase 8 |

**Status:** PD-01 dijawab lewat **D-16** (BPAK). PD-02 dijawab sementara lewat **D-19**. PD-03 dijawab lewat **D-20** (FigCraft). PD-04 dijawab lewat **D-21** (hapus tabel SUS). PD-05 dijawab lewat **D-25** (kualifikasi, tidak diformalkan). PD-06 dijawab lewat **D-26** (pakai warna FigCraft). PD-07 dijawab lewat **D-29** (8 layar: 6 frame + 2 frame dalam grup). PD-08 tetap terbuka (SIM-LPPM/SIMPELMAS tidak dijelaskan). PD-09/PD-10 menunggu Phase 8.

## 3. Keputusan yang ditunda dengan sadar

| ID | Hal | Alasan ditunda | Kapan ditinjau |
|---|---|---|---|
| DD-01 | ~~Mengganti semua istilah “Figma”~~ | **Selesai** via D-20 | — |
| DD-02 | ~~Menghapus/menulis ulang Ucapan Terima Kasih~~ | **Selesai** via D-18 | — |
| DD-03 | Menghapus aset BPAK dari repo | Aset di-ignore; bisa disimpan sebagai arsip | Phase 6 |
| DD-04 | Memformalkan style/variable/component FigCraft | Menunggu PD-05 | Phase 3 |
| DD-05 | Menambah lampiran | Menunggu Q-20 | Phase 8 |
| DD-06 | Memperbaiki `main.typ` bibliography | Phase 0 read-only | Phase 5 |

## 4. Format keputusan baru

Setiap keputusan baru harus memuat:

```md
### D-xx — <judul singkat>

- **Tanggal:** DD MMM YYYY
- **Konteks:** mengapa keputusan ini perlu
- **Opsi yang dipertimbangkan:** A/B/C
- **Keputusan:** yang dipilih
- **Alasan:** bukti yang mendukung
- **Konsekuensi:** file/bab yang terpengaruh
- **Verifikasi:** cara membuktikan keputusan diterapkan
- **Status:** DECIDED
- **Menggantikan:** D-yy (jika ada)
```

## 5. Aturan supersession

1. Keputusan lama tidak dihapus; statusnya menjadi `SUPERSEDED`.
2. Keputusan baru harus menyebut ID yang digantikan.
3. Jika keputusan mengubah identitas/judul, Phase 1 harus diulang.
4. Jika keputusan mengubah data evaluasi, Phase 2 harus diulang.
5. Jika keputusan mengubah desain, Phase 3 dan 6 harus ditinjau.

## 6. Jejak keputusan Phase 0

| Waktu | Tindakan | Hasil |
|---|---|---|
| Awal sesi | Inventaris git dan file | Baseline `7187d92`; hanya `AGENTS.md` untracked |
| Audit build | Build tanpa `--root`, lalu dengan `--root` | Membuktikan `--root .` wajib |
| Audit bibliography | Build gagal; salinan sementara | Membuktikan bug path |
| Audit metadata | Validasi schema | VALID, tetapi ada duplikasi/typo |
| Audit naskah | Baca semua `.typ` + PDF | Menemukan konflik BPAK/LPPM, placeholder, `……` |
| Audit desain | Inspeksi FigCraft | 7 layar, 0 component, palet aktual |
| Audit mirror | Inventaris 4 direktori | LPPM minim, LP2M UM kaya |
| Audit script | Baca kode | Menemukan risiko PII dan path mismatch |
| Pembersihan | Hapus PDF/salinan/log | `git status` bersih |
| Planning | Tulis 6 dokumen | Siap direview |

## 7. Keputusan yang **tidak** diambil di Phase 0

- Tidak memilih BPAK atau LPPM.
- Tidak mengubah judul.
- Tidak menghapus ucapan/aset.
- Tidak memperbaiki bibliography.
- Tidak menjalankan scraper.
- Tidak mengubah FigCraft.
- Tidak commit/push.
- Tidak mengisi data SUS.

Semua itu sengaja ditunda agar audit tetap netral dan dapat direview.
