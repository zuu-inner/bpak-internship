import argparse
from pathlib import Path
from PIL import Image
import pillow_jxl
import pillow_lunasvg

CWD = Path.cwd()


def main():
    parser = argparse.ArgumentParser(
        description="Convert input images (SVG, PNG, JPG, etc.) to PNG."
    )
    parser.add_argument(
        "inputs",
        nargs="*",
        type=Path,
        help="Input image files",
    )
    parser.add_argument(
        "--out-dir",
        type=Path,
        default=CWD,
        help="Directory to save images",
    )

    args = parser.parse_args()
    args.out_dir.mkdir(parents=True, exist_ok=True)

    for img_path in args.inputs:
        if not img_path.is_file():
            print(f"File not found: {img_path}")
            continue

        out_path = args.out_dir / f"{img_path.stem}.png"
        with Image.open(img_path) as img:
            img.save(out_path, format="PNG")
            print(f"{img_path} -> {out_path}")


if __name__ == "__main__":
    main()