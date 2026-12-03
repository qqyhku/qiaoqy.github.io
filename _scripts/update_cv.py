"""Publish a dated copy of the CV for the browser's PDF viewer."""

import argparse
import re
import shutil
import subprocess
from datetime import datetime, timezone
from pathlib import Path


def pdf_month(pdf):
    metadata = subprocess.check_output(
        ["pdfinfo", "-rawdates", str(pdf)], encoding="utf-8", errors="replace"
    )
    for field in ("ModDate", "CreationDate"):
        date = re.search(rf"^{field}:\s+(?:D:)?(\d{{4}})(0[1-9]|1[0-2])", metadata, re.M)
        if date:
            return f"{date[1]}-{date[2]}"
    return datetime.fromtimestamp(pdf.stat().st_mtime, timezone.utc).strftime("%Y-%m")


def main():
    root = Path(__file__).resolve().parents[1]
    stable = root / "assets/files/curriculum_vitae.pdf"
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("pdf", type=Path, nargs="?", default=stable, help="compiled CV")
    source = parser.parse_args().pdf.resolve()
    preview = stable.with_name(f"Qiyuan_Qiao_CV_{pdf_month(source)}.pdf")
    link = preview.relative_to(root).as_posix()

    config = root / "_config.yml"
    settings = config.read_text(encoding="utf-8")
    updated, count = re.subn(r"^cv_link:[ \t]+\S+", f"cv_link: {link}", settings, flags=re.M)
    if count != 1:
        raise ValueError("Expected one cv_link entry in _config.yml")

    for target in (preview, stable):
        if source != target:
            shutil.copyfile(source, target)
    if updated != settings:
        config.write_text(updated, encoding="utf-8")
    print(link)


if __name__ == "__main__":
    main()
