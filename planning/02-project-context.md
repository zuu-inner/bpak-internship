# 02 — Konteks Proyek

> **Dokumen ini menjawab:** proyek ini sebenarnya tentang apa, siapa aktornya, apa yang sudah ada, dan mengapa laporan serta desainnya tampak seperti dua proyek berbeda.
> **Sifat:** sintesis dari bukti di `00-repository-audit.md` dan `01-ground-truth-register.md`; bukan klaim baru.

## 1. Satu kalimat

Repositori ini berisi **laporan magang Typst** tentang **perancangan UI/UX website LPPM ITPLN**, dengan **artefak desain FigCraft** sebagai sumber visual, sementara **identitas unit magang di metadata/front matter masih tertulis BPAK** dan **sebagian front matter berasal dari laporan BPAK/CMS mahasiswa lain**.

Kalimat tersebut sengaja memuat ketegangan utamanya: ada tiga hal yang sering tertukar.

| Istilah | Apa itu | Peran dalam proyek | Status bukti |
|---|---|---|---|
| **BPAK** | Bagian Pengembangan Akademik, unit administratif ITPLN | Disebut sebagai unit magang di metadata, cover, pengesahan, ucapan, Bab II 2.2.4, Bab III 3.1.2 | `CONFLICT` — isi utama menulis LPPM |
| **LPPM** | Lembaga Penelitian dan Pengabdian kepada Masyarakat, unit ITPLN | Objek perancangan website; pusat narasi Bab I–V | `VERIFIED` sebagai objek naskah |
| **SIMPELMAS** | Sistem informasi manajemen penelitian/pengabdian yang dimirror | Sistem lama/berjalan; tidak disebut laporan | `VERIFIED` keberadaannya; hubungan dengan desain `UNKNOWN` |
| **SIM-LPPM** | Nama sistem yang muncul 24 kali di desain FigCraft | CTA dan alur di desain | `VERIFIED` di desain; tidak di laporan |

**Implikasi:** sebelum menyunting satu kata pun, harus diputuskan apakah proyek ini “magang di BPAK untuk merancang website LPPM” atau “magang di LPPM untuk merancang website LPPM”. Keduanya menghasilkan laporan yang berbeda secara struktural, bukan hanya berbeda istilah.

## 2. Tiga lapis konteks

### 2.1 Lapis 1 — Magang (proses)

- Mahasiswa: S1 Teknik Informatika, Fakultas Telematika Energi, ITPLN.
- Periode di metadata: **1 September – 21 Desember 2026**.
- Log book di laporan berakhir **27 November 2026**.
- Ada 3 pembimbing: Pembimbing Lapangan, Pembimbing Magang, Kepala Program Studi.
- Tidak ada surat penempatan, surat keterangan, atau dokumen resmi unit di repo.

Yang bisa diklaim: ada laporan magang dengan periode tersebut. Yang **tidak** bisa diklaim: unit tempat magang, uraian tugas resmi, atau keterlibatan stakeholder — sampai ada dokumen.

### 2.2 Lapis 2 — Proyek (objek)

Proyek = **perancangan UI/UX website LPPM ITPLN**. Berdasarkan naskah dan desain, masalah yang ingin diselesaikan:

1. Website LPPM lama minim struktur informasi: menu hanya Beranda/Tentang, berita kosong, halaman tentang masih placeholder.
2. Informasi riset, pengabdian, HKI, publikasi, dan mitra belum tersaji dalam alur yang mudah dipindai.
3. Pencarian ada, tetapi tidak ada filter/kategori yang membantu.
4. Dibutuhkan kanal yang menghubungkan hasil riset dengan mitra/industri dan sistem internal.

Desain FigCraft menjawabnya dengan 7 layar:

| Layar | Fungsi dalam alur |
|---|---|
| Beranda | Pintu masuk: hero, pencarian, inovasi unggulan, direktori, pengumuman, mitra, statistik |
| Riset & Pengabdian | Dua pilar utama, pusat riset (CoE), alur SIM-LPPM, showcase |
| Prototipe & Produk Inovasi | Showroom hasil inovasi + alur kemitraan |
| Mitra & Konsorsium | Skema kolaborasi, direktori mitra, alur pengajuan |
| Pengumuman | Feed informasi + filter kategori |
| Detail Repositori & Open Access Viewer | Halaman detail karya + metrik + CTA komersialisasi |
| Direktori Riset & Pengabdian | Daftar/filter/sort seluruh riset dan pengabdian |

Tema kontennya konsisten: energi, transisi energi, HKI, publikasi, kemitraan industri. Ini bukan desain generik; ada istilah domain yang spesifik (`CoE`, `SIM-LPPM`, `Sentra HKI`, `DJKI Kemenkumham`).

