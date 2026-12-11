#!/usr/bin/env python3
"""Chạy 3 phép kiểm của guide trên file CSV cào từ Apify, rồi xuất bảng sạch để dán vào prompt.

    python3 scripts/kiem_apify.py du-lieu.csv --kenh "Genius History" [--tong-view 1234567] [--gioi-han 100]

Phép kiểm (Phần C · Bộ công cụ):
  1. Dòng thiếu tiêu đề / view / ngày            → loại, in ra
  2. Tổng view các dòng > tổng view cả kênh      → có dòng rác (cần --tong-view)
  3. Số dòng = giới hạn cào (100)                → bản cào bị cắt, cửa 3 phải đọc trên YouTube
Thêm: cảnh báo Shorts/Streams lẫn vào, và file chứa nhiều hơn một kênh (dán nhầm file).

Đầu ra (stdout): tiêu đề<TAB>view<TAB>ngày YYYY-MM-DD, view viết liền, sắp mới → cũ.
"""
import argparse
import csv
import re
import sys
from datetime import datetime

COLS = {
    "title": ["title", "tiêu đề"],
    "views": ["viewcount", "views", "view"],
    "date": ["date", "uploaddate", "publishedat", "published"],
    "type": ["type"],
    "duration": ["duration"],
    "channel": ["channelname", "channel name", "channel"],
}


def pick(header, key):
    norm = {h.lower().replace("_", "").strip(): h for h in header}
    for cand in COLS[key]:
        if cand.replace("_", "") in norm:
            return norm[cand.replace("_", "")]
    return None


def to_int(s):
    digits = re.sub(r"[^\d]", "", s or "")
    return int(digits) if digits else None


def to_date(s):
    s = (s or "").strip()
    for fmt in ("%Y-%m-%dT%H:%M:%S.%fZ", "%Y-%m-%dT%H:%M:%SZ", "%Y-%m-%dT%H:%M:%S%z", "%Y-%m-%d", "%m/%d/%Y", "%d/%m/%Y"):
        try:
            return datetime.strptime(s, fmt).date()
        except ValueError:
            pass
    m = re.match(r"(\d{4}-\d{2}-\d{2})", s)
    return datetime.strptime(m.group(1), "%Y-%m-%d").date() if m else None


def seconds(s):
    parts = [p for p in re.split(r"[:]", (s or "").strip()) if p.isdigit()]
    total = 0
    for p in parts:
        total = total * 60 + int(p)
    return total if parts else None


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("csv")
    ap.add_argument("--kenh", required=True, help="tên kênh bạn KHAI là đang dán (chốt chặn dán nhầm)")
    ap.add_argument("--tong-view", type=int, help="tổng view cả kênh (trang Giới thiệu) cho phép kiểm 2")
    ap.add_argument("--gioi-han", type=int, default=100, help="Max videos đã đặt khi cào (mặc định 100)")
    a = ap.parse_args()

    with open(a.csv, newline="", encoding="utf-8-sig") as f:
        rows = list(csv.DictReader(f))
    if not rows:
        sys.exit("File rỗng.")
    header = rows[0].keys()
    c = {k: pick(header, k) for k in COLS}
    for need in ("title", "views", "date"):
        if not c[need]:
            sys.exit(f"Không tìm thấy cột {need}. Các cột có: {', '.join(header)}")

    warn = lambda msg: print("⚠️  " + msg, file=sys.stderr)
    ok, bad, short = [], [], []
    for i, r in enumerate(rows, start=2):
        title, views, date = (r.get(c["title"]) or "").strip(), to_int(r.get(c["views"])), to_date(r.get(c["date"]))
        if not title or views is None or date is None:
            bad.append(i)
            continue
        kind = (r.get(c["type"]) or "").lower() if c["type"] else ""
        dur = seconds(r.get(c["duration"])) if c["duration"] else None
        if kind in ("short", "shorts", "stream", "live") or (dur is not None and dur < 120):
            short.append(title)
        ok.append((title, views, date))

    channels = {(r.get(c["channel"]) or "").strip() for r in rows} - {""} if c["channel"] else set()
    print(f"Kênh khai: {a.kenh} · Kênh trong file: {', '.join(sorted(channels)) or '(không có cột kênh)'} · {len(rows)} dòng", file=sys.stderr)
    if len(channels) > 1:
        warn(f"File có {len(channels)} kênh. Prompt 1 chỉ nhận MỘT kênh.")
    if channels and not any(a.kenh.lower() in ch.lower() for ch in channels):
        warn("Tên kênh khai KHÔNG khớp dữ liệu. DỪNG, có thể dán nhầm file.")

    # Phép kiểm 1
    if bad:
        warn(f"Kiểm 1: loại {len(bad)} dòng thiếu dữ liệu (dòng {', '.join(map(str, bad))}).")
    else:
        print("✓ Kiểm 1: không dòng nào thiếu tiêu đề / view / ngày.", file=sys.stderr)
    # Phép kiểm 2
    total = sum(v for _, v, _ in ok)
    if a.tong_view is None:
        print(f"· Kiểm 2: tổng view các dòng = {total}. Thêm --tong-view để so với tổng cả kênh.", file=sys.stderr)
    elif total > a.tong_view:
        warn(f"Kiểm 2: tổng view các dòng ({total}) > tổng view kênh ({a.tong_view}). Chắc chắn có dòng rác.")
    else:
        print(f"✓ Kiểm 2: tổng view các dòng ({total}) ≤ tổng view kênh.", file=sys.stderr)
    # Phép kiểm 3
    if len(rows) >= a.gioi_han:
        warn(f"Kiểm 3: {len(rows)} dòng = giới hạn cào. Bản cào BỊ CẮT, video cũ nhất phải xem trên YouTube.")
    else:
        print(f"✓ Kiểm 3: {len(rows)} dòng < giới hạn {a.gioi_han}, không bị cắt.", file=sys.stderr)
    if short:
        warn(f"{len(short)} dòng là Shorts/Stream/dưới 2 phút, đã loại khỏi bảng dưới. Lần cào sau đặt Max shorts = 0, Max streams = 0.")

    ok = [row for row in ok if row[0] not in set(short)]
    ok.sort(key=lambda x: x[2], reverse=True)
    print(f"\n# Dữ liệu kênh: {a.kenh} · {len(ok)} dòng", file=sys.stderr)
    for title, views, date in ok:
        print(f"{title}\t{views}\t{date.isoformat()}")


if __name__ == "__main__":
    main()
