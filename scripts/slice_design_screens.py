"""Potong tangkapan layar desain LPPM menjadi bagian yang terbaca.

Tangkapan layar halaman penuh dari FigCraft sangat tinggi (rasio hingga 1:5),
sehingga jika dimasukkan utuh ke laporan akan menjadi sangat kecil. Skrip ini
memotong setiap tangkapan layar secara vertikal menjadi beberapa bagian dengan
rasio sekitar 1:1,6 dan menyimpannya ke folder assets/images/.

Jalankan dari root repo:

    python scripts/slice_design_screens.py
"""

from pathlib import Path

from PIL import Image

# Sumber dan jumlah bagian hasil potong per tangkapan layar.
SCREENS = {
    "lppm-beranda.png": 2,
    "lppm-riset-pengabdian.png": 3,
    "lppm-prototipe-inovasi.png": 3,
    "lppm-mitra-konsorsium.png": 3,
    "lppm-pengumuman.png": 2,
    "lppm-detail-repositori.png": 3,
    "lppm-direktori-riset.png": 2,
}

IMAGE_DIR = Path("assets/images")


def slice_screen(path: Path, parts: int) -> list[Path]:
    """Potong satu tangkapan layar menjadi `parts` bagian vertikal."""
    image = Image.open(path)
    width, height = image.size
    edge = height // parts
    outputs: list[Path] = []

    for index in range(parts):
        top = index * edge
        bottom = height if index == parts - 1 else (index + 1) * edge
        chunk = image.crop((0, top, width, bottom))
        target = path.with_name(f"{path.stem}-{index + 1}.png")
        chunk.save(target, optimize=True)
        outputs.append(target)

    return outputs


def main() -> None:
    for name, parts in SCREENS.items():
        source = IMAGE_DIR / name
        if not source.exists():
            print(f"[lewati] {source} tidak ditemukan")
            continue
        for target in slice_screen(source, parts):
            size = Image.open(target).size
            print(f"[ok] {target} -> {size[0]}x{size[1]}")


if __name__ == "__main__":
    main()
