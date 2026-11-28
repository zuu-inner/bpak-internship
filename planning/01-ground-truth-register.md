# 01 — Ground Truth Register (Phase 0)

> **Tujuan:** satu sumber kebenaran untuk membedakan fakta, dugaan, dan konflik sebelum implementasi dimulai.
> **Aturan:** klaim yang tidak ada di register ini **bukan** ground truth. Setiap perubahan status harus disertai bukti baru (path, baris, hash, atau tangkapan layar).
> **Label:** `VERIFIED` (langsung diperiksa di artefak), `SUPPORTED` (bukti mendukung tetapi tidak lengkap), `PROPOSED` (usulan, belum disetujui), `ASSUMPTION` (dipakai sementara, belum diuji), `UNKNOWN` (tidak ada bukti), `CONFLICT` (dua bukti saling bertentangan).

## 0. Hierarki sumber bukti

Urutan prioritas saat dua sumber berbeda:

1. **Artefak yang dapat direproduksi** — file repo, PDF hasil build, isi FigCraft, mirror.
2. **Dokumen resmi** — surat penempatan, surat keterangan magang, metadata yang disetujui instansi.
3. **Naskah laporan** — klaim penulis; harus diverifikasi ke (1) atau (2).
4. **Catatan pribadi** — `notes/`, komentar kode; hanya petunjuk, bukan bukti.
5. **Ingatan/klaim lisan** — `ASSUMPTION` sampai didokumentasikan.

Jika sumber (3) bertentangan dengan (1), yang menang adalah (1), kecuali ada dokumen resmi (2) yang menyatakan sebaliknya.

## 1. Repositori dan build

| ID | Pernyataan | Bukti | Klasifikasi | Dampak |
|---|---|---|---|---|
| GT-R-01 | Repo adalah workspace magang, bukan aplikasi: laporan Typst + desain FigCraft + script one-off | Struktur root; tidak ada `package.json`, `pyproject.toml`, test, CI | `VERIFIED` | Tidak ada “aplikasi” yang bisa diuji; verifikasi = build laporan dan inspeksi artefak |
| GT-R-02 | Hanya 20 file tracked | `git ls-files` | `VERIFIED` | Sebagian besar input penting di-ignore |
| GT-R-03 | Build memerlukan `--root .` | Build tanpa flag gagal: path `../../assets/images/...` keluar project root | `VERIFIED` | Perintah build harus didokumentasikan dan dipakai konsisten |
| GT-R-04 | Build gagal karena bibliography salah path | `main.typ:129` `#bibliography("assets/cites.bib")`; Typst mencari `internship_report/assets/cites.bib` | `VERIFIED` | Build final tidak bisa dilakukan tanpa perbaikan |
| GT-R-05 | Dengan salinan bibliography di `internship_report/assets/cites.bib`, build berhasil | Typst 0.15.1; PDF 53 halaman, 839.685 byte | `VERIFIED` | Ada workaround; perbaikan permanen belum diterapkan |
| GT-R-06 | PDF verifikasi sudah dihapus; tidak ada perubahan sumber | `git status` akhir: `?? AGENTS.md`, `?? planning/` | `VERIFIED` | Phase 0 tetap read-only |
| GT-R-07 | Build pertama butuh jaringan untuk `@preview/titleize:0.1.1` | Pesan unduhan paket saat build pertama | `VERIFIED` | Build di lingkungan offline bisa gagal |
| GT-R-08 | `internship_report/slicing` tidak lengkap | Ada 001–007, 010, 011; tidak ada 008/009 | `VERIFIED` | Bukan blocker build; referensi visual tidak lengkap |
| GT-R-09 | `metadata.json`, gambar, `cites.bib`, dan `slicing/*.pdf` di-ignore tetapi wajib | `.gitignore`; build gagal tanpa file tersebut | `VERIFIED` | Fresh clone tidak bisa build |
| GT-R-10 | Tidak ada `requirements.txt` | Root repo | `VERIFIED` | Dependensi script tidak terdeklerasi |

## 2. Metadata dan skema

