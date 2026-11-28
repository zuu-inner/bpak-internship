# AGENTS.md

Personal internship workspace, not an app: an Indonesian Typst report plus one-off Python scrapers. No package manifest, tests, linter, or CI — verify by compiling the report or inspecting a script's output.

Layout: `internship_report/` (Typst source), `assets/` (ignored images + BibTeX), `scripts/` (one-off Python), `data/` (metadata schema + FigCraft design), `out/`/`.temp/`/`notes/` (ignored artifacts).

## Build the report

Run from the repo root:

```sh
typst compile --root . internship_report/main.typ   # -> internship_report/main.pdf
typst watch   --root . internship_report/main.typ
```

- `--root .` is mandatory: front matter references `../../assets/images/...`; without it Typst fails with "would escape the project root".
- `main.typ`'s final `#bibliography(...)` is broken: `assets/cites.bib` resolves to `internship_report/assets/cites.bib`, but the bib is at `assets/cites/cites.bib`. Change it to `../assets/cites/cites.bib` (tested) or copy the file there, or the build fails at the last line.
- The first build downloads `@preview/titleize:0.1.1`; network is needed once.

## Local-only inputs

A fresh clone cannot build. These are gitignored but required:

- `internship_report/metadata.json` — loaded by `metadata.typ`; must match `data/schema/metadata.schema.json`. If missing, ask the user for the real values; don't invent personal data.
- `assets/images/logo-itpln.png`, `assets/images/brand-itpln.png` — used by front matter and Bab II.
- `assets/cites/cites.bib` — bibliography; citations use `@key`.
- `internship_report/slicing/*.pdf` — single-page reference scans, only read when `kDebug = true`.

`.gitignore` also hides `*.pdf`, `*.png/jpg/jpeg`, `*.docx`, `metadata.json`, `simpelmas_cookies.json`, `.temp/`, `out/`, `dist/`, `notes/`, and `assets/`. Git will not show edits to those; don't assume a change is tracked.

## Report conventions

- `main.typ` includes `pages/001-…` through `009-…` in order. Each page file re-declares `#set page/text/par`; chapter files also reset `counter(heading)` and the table/image counters at the start. Adding or reordering a chapter means editing the `= bab N ...` text, `#counter(heading).update((N))`, the include order, and figure numbering together.
- Heading case is normalized by show rules: level 1 is uppercased, levels 2–3 are titlecased by `titleize`; source casing doesn't matter.
- Missing screenshots use `kFigPlaceholder(...)` from `config.typ`; it still resolves to an `image` figure, so numbering and Daftar Gambar work. Replace it with `image("...")` when the asset exists, and leave `figure.kind` to auto-detection.
- Figure/table numbers are `chapter.index` via a custom numbering rule; Daftar Tabel/Gambar are outlines filtered by `figure.kind`, so a figure with the wrong kind disappears from those lists.
- `metadata.json` dates are `D-M-YYYY` (four-digit year; `make-longdate` parses day-month-year). `supervisor` must have three entries in positional order: 0 Pembimbing Lapangan, 1 Pembimbing Magang, 2 Kaprodi. Keep the misspelled key `others.intership-organization`; all pages use it.

## Debug overlay

Set `kDebug = true` in `internship_report/config.typ` to turn text red and place a `slicing/*.pdf` reference page behind each page. The background is fixed per chapter file and comes from a different example report, so use it for margins/typography, not page-by-page content matching. Set it back to `false` for the final PDF.

## UI design source

`data/designs/lppm-website.figcraft` is a FigCraft document (zip, ~2 MB) named "LLPM ITPLN". It holds the page frames behind Bab IV's placeholder screenshots (Beranda, Riset & Pengabdian, Prototipe & Produk Inovasi, Mitra & Konsorsium, Pengumuman, Detail Riset & Penelitian). Open it with FigCraft tools and export frames as PNGs; don't parse it as text.

## Scripts

Run from the repo root; all paths are CWD-relative. Python 3.10+; the scrapers need `pandas` and `urllib3` (no requirements file). Scripts take no CLI arguments — edit constants at the top.

```sh
python scripts/unpack_docx.py       # .temp/example_report.docx -> out/example_report/; copies images to assets/images/
python scripts/mirror_wordpress.py  # mirrors lp2m.um.ac.id + lppm.itpln.ac.id -> out/mirror/
python scripts/scrape_simpelmas.py  # live simpelmas.itpln.ac.id -> out/mirror/simpelmas/ + out/analysis/simpelmas/
```

- `scrape_simpelmas.py` ends by querying `api/super-admin.php?action=list_accounts` and writes names, emails, and NIDN to `out/analysis/simpelmas/accounts.csv`. Treat it as PII: never commit it, paste it, or put it in the report. `scripts/simpelmas_cookies.json` is ignored — don't commit credentials.
- `.temp/example_report.docx` is another student's report used only as a formatting reference; `unpack_docx.py` expects exactly that path.
- The scripts are independent one-offs; they only produce ignored artifacts under `out/` (plus images under `assets/images/` for `unpack_docx.py`).