### 2.3 Lapis 3 — Organisasi (konteks)

LPPM ITPLN adalah unit Tridharma untuk penelitian dan pengabdian. Naskah Bab II menjelaskan sejarah, visi/misi, struktur, dan portofolio LPPM. Namun:

- Gambar struktur yang tersedia adalah **struktur BPAK**, bukan LPPM.
- `notes/vision-and-mission.txt` berisi **visi/misi BPAK**.
- Empat figure struktur/portofolio di Bab II masih placeholder.

Artinya, lapis organisasi di laporan saat ini **belum punya bukti visual LPPM**. Yang ada justru bukti BPAK yang tercampur.

## 3. Dua narasi yang bersaing

### Narasi A — “Magang di BPAK, merancang website LPPM”

Yang mendukung:

- `metadata.json`: organisasi = BPAK.
- Cover dan Lembar Pengesahan: “DI BAGIAN PENGEMBANGAN AKADEMIK”.
- Ucapan Terima Kasih: staf BPAK, proyek “Aplikasi Web Repository Dokumen dengan CMS”.
- `structure-organization.jpeg`: org chart BPAK.
- `notes/vision-and-mission.txt`: visi/misi BPAK.
- Judul: “... untuk Mendukung Kebutuhan BPAK”.

Yang menentang:

- 166 kemunculan “LPPM” vs 6 “BPAK”.
- Bab I–V secara konsisten membahas LPPM.
- Tidak ada bagian yang menjelaskan hubungan kerja BPAK–LPPM.
- Ucapan dan aset BPAK terbukti berasal dari laporan mahasiswa lain.

Jika Narasi A benar, laporan harus menjelaskan **mengapa BPAK mengerjakan website LPPM** (misalnya penugasan lintas unit), dan semua bagian LPPM harus dibingkai sebagai objek yang didukung BPAK. Itu perubahan besar, bukan tambal sulam.

### Narasi B — “Magang di LPPM, merancang website LPPM”

Yang mendukung:

- Isi utama laporan.
- Desain FigCraft seluruhnya tentang LPPM.
- Judul menyebut website LPPM.
- Bab V menyimpulkan manfaat bagi LPPM.

Yang menentang:

- Metadata, cover, pengesahan, ucapan, dan dua heading Bab II/III masih BPAK.
- Aset dan catatan yang tersedia adalah BPAK.

Jika Narasi B benar, front matter dan metadata harus diganti ke LPPM, dan semua sisa BPAK dihapus. Ini lebih konsisten dengan naskah, tetapi **belum didukung dokumen penempatan**.

### Narasi C — “Dua proyek”

Mungkin saja mahasiswa mengerjakan proyek BPAK/CMS lebih dulu, lalu proyek LPPM/UI/UX, dan template laporan terbawa. Bukti saat ini tidak cukup untuk memastikan. Jika benar, laporan harus memilih **satu** proyek utama dan menyebut proyek lain hanya sebagai konteks.

**Keputusan ini adalah gerbang Phase 1.** Tanpa itu, setiap perbaikan berisiko salah arah.

## 4. Garis waktu

| Tanggal | Peristiwa | Sumber | Status |
|---|---|---|---|
| 1 Sep 2026 | Awal periode magang (metadata) | `metadata.json` | `VERIFIED` |
| Sep–Nov 2026 | Aktivitas magang; log book 13 baris | Bab III | `SUPPORTED` (tanpa bukti) |
| 27 Nov 2026 | Entri log book terakhir | Bab III | `VERIFIED` |
| 28 Nov 2026 | Audit Phase 0 | Sesi ini | `VERIFIED` |
| 21 Des 2026 | Akhir periode (metadata) | `metadata.json` | `VERIFIED` |

Tidak ada tanggal untuk: wawancara, pembuatan desain, pengujian SUS, atau penyerahan desain. Semua itu `UNKNOWN`.

## 5. Aktor dan kepentingan

| Aktor | Kepentingan | Bukti keterlibatan |
|---|---|---|
| Mahasiswa | Menyelesaikan laporan + desain | Penulis naskah |
| Pembimbing Lapangan | Mengarahkan pekerjaan di unit | Tercantum di metadata |
| Pembimbing Magang | Mengarahkan metode/penulisan | Tercantum di metadata |
| Kaprodi | Menyetujui laporan | Tercantum di metadata |
| LPPM | Pemilik website/objek | Disebut naskah; belum ada dokumen |
| BPAK | Unit yang disebut metadata | Disebut metadata; belum ada dokumen |
| Pengguna website | Dosen, peneliti, mitra, masyarakat | Disebut naskah; belum ada data |
| Responden SUS | 5 orang (klaim) | Tidak ada data |