| ID | Pernyataan | Bukti | Klasifikasi | Dampak |
|---|---|---|---|---|
| GT-M-01 | `metadata.json` valid terhadap `data/schema/metadata.schema.json` | Validasi skema: VALID | `VERIFIED` | Schema bukan penyebab masalah konten |
| GT-M-02 | `document.title` menyebut “Website LPPM ITPLN untuk Mendukung Kebutuhan BPAK” | `metadata.json` | `VERIFIED` | Dua identitas dalam satu judul |
| GT-M-03 | Organisasi magang di metadata = “Bagian Pengembangan Akademik” / “BPAK” | `others.intership-organization` | `VERIFIED` | Bertentangan dengan isi Bab I–V yang LPPM |
| GT-M-04 | Key `intership-organization` salah eja (satu `n`) dan dipakai semua halaman | `metadata.typ`; 6 file halaman | `VERIFIED` | Tidak boleh “diperbaiki” sepihak tanpa migrasi |
| GT-M-05 | `others.institute.full-name` = “Insitut Teknologi PLN” | `metadata.json` | `VERIFIED` | Typo tampil di cover dan front matter |
| GT-M-06 | Ada 3 supervisor dengan peran berurutan: Pembimbing Lapangan, Pembimbing Magang, Kepala Program Studi | `metadata.json`; `metadata.typ` | `VERIFIED` | Urutan posisional, bukan berdasarkan nama |
| GT-M-07 | Dua supervisor memakai `lecture-id` yang sama | Perbandingan 3 nilai `lecture-id` | `VERIFIED` | Data identitas perlu dikoreksi; schema tidak mencegah duplikasi |
| GT-M-08 | Tanggal metadata memakai `D-M-YYYY` | `1-9-2026`, `21-12-2026`; parser `make-longdate` | `VERIFIED` | Format lain akan gagal/ salah tampil |
| GT-M-09 | Periode magang = 1 September – 21 Desember 2026 | `others.intership-organization.periode` | `VERIFIED` | Log book berakhir 27-11-2026; bukan konflik, tetapi perlu dijelaskan |
| GT-M-10 | `document.keywords` tidak diisi | `metadata.json` | `VERIFIED` | Opsional; tidak memblokir build |
| GT-M-11 | Schema tidak memakai `additionalProperties: false` dan tidak memvalidasi keunikan `lecture-id` | `metadata.schema.json` | `VERIFIED` | Validasi “VALID” tidak berarti data benar |

## 3. Naskah laporan

