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

## 3. Keputusan yang ditunda dengan sadar

| ID | Hal | Alasan ditunda | Kapan ditinjau |
|---|---|---|---|
| DD-01 | Mengganti semua istilah “Figma” | Menunggu PD-03 | Setelah Q-05/Q-06 |
| DD-02 | Menghapus/menulis ulang Ucapan Terima Kasih | Menunggu Q-03 | Phase 1 |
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