**Catatan:** nama dan NIDN tidak dimasukkan ke dokumen ini. Untuk pekerjaan lanjutan, gunakan peran, bukan identitas.

## 6. Deliverable yang diharapkan

Berdasarkan struktur repo dan naskah:

1. **Laporan magang PDF** — 53 halaman saat ini, target final yang lengkap dan konsisten.
2. **Artefak desain** — 7 layar FigCraft, idealnya dengan palet, tipografi, komponen, dan prototipe yang terdokumentasi.
3. **Bukti evaluasi** — data SUS, catatan wawancara, log book, dan dokumentasi pengujian.
4. **Dokumen pendukung** — surat penempatan, izin, dan lampiran (saat ini kosong).

Yang **bukan** deliverable Phase 0: kode aplikasi, implementasi website, atau perubahan FigCraft.

## 7. Apa yang sudah kuat

- Struktur laporan lengkap: front matter, 5 bab, daftar pustaka, daftar tabel/gambar.
- Metode UCD dijelaskan runtut di Bab III.
- Desain FigCraft kaya: 7 layar, 5.056 layer, konten domain nyata, tipografi konsisten.
- Ada mirror pembanding yang cukup besar (LPPM ITPLN, LP2M UM).
- Ada 16 sitasi yang resolve.
- Build bisa direproduksi dengan workaround yang terdokumentasi.

## 8. Apa yang belum kuat

| Area | Masalah | Dampak |
|---|---|---|
| Identitas | BPAK vs LPPM | Semua front matter dan sebagian Bab II/III |
| Integritas | Ucapan 104 kata + aset dari docx contoh | Risiko plagiarisme |
| Bukti | 18 placeholder, 25 `……`, SUS kosong, log book kosong | Klaim tidak terbukti |
| Alat | “Figma” vs FigCraft | Bab III/IV tidak akurat |
| Design system | 0 style/variable/component; palet tabel tidak cocok | Klaim sistem tidak akurat |
| Prototipe | Tidak ada interaction pada sampel | Klaim “interaktif” belum terbukti |
| Situs lama | Mirror hanya 8 HTML | Klaim masalah pengguna terbatas |
| Sistem | SIM-LPPM vs SIMPELMAS tidak dijelaskan | Gap arsitektur konten |
| Bibliografi | 2 entri judul sama, 1 tanpa judul | Daftar Pustaka tidak akurat |
| Layout | Pengesahan terpecah, titleize “Ui/Ux” | Kualitas visual |

## 9. Prinsip kerja untuk fase berikutnya

1. **Satu identitas dulu, baru menulis.** Jangan memperbaiki Bab IV sebelum Phase 1 selesai.
2. **Bukti sebelum klaim.** Setiap angka (SUS, jumlah responden, jumlah halaman) harus punya sumber.
3. **Jangan mengarang data.** Lebih baik menghapus klaim daripada mengisi `……` dengan angka palsu.
4. **Bedakan “desain ada” dan “desain diuji”.** FigCraft membuktikan artefak, bukan validasi pengguna.
5. **Jangan menyentuh PII.** `accounts.csv` tidak dibaca, tidak disalin, tidak dikutip.
6. **Jangan menjalankan scraper tanpa izin.** Mirror dianggap beku.
7. **Setiap perubahan harus bisa diverifikasi.** Build + inspeksi + `git diff`.
8. **Catat keputusan.** Keputusan yang tidak dicatat akan menjadi konflik baru.

## 10. Peta dokumen planning

| Dokumen | Isi | Dipakai untuk |
|---|---|---|
| `00-repository-audit.md` | Forensik lengkap | Memahami apa yang ada dan apa yang rusak |
| `01-ground-truth-register.md` | Daftar klaim + label | Mencegah klaim tanpa bukti |
| `02-project-context.md` | Sintesis konteks | Menjelaskan “proyek ini tentang apa” |
| `03-execution-roadmap.md` | Rencana Phase 1–8 | Urutan kerja, dependensi, acceptance |
| `04-open-questions.md` | Pertanyaan terbuka | Menutup unknown sebelum menulis |
| `05-decisions-log.md` | Keputusan | Jejak audit atas pilihan |

## 11. Definisi “selesai” untuk proyek ini

Proyek dianggap selesai ketika:

- Identitas unit konsisten di seluruh dokumen.
- Tidak ada placeholder gambar atau `……` yang tersisa tanpa penjelasan.
- Setiap klaim evaluasi punya data atau dihapus.
- Artefak desain dan naskah menyebut alat yang sama.
- Palet/tipografi/komponen yang diklaim benar-benar ada di artefak.
- Build bersih tanpa workaround.
- Daftar Pustaka akurat.
- PDF final lolos pemeriksaan visual halaman demi halaman.

Itu definisi yang menjadi acuan `03-execution-roadmap.md`.