| ID | Pernyataan | Bukti | Klasifikasi | Dampak |
|---|---|---|---|---|
| GT-N-01 | Laporan memiliki 53 halaman saat dibangun dengan workaround | PDF verifikasi | `VERIFIED` | Baseline kuantitatif |
| GT-N-02 | Ada 18 kemunculan “Placeholder gambar” | Teks PDF | `VERIFIED` | 18 figure belum punya aset |
| GT-N-03 | Ada 25 sel/teks `……` | Teks PDF | `VERIFIED` | Bukti dan data evaluasi kosong |
| GT-N-04 | Ada 13 kemunculan “Figma” | Teks PDF | `VERIFIED` | Klaim alat desain |
| GT-N-05 | Ada 10 kemunculan “SUS”, 6 “Responden” | Teks PDF | `VERIFIED` | Ada klaim evaluasi kuantitatif |
| GT-N-06 | Ada 166 “LPPM” dan 6 “BPAK” | Teks PDF | `VERIFIED` | Pusat narasi = LPPM; BPAK = sisipan |
| GT-N-07 | “SIMPELMAS” tidak muncul sama sekali | Teks PDF | `VERIFIED` | Sistem yang ada tidak dijelaskan |
| GT-N-08 | Ucapan Terima Kasih memuat proyek “Aplikasi Web Repository Dokumen dengan CMS” | `004-ucapan_terimakasih.typ`; PDF hlm. 5 | `VERIFIED` | Tidak terkait UI/UX LPPM |
| GT-N-09 | Blok 104 kata Ucapan Terima Kasih identik dengan `.temp/example_report.docx` | Perbandingan 10-gram setelah normalisasi | `VERIFIED` | Risiko integritas/plagiarisme |
| GT-N-10 | `structure-organization.jpeg` byte-identical dengan `word/media/image2.jpeg` docx contoh | SHA-256 prefix `943e1c28fcec146e` | `VERIFIED` | Aset BPAK dari laporan lain |
| GT-N-11 | Gambar tersebut adalah struktur organisasi BPAK, bukan LPPM | Inspeksi gambar; label Manager BPAK | `VERIFIED` | Tidak layak untuk figure struktur LPPM |
| GT-N-12 | `notes/vision-and-mission.txt` berisi visi/misi BPAK | Isi file | `VERIFIED` | Tidak bisa dipakai untuk visi/misi LPPM |
| GT-N-13 | Lembar Pengesahan terpecah halaman 3–4; halaman 4 hanya nama/NIP Kaprodi | PDF hlm. 3–4 | `VERIFIED` | Cacat layout yang terlihat |
| GT-N-14 | Judul di Lembar Pengesahan terduplikasi dan wrap canggung | PDF hlm. 3 | `VERIFIED` | Terbaca “... BAGIAN PENGEMBANGAN AKADEMIK PERANCANGAN UI/UX ...” |
| GT-N-15 | Heading “UI/UX” menjadi “Ui/Ux” akibat titleize | PDF hlm. 44 | `VERIFIED` | Konsistensi istilah |
| GT-N-16 | Log book Bab III punya 13 baris, semua kolom Bukti `……` | `007-bab_3.typ`; PDF hlm. 35–36 | `VERIFIED` | Tidak ada bukti pelaksanaan |
| GT-N-17 | Tabel SUS berisi 5 responden, skor/kategori/rata-rata `……` | `008-bab_4.typ`; PDF hlm. 50 | `VERIFIED` | Klaim kuantitatif tidak dapat dipertahankan |
| GT-N-18 | Daftar Lampiran kosong | PDF hlm. 10 | `VERIFIED` | Tidak ada lampiran |
| GT-N-19 | Bab II 2.2.4 berjudul “Portofolio BAGIAN PENGEMBANGAN AKADEMIK ITPLN” tetapi isinya LPPM | `006-bab_2.typ:149`; PDF hlm. 24 | `CONFLICT` | Heading salah organisasi |
| GT-N-20 | Bab III 3.1.2 menulis “Nama Instansi: Insitut Teknologi PLN (BAGIAN PENGEMBANGAN AKADEMIK)” | `007-bab_3.typ:112`; PDF hlm. 32 | `CONFLICT` | Identitas lokasi magang |
| GT-N-21 | Bab III memuat alamat dengan TODO | `007-bab_3.typ` | `VERIFIED` | Ketidaklengkapan |
| GT-N-22 | Bab IV memakai `kFigPlaceholder` untuk screenshot desain | `008-bab_4.typ` | `VERIFIED` | Tidak ada bukti visual |
| GT-N-23 | Bab IV mendaftar 6 halaman, padahal desain punya 7 layar | Perbandingan daftar halaman vs FigCraft | `VERIFIED` | Layar `Direktori Riset & Pengabdian` tidak disebut |
| GT-N-24 | Bab V menyimpulkan tujuan tercapai tanpa data evaluasi | `009-bab_5.typ`; PDF hlm. 51–52 | `CONFLICT` | Kesimpulan melampaui bukti |
| GT-N-25 | Tabel palet Bab IV memuat 10 warna; hanya `#FFFFFF` yang ditemukan di 42 warna solid FigCraft | `selection.colors`; perbandingan nilai | `CONFLICT` | Tabel design system menyesatkan |
| GT-N-26 | Laporan mengklaim “design system”, tetapi FigCraft punya 0 style, 0 variable, 0 component, 0 instance | `node.find`; `inspect_document` | `CONFLICT` | Istilah “design system” perlu dikualifikasi |
| GT-N-27 | Laporan mengklaim “prototipe interaktif”, tetapi tidak ditemukan interaction pada sampel tombol/nav | `get_node` pada id 35, 1367, 568; `proto.settings` | `UNKNOWN` | Klaim belum terbukti; sampling belum ekshaustif |
| GT-N-28 | Laporan menyebut “Figma”, tetapi artefak desain adalah `.figcraft`; tidak ada `.fig`, link, atau ekspor Figma | `data/designs/`; tidak ada file Figma | `CONFLICT` | Alat dan artefak tidak konsisten |
| GT-N-29 | Laporan tidak menyebut SIM-LPPM, padahal desain memuat 24 text node SIM-LPPM | Pencarian teks PDF vs FigCraft | `VERIFIED` | Gap konten sistem |
| GT-N-30 | Laporan tidak memuat studi banding LP2M UM secara eksplisit | Pencarian teks | `VERIFIED` | Mirror LP2M UM tidak terdokumentasi di naskah |

