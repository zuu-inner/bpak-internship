from pathlib import Path
from typing import Optional
from zipfile import ZipFile
from shutil import copyfile

CWD = Path.cwd()
COPY_IMAGE_DIR = CWD / 'assets' / 'images'

def extract_docx(filepath: Path) -> Optional[Path]:
    outpath = CWD / 'out' / filepath.stem
    with ZipFile(filepath, 'r') as zip_file:
        zip_file.extractall(outpath)

    return outpath

def image_only(path: Path) -> bool:
    return path.suffix.lower() in {'.png', '.jpg', '.jpeg', '.svg', '.jfif'}

def main() -> None:
    outpath = extract_docx(CWD / '.temp' / 'example_report.docx')
    if outpath is None: return
    
    COPY_IMAGE_DIR.mkdir(parents=True, exist_ok=True)
    files = [f for f in outpath.rglob('*.*') if image_only(f)]
    for file in files:
        dest_path = CWD / 'assets' / 'images' / f"{outpath.name}_{file.stem}{file.suffix.lower()}"
        copyfile(file, dest_path)
        print(f"[+] Copying {file} -> {dest_path}")


if __name__ == '__main__':
    main()