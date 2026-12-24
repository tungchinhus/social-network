"""
new_project.py — Tạo thư mục riêng cho một video mới từ projects/_template.

Chạy:  python tools/new_project.py "Tên video"              # dựng từ footage quay sẵn
       python tools/new_project.py "Tên phim" --phim-ai     # phim AI (kịch bản -> prompt -> render)
Kết quả: projects/<YYYY-MM-DD>_<ten-video>/  (không ghi đè thư mục đã có)
"""
import re
import shutil
import sys
import unicodedata
from datetime import date
from pathlib import Path

PROJECTS = Path(__file__).resolve().parent.parent / "projects"


def slugify(name):
    """'Thủy Quái Hạ Long!' -> 'thuy-quai-ha-long'."""
    name = name.lower().replace("đ", "d")
    plain = unicodedata.normalize("NFD", name).encode("ascii", "ignore").decode()
    return re.sub(r"[^a-z0-9]+", "-", plain).strip("-")


def create_project(title, kind="dung-video"):
    slug = slugify(title)
    if not slug:
        raise SystemExit("Tên video phải có ít nhất một chữ cái hoặc chữ số.")
    target = PROJECTS / f"{date.today().isoformat()}_{slug}"
    if target.exists():
        raise SystemExit(f"Đã có {target}, không ghi đè. Chọn tên khác.")
    shutil.copytree(PROJECTS / "_template" / kind, target)
    readme = target / "README.md"
    readme.write_text(readme.read_text(encoding="utf-8").replace("<Tên video>", title), encoding="utf-8")
    return target


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    args = [a for a in sys.argv[1:] if a != "--phim-ai"]
    if len(args) != 1 or args[0].startswith("-"):
        raise SystemExit(__doc__)
    kind = "phim-ai" if "--phim-ai" in sys.argv else "dung-video"
    print("Đã tạo:", create_project(args[0], kind))