## 4. Bibliografi

| ID | Pernyataan | Bukti | Klasifikasi | Dampak |
|---|---|---|---|---|
| GT-B-01 | `assets/cites/cites.bib` berisi 17 entri | Parser BibTeX | `VERIFIED` | Basis sitasi |
| GT-B-02 | 16 entri dipakai; semua key yang dipakai resolve | Ekstraksi `@key` dari `.typ` | `VERIFIED` | Tidak ada sitasi menggantung |
| GT-B-03 | `typst_docs` tidak dipakai | Perbandingan | `VERIFIED` | Entri mati |
| GT-B-04 | `itpln:student_research2` dan `itpln:budaya_riset_dan_publikasi_ilmiah` berjudul sama | Isi `.bib` | `CONFLICT` | Daftar Pustaka [2] dan [3] tampak duplikat |
| GT-B-05 | `itpln:lppm` tidak punya judul entri | Isi `.bib` | `VERIFIED` | Entri tidak lengkap |
| GT-B-06 | Sitasi klaim SINTA memakai entri yang judulnya menunjuk artikel Student Research | `006-bab_2.typ`; `.bib` | `CONFLICT` | Metadata sitasi tidak akurat |
| GT-B-07 | Regex sitasi juga menangkap `preview` dari `@preview/titleize` | Analisis teks | `VERIFIED` | Bukan sitasi; jangan dianggap entri hilang |
| GT-B-08 | Daftar Pustaka PDF memuat 16 entri | PDF hlm. 53 | `VERIFIED` | Konsisten dengan 16 yang dipakai |

## 5. Desain FigCraft

| ID | Pernyataan | Bukti | Klasifikasi | Dampak |
|---|---|---|---|---|
| GT-D-01 | Dokumen `data/designs/lppm-website.figcraft` bernama “LLPM ITPLN”, 1 page | `inspect_document` | `VERIFIED` | Sumber desain aktual |
| GT-D-02 | Total 5.056 layer, 22 gambar, 1.404 text layer | `inspect_document`; `node.find` | `VERIFIED` | Skala besar, bukan mockup sederhana |
| GT-D-03 | 0 style, 0 variable, 0 component, 0 instance | `inspect_document`; `node.find` | `VERIFIED` | Tidak ada design system formal |
| GT-D-04 | Ada 7 layar: Beranda, Riset & Pengabdian, Prototipe & Produk Inovasi, Mitra & Konsorsium, Pengumuman, Detail Repositori & Open Access Viewer, Direktori Riset & Pengabdian | `inspect_document` | `VERIFIED` | Basis pemetaan figure |
| GT-D-05 | `Detail Repositori` dan `Direktori` berada dalam group `Detail Riset& Penelitian` | `get_node` id 3576 | `VERIFIED` | Struktur grup, bukan dua page terpisah |
| GT-D-06 | Semua layar berlebar 1280 px; tidak ada frame mobile/tablet | `inspect_document` | `VERIFIED` | Belum responsif |
| GT-D-07 | Prototipe: device `None`, responsive `false`, custom 1280×720 | `proto.settings` | `VERIFIED` | Tidak ada presentasi perangkat |
| GT-D-08 | 42 warna solid unik; dominan `#00236F`, `#FFFFFF`, `#444651`, `#64748B`, `#006398` | `selection.colors` | `VERIFIED` | Palet aktual |
| GT-D-09 | `Plus Jakarta Sans` terverifikasi pada hero, nav, body; `JetBrains Mono` pada label kecil | `get_node` sampel | `VERIFIED` | Tipografi aktual |
| GT-D-10 | Hero H1 48 px putih, subtitle 18 px `#EAEDFF`, background `#172554` | Sampel node | `VERIFIED` | Acuan visual |
| GT-D-11 | Header 80 px, background putih 95%, nav 14 px `#444651` | Sampel node | `VERIFIED` | Acuan visual |
| GT-D-12 | Page background `#FAF8FF`; brand `#00236F` | Sampel node | `VERIFIED` | Acuan visual |
| GT-D-13 | Ada 131 layer bernama mengandung “Button” | `node.find name:"Button"` | `VERIFIED` | Banyak varian tombol, tetapi bukan component |
| GT-D-14 | Ada 24 text node menyebut `SIM-LPPM` | `node.find text:"SIM-LPPM"` | `VERIFIED` | Sistem rujukan desain |
| GT-D-15 | Tidak ditemukan teks “Lorem” | `node.find` | `VERIFIED` | Konten desain nyata, bukan lorem ipsum |
| GT-D-16 | Tidak ditemukan font `Material Symbols Outlined` pada sampel; ikon search berupa `VECTOR` | `get_node` id 38 | `UNKNOWN` | Klaim ikon belum terbukti |
| GT-D-17 | Tidak ada interaction pada sampel `Submit Button`, `Button`, nav `Link` | `get_node` | `SUPPORTED` | Prototipe interaktif belum terbukti; perlu audit penuh |

