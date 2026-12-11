#!/usr/bin/env python3
"""Tải lại toàn bộ RX Studio Guide (guide.rxstudio.vn) về docs/guide/ dạng Markdown.

Chạy lại bất cứ lúc nào guide cập nhật:
    python3 scripts/sync_guide.py

Làm gì:
  1. Đọc thanh mục lục của trang /gioi-thieu để lấy danh sách + thứ tự các bài.
  2. Tải từng bài, lấy phần <article class="prose">, đổi sang Markdown
     (giữ bảng, khối prompt, khung ghi chú).
  3. Tải ảnh chụp màn hình (/shots/*) và sheet (/sheet/*.xlsx) về cạnh bài.
  4. Viết docs/guide/README.md làm mục lục.
"""
import re
import sys
import urllib.request
from pathlib import Path

from bs4 import BeautifulSoup
from markdownify import MarkdownConverter

BASE = "https://guide.rxstudio.vn"
ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "docs" / "guide"
UA = {"User-Agent": "Mozilla/5.0 (sync_guide.py)"}


def fetch(url: str) -> bytes:
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=30) as r:
        return r.read()


def page_file(path: str) -> Path:
    """/phan-a-studio/bat-dau -> docs/guide/phan-a-studio/bat-dau.md"""
    return OUT / (path.strip("/") + ".md")


def rel_link(from_path: str, href: str) -> str:
    """Đổi link nội bộ /a/b#x thành đường dẫn tương đối tới file .md."""
    target, _, anchor = href.partition("#")
    if target in ("", "/"):
        target = "/gioi-thieu"
    src_dir = page_file(from_path).parent
    dst = page_file(target) if not target.startswith(("/shots/", "/sheet/")) else OUT / target.strip("/")
    rel = Path(*([".."] * len(src_dir.relative_to(OUT).parts)), dst.relative_to(OUT)) if src_dir != OUT else dst.relative_to(OUT)
    return str(rel) + (f"#{anchor}" if anchor else "")


class GuideConverter(MarkdownConverter):
    def convert_pre(self, el, text, *args, **kwargs):
        code = el.get_text()
        return f"\n\n```\n{code.rstrip()}\n```\n\n"

    def convert_aside(self, el, text, *args, **kwargs):
        title = el.select_one(".callout-title")
        body = el.select_one(".callout-body") or el
        title_md = f"**{title.get_text(strip=True)}**\n\n" if title else ""
        inner = GuideConverter(**self.options).convert_soup(body).strip()
        quoted = "\n".join("> " + line if line else ">" for line in (title_md + inner).splitlines())
        return f"\n\n{quoted}\n\n"


def convert_page(path: str, html: str, assets: set) -> tuple[str, str]:
    soup = BeautifulSoup(html, "html.parser")
    art = soup.select_one("article.prose") or soup.select_one("main")
    title = (soup.title.get_text(strip=True) if soup.title else path).replace(" · RX Studio Guide", "")
    for tag in art.select("button, script, style, svg title"):
        tag.decompose()
    for a in art.find_all("a", href=True):
        href = a["href"]
        if href.startswith("/") and not href.startswith("/cdn-cgi"):
            if href.startswith(("/shots/", "/sheet/")):
                assets.add(href.split("#")[0])
            a["href"] = rel_link(path, href)
        elif href.startswith("/cdn-cgi"):
            a.unwrap()
    for img in art.find_all("img", src=True):
        src = img["src"]
        if src.startswith("/"):
            assets.add(src)
            img["src"] = rel_link(path, src)
    md = GuideConverter(heading_style="ATX", bullets="-", strip=["i"]).convert_soup(art)
    md = re.sub(r"\n{3,}", "\n\n", md).strip()
    header = f"<!-- Nguồn: {BASE}{path} — tải bằng scripts/sync_guide.py, đừng sửa tay (sẽ bị ghi đè) -->\n\n"
    return title, header + md + "\n"


def nav_pages(html: str) -> list[tuple[str, str, str]]:
    """Trả về [(nhóm, đường dẫn, tên bài)] theo đúng thứ tự thanh bên."""
    soup = BeautifulSoup(html, "html.parser")
    out, seen = [], set()
    for section in soup.select("nav.sb-section"):
        title = section.select_one(".sb-title")
        group = title.get_text(strip=True) if title else ""
        for a in section.select("a.sb-link[href]"):
            href = a["href"].split("#")[0]
            if href.startswith("/") and href not in seen:
                seen.add(href)
                out.append((group, href, a.get_text(" ", strip=True)))
    return out


def main() -> int:
    OUT.mkdir(parents=True, exist_ok=True)
    start = fetch(BASE + "/gioi-thieu").decode("utf-8")
    pages = nav_pages(start)
    if not pages:
        print("Không đọc được mục lục — cấu trúc trang có thể đã đổi.", file=sys.stderr)
        return 1

    assets: set = {"/sheet/TIM-NGACH.xlsx", "/sheet/TIM-NGACH-MAU-US.xlsx"}
    index_rows = []
    for group, path, label in pages:
        html = fetch(BASE + path).decode("utf-8")
        title, md = convert_page(path, html, assets)
        dst = page_file(path)
        dst.parent.mkdir(parents=True, exist_ok=True)
        dst.write_text(md, encoding="utf-8")
        index_rows.append((group, path, label or title))
        print(f"  ✓ {path}")

    for a in sorted(assets):
        dst = OUT / a.strip("/")
        dst.parent.mkdir(parents=True, exist_ok=True)
        dst.write_bytes(fetch(BASE + a))
        print(f"  ✓ {a}")

    lines = ["# RX Studio Guide — bản sao offline", "",
             f"Nguồn: {BASE} · tải lại bằng `python3 scripts/sync_guide.py`.", ""]
    last = None
    for group, path, label in index_rows:
        if group != last:
            lines += ["", f"## {group or 'Chung'}", ""]
            last = group
        lines.append(f"- [{label}]({page_file(path).relative_to(OUT)})")
    (OUT / "README.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"Xong: {len(index_rows)} bài, {len(assets)} tệp đính kèm → {OUT.relative_to(ROOT)}/")
    return 0


if __name__ == "__main__":
    sys.exit(main())
