"""Package a manually reviewed mod staging directory into a versioned ZIP."""
import argparse
import hashlib
import re
from pathlib import Path
from zipfile import ZipFile, ZIP_DEFLATED

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path)
    parser.add_argument("mod")
    parser.add_argument("version")
    args = parser.parse_args()
    if not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", args.mod):
        parser.error("Use a lowercase hyphenated mod name")
    if not re.fullmatch(r"\d+\.\d+\.\d+(?:-[a-zA-Z0-9.-]+)?", args.version):
        parser.error("Use a version like 1.0.0")
    source = args.source.resolve()
    if not source.is_dir() or not (source / "README.md").is_file():
        parser.error("Staging must be a directory with README.md")
    out = Path("dist").resolve()
    if source == out or source in out.parents:
        parser.error("Choose a dedicated staging folder outside the output directory")
    files = []
    for path in sorted(source.rglob("*")):
        rel = path.relative_to(source)
        if path.is_symlink() or any(part.startswith(".") for part in rel.parts):
            parser.error(f"Hidden or symlinked entry: {rel}")
        if path.is_file():
            if path.suffix.lower() in {".exe", ".msi", ".zip", ".7z", ".rar"}:
                parser.error(f"Unexpected executable or nested archive: {rel}")
            files.append(path)
    out.mkdir(exist_ok=True)
    archive = out / f"{args.mod}-v{args.version}.zip"
    checksum = archive.with_suffix(".zip.sha256")
    if archive.exists() or checksum.exists():
        parser.error("Release already exists; choose a new version")
    with ZipFile(archive, "x", ZIP_DEFLATED) as z:
        for path in files:
            z.write(path, path.relative_to(source).as_posix())
    with ZipFile(archive) as z:
        if z.testzip() is not None:
            raise RuntimeError("ZIP integrity check failed")
    with archive.open("rb") as f:
        digest = hashlib.file_digest(f, "sha256").hexdigest()
    checksum.write_text(f"{digest}  {archive.name}\n", encoding="utf-8")
    print(archive)
    print(checksum)

if __name__ == "__main__":
    main()