## 6. Mirror dan benchmark

| ID | Pernyataan | Bukti | Klasifikasi | Dampak |
|---|---|---|---|---|
| GT-W-01 | `out/mirror/lppm-itpln`: 112 file, 4,9 MB, 8 HTML | Inventaris direktori | `VERIFIED` | Mirror terbatas |
| GT-W-02 | LPPM ITPLN memakai WordPress 7.1.5, WooCommerce 7.4.0, WPBakery, Slider Revolution, tema Pearl | HTML mirror | `VERIFIED` | Klaim “CMS” didukung |
| GT-W-03 | Menu utama mirror hanya “Beranda” dan “Tentang LPPM” | HTML homepage | `VERIFIED` | Struktur navigasi minim |
| GT-W-04 | Homepage punya 2 form `GET` dengan input `s` | HTML homepage | `VERIFIED` | Ada pencarian, tetapi tanpa filter |
| GT-W-05 | `/news/` menampilkan “Nothing found” | HTML mirror | `VERIFIED` | Tidak ada berita di mirror |
| GT-W-06 | `/tentang/` hanya “Tes Gambar Pada Page” | HTML mirror | `VERIFIED` | Halaman tentang belum berisi |
| GT-W-07 | Tidak ada halaman daftar/detail riset atau pengabdian di mirror LPPM | Inventaris | `VERIFIED` (mirror) | Kondisi situs live `UNKNOWN` |
| GT-W-08 | `out/mirror/lp2m-um`: 101 file, 10,6 MB, 32 HTML, WordPress 7.1.5, Divi 5.14.0 | Inventaris | `VERIFIED` | Benchmark struktur |
| GT-W-09 | Menu LP2M UM lengkap: Profil, Tujuan, Visi/Misi, Pusat, Daftar Penelitian, Daftar Pengabdian, Download, Seminar, Pengumuman, Berita, Direktori Kepakaran, EQUITY, Hibah Eksternal | HTML homepage | `VERIFIED` | Pembanding informasi |
| GT-W-10 | “Daftar Penelitian” LP2M UM berisi unduhan SK per tahun 2015–2026, bukan entri riset dengan detail | HTML halaman daftar | `VERIFIED` | Jangan mengklaim LP2M UM punya repositori detail |
| GT-W-11 | “Daftar Pengabdian” LP2M UM juga berupa unduhan SK per tahun | HTML halaman daftar | `VERIFIED` | Sama seperti di atas |
| GT-W-12 | `out/mirror/lp2m`: 478 file, 313 MB, 122 HTML | Inventaris | `VERIFIED` | Korpus pembanding lebih kaya |
| GT-W-13 | `out/mirror/lp2m` memuat berita, kategori, pusat, panduan, seminar, profil, daftar, WP REST JSON | Inventaris | `VERIFIED` | Bisa dipakai studi literatur |
| GT-W-14 | Mirror bukan situs live; ketiadaan di mirror bukan bukti ketiadaan di live | Metodologi crawl | `VERIFIED` | Batas inferensi |
| GT-W-15 | `notes/vision-and-mission.txt` bukan sumber LPPM | Isi file | `VERIFIED` | Jangan dipakai untuk Bab II LPPM |

## 7. SIMPELMAS dan data pribadi

| ID | Pernyataan | Bukti | Klasifikasi | Dampak |
|---|---|---|---|---|
| GT-S-01 | `out/mirror/simpelmas`: 13 file, 2,3 MB, 2 HTML | Inventaris | `VERIFIED` | Mirror SPA terbatas |
| GT-S-02 | Mirror memuat login/registrasi/reset SPA dan halaman penilaian reviewer | HTML | `VERIFIED` | Konteks sistem |
| GT-S-03 | `endpoints.json` mencatat 20 endpoint unik; 10 file berhasil, 66 gagal (404) | `out/analysis/simpelmas/endpoints.json` | `VERIFIED` | Peta endpoint tidak lengkap |
| GT-S-04 | `super-admin.php?action=list_accounts` tercatat di `endpoints.md` | Dokumentasi analysis | `VERIFIED` | Endpoint sensitif |
| GT-S-05 | `accounts.csv` berisi nama, email, NIDN | Deskripsi analysis; **tidak dibaca** | `VERIFIED` (keberadaan) | PII; dilarang disalin/ditampilkan |
| GT-S-06 | `scrape_simpelmas.py` memanggil endpoint akun di akhir | Kode script | `VERIFIED` | Tidak boleh dijalankan tanpa izin |
| GT-S-07 | Laporan tidak menyebut SIMPELMAS | Teks PDF | `VERIFIED` | Hubungan dengan SIM-LPPM `UNKNOWN` |
| GT-S-08 | Hubungan SIMPELMAS ↔ SIM-LPPM tidak terdokumentasi | Tidak ada sumber | `UNKNOWN` | Perlu keputusan arsitektur konten |

## 8. Script, git, dan kebersihan

| ID | Pernyataan | Bukti | Klasifikasi | Dampak |
|---|---|---|---|---|
| GT-P-01 | `mirror_wordpress.py` menargetkan `out/mirror/lp2m` dan `out/mirror/lppm` | Konstanta script | `VERIFIED` | Nama direktori aktual berbeda (`lp2m-um`, `lppm-itpln`, `lp2m`) |
| GT-P-02 | Menjalankan ulang mirror berisiko merge/overwrite korpus | Analisis target path | `SUPPORTED` | Jangan dijalankan tanpa rencana |
| GT-P-03 | `unpack_docx.py` menyalin gambar ke `assets/images/` | Kode script | `VERIFIED` | Bisa menimpa/menambah aset |
| GT-P-04 | `.temp/example_report.docx` adalah laporan BPAK mahasiswa lain | Isi docx: 106 “BPAK”, 0 “LPPM” | `VERIFIED` | Hanya referensi format |
| GT-P-05 | `AGENTS.md` dibuat, 59 baris, belum di-commit | `git status` | `VERIFIED` | Perlu keputusan commit |
| GT-P-06 | Branch `main` = `origin/main` di `7187d92` | `git status --branch` | `VERIFIED` | Baseline histori |
| GT-P-07 | Tidak ada commit/push/PR selama Phase 0 | Riwayat git | `VERIFIED` | Sesuai batasan |
| GT-P-08 | Working tree akhir hanya `AGENTS.md` dan `planning/` | `git status` | `VERIFIED` | Bersih dari artefak audit |

## 9. Ringkasan konflik

| ID | Konflik | Pihak A | Pihak B | Dampak | Prioritas |
|---|---|---|---|---|---|
| C-01 | Unit magang | Metadata/front matter: BPAK | Bab I–V: LPPM | Judul, pengesahan, ucapan, Bab II/III | **P0** |
| C-02 | Alat desain | Laporan: Figma | Artefak: FigCraft, tanpa file Figma | Bab III/IV, klaim prototipe | **P0** |
| C-03 | Design system | Laporan: token/style | FigCraft: 0 style/variable/component | Tabel palet, klaim konsistensi | **P1** |
| C-04 | Palet | Tabel: 10 warna | FigCraft: 42 warna, 9/10 tidak cocok | Figure dan narasi | **P1** |
| C-05 | Prototipe | Laporan: interaktif | Tidak ada interaction pada sampel | Bab IV/V | **P1** |
| C-06 | Daftar halaman | Laporan: 6 | FigCraft: 7 | Kelengkapan Bab IV | **P1** |
| C-07 | Integritas front matter | Ucapan/aset: BPAK/CMS | Naskah: LPPM UI/UX | Risiko plagiarisme | **P0** |
| C-08 | Bibliografi | Klaim SINTA | Entri berjudul Student Research | Daftar Pustaka | **P2** |
| C-09 | Kesimpulan | Bab V: tercapai | Tidak ada data evaluasi | Kredibilitas | **P1** |
| C-10 | SIM-LPPM vs SIMPELMAS | Desain: SIM-LPPM | Repo: SIMPELMAS | Gap konten sistem | **P2** |

## 10. Ringkasan unknown yang memblokir

| ID | Unknown | Mengapa penting | Cara menutup |
|---|---|---|---|
| U-01 | Unit penempatan resmi (BPAK atau LPPM) | Menentukan judul, metadata, front matter, Bab II/III | Surat penempatan/keterangan magang + keputusan pembimbing |
| U-02 | Data SUS (5 responden, skor, kategori) | Bab IV dan Bab V | Data mentah kuesioner/Excel + definisi skor |
| U-03 | Log book dengan bukti | Bab III | Log book asli + tautan/foto bukti |
| U-04 | Transkrip wawancara/pengamatan | Bab III/IV | Catatan, rekaman, atau ringkasan yang disetujui |
| U-05 | File/link Figma | Klaim alat | Ekspor `.fig`/link tim + izin |
| U-06 | Interaction prototipe | Klaim prototipe | Audit penuh FigCraft atau rekaman prototipe |
| U-07 | Hubungan SIM-LPPM ↔ SIMPELMAS | Konsistensi sistem | Dokumen arsitektur/klarifikasi LPPM |
| U-08 | Kondisi live LPPM di luar mirror | Klaim masalah pengguna | Akses situs live atau tangkapan layar terbaru |
| U-09 | Izin penggunaan konten mirror | Etika/legal | Konfirmasi tertulis |
| U-10 | Kebenaran data supervisor (duplikasi ID) | Front matter | Konfirmasi Kaprodi/HR |

## 11. Cara memperbarui register

1. Tambahkan entri baru dengan ID berikutnya; jangan hapus ID lama.
2. Setiap perubahan klasifikasi wajib menyertakan bukti baru di kolom Bukti.
3. `CONFLICT` hanya boleh menjadi `VERIFIED` setelah salah satu pihak dibuktikan salah atau keputusan resmi diambil (catat di `05-decisions-log.md`).
4. `UNKNOWN` tidak boleh berubah menjadi `ASSUMPTION` tanpa catatan alasan.
5. Jangan pernah menyalin PII (nama/email/NIDN) ke register ini.

## 12. Pembaruan Phase 1 (28 November 2026)

| ID | Pernyataan | Bukti | Klasifikasi |
|---|---|---|---|
| GT-M-12 | Unit magang = BPAK; LPPM = objek perancangan | Konfirmasi pengguna; tidak ada surat penempatan | `SUPPORTED` |
| GT-R-11 | Bibliography path diperbaiki ke `../assets/cites/cites.bib`; build sukses tanpa workaround | `main.typ`; build 53 halaman | `VERIFIED` |
| GT-N-31 | Ucapan Terima Kasih ditulis ulang; klaim CMS dan blok 104 kata dihapus | `004-ucapan_terimakasih.typ`; PDF hlm. 5 | `VERIFIED` |
| GT-N-32 | Bab II/III diselaraskan: BPAK unit magang, LPPM objek perancangan | PDF hlm. 19, 28–29, 32–33 | `VERIFIED` |
| GT-N-33 | “Figma” masih muncul di beberapa bagian `.typ` dan 10 halaman PDF | `grep`; PDF | `CONFLICT` — menunggu Q-05 |
| GT-N-34 | Typo “Insitut” sudah diperbaiki menjadi “Institut” | `metadata.json`; PDF | `VERIFIED` |
| GT-N-35 | “Figma” 0 kemunculan; “FigCraft” 11 halaman; entri `figma_docs` dihapus dari bib | `grep`; PDF 70 hlm. | `VERIFIED` |
| GT-N-36 | Tabel SUS dihapus; evaluasi disebut peninjauan internal bersama pembimbing lapangan | `008-bab_4.typ`; PDF | `VERIFIED` |
| GT-N-37 | Kolom Bukti log book dihapus; 0 `……` di PDF | `007-bab_3.typ`; PDF | `VERIFIED` |
| GT-N-38 | Klaim “wawancara/wawancara pihak terkait/pengujian calon pengguna” tidak lagi ada; diganti komunikasi informal + review internal | `grep`; PDF | `VERIFIED` |
| GT-D-05 | FigCraft: 8 layar (6 frame utama + 2 frame dalam grup “Detail”); huruf Plus Jakarta Sans + JetBrains Mono | `get_node` id 3576/3577/4295 | `VERIFIED` |
| GT-D-06 | Palet aktual artefak: `#00236F`, `#172554`, `#006398`, `#10B981`, `#F59E0B`, `#131B2E`, `#64748B`, `#FFFFFF`, `#FAF8FF`, `#F2F3FF`, `#E2E7FF`; 9 dari 10 nilai tabel lama tidak ditemukan | `get_node` id 6/414/398; PDF Tabel 4.2 | `VERIFIED` |
| GT-D-07 | FigCraft tidak memuat `interactions` pada frame yang diperiksa (Beranda/Detail) | `get_node` fields `interactions` | `VERIFIED` |
| GT-D-08 | FigCraft: 0 style, 0 variable, 0 component, 0 instance | `open_file` summary; `inspect_document` | `VERIFIED` |
| GT-D-09 | Gambar desain: 18 bagian potongan dari 7 tangkapan layar asli (7 layar tanpa grup), 18 halaman figure baru di Bab IV | `scripts/slice_design_screens.py`; PDF | `VERIFIED` |
| GT-D-10 | Gambar buatan sendiri: sitemap, design system, alur navigasi, kedudukan mahasiswa, tahapan — semuanya dari data artefak/teks laporan | file `assets/images/lppm-*.png`; PDF hlm. 29, 32, 40, 43, 47, 66 | `VERIFIED` (sebagai gambar turunan) |
| GT-N-39 | Placeholder tersisa **6** dan semuanya tanpa bukti di repo: portofolio LPPM (2), struktur organisasi (2), _user persona_, _wireframe_ Beranda, hasil peninjauan | PDF; `04-open-questions.md` | `BLOCKED` |
| GT-D-11 | Bagan struktur BPAK: Manager BPAK, Deputi Manager Pengembangan Kurikulum, Deputi Manager Sistem Pembelajaran | `out/example_report/word/media/image2.jpeg`, identik dengan `assets/images/structure-organization.jpeg` dan `bpak-struktur-organisasi.jpeg` (SHA256 `943E1C28…`) | `SUPPORTED` — sumber sekunder, bukan dokumen resmi BPAK |
| GT-D-12 | Teks unit BPAK di Bab II 2.3.2 (keempat pilar kerja) dirangkum dari paragraf 223–227 laporan contoh, ditulis ulang dengan kalimat sendiri | `.temp/example_paras.txt`; `006-bab_2.typ` | `SUPPORTED` |
| GT-N-41 | Artefak proyek CMS mahasiswa lain (bagan alir, UML, arsitektur, 2×ERD) **tidak** dipakai di laporan ini | `out/example_report/word/media/image3–image7` | `DECIDED` lihat D-31 |
| GT-N-42 | Isi laporan contoh lain (teks naratif) tidak disalin ke laporan ini | `.temp/example_paras.txt` hanya dibaca untuk acuan format | `DECIDED` |
| GT-N-40 | Klaim “_wireframe_ dibuat untuk setiap halaman” belum punya artefak di repo | Tidak ada file _wireframe_ di `assets/`/`data/` | `ASSUMPTION` — perlu artefak atau revisi kalimat |

## 13. Klaim yang masih perlu bukti (lanjutan)

| Klaim | Lokasi | Bukti yang diminta |
|---|---|---|
| Portofolio penelitian dan publikasi LPPM | Bab II 2.2.4 | Daftar penelitian/publikasi resmi |
| Portofolio pengabdian dan hilirisasi | Bab II 2.2.4 | Daftar program pengabdian resmi |
| Struktur organisasi ITPLN dan unit kerja LPPM | Bab II 2.3 | Bagan organisasi resmi |
| _User persona_ pengguna | Bab IV 4.2.1 | Catatan riset pengguna (D-23: komunikasi informal, belum terdokumentasi) |
| _Wireframe_ setiap halaman | Bab IV 4.2.3 | Artefak _wireframe_ atau revisi kalimat |
| Hasil peninjauan _usability_ | Bab IV 4.2.5 | Catatan _review_ bersama pembimbing lapangan |
