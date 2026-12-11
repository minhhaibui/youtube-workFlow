#!/usr/bin/env python3
"""Ô 4 · Đọc số: tính BỘI SỐ từng video của kênh bạn và chấm CỬA 20.000 view.

    python3 scripts/boi_so.py kenh/<ten-kenh>/video-log.csv

CSV cần 3 cột: tieu_de, ngay_dang (YYYY-MM-DD), view
  bội số  = view ÷ TRUNG VỊ 20 video gần nhất của CHÍNH kênh bạn (không phải trung bình)
  ≥ 2×    = ăn  → làm thêm 2-3 video cùng nhóm chủ đề
  ≤ 0,5×  = chết → mổ: CTR thấp thì sửa đóng gói, CTR ổn mà người xem bỏ sớm thì sửa hook/nhịp
  cửa     = có video nào ≥ 20.000 view chưa (sau 10 video + chờ view chín 3 tháng)
"""
import csv
import sys
from datetime import date
from statistics import median

CUA = 20_000


def main():
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    with open(sys.argv[1], newline="", encoding="utf-8-sig") as f:
        rows = [r for r in csv.DictReader(f) if (r.get("view") or "").strip()]
    if not rows:
        sys.exit("Chưa có dòng nào có view.")

    vids = sorted(
        ((r["tieu_de"], date.fromisoformat(r["ngay_dang"].strip()), int(r["view"].replace(".", "").replace(",", ""))) for r in rows),
        key=lambda x: x[1],
    )
    moc = median(v for _, _, v in vids[-20:])
    today = date.today()

    print(f"Trung vị {min(20, len(vids))} video gần nhất: {moc:,.0f} view\n")
    print(f"{'#':>2}  {'ngày':10}  {'tuổi':>5}  {'view':>9}  {'bội':>6}  tiêu đề")
    for i, (t, d, v) in enumerate(vids, 1):
        age = (today - d).days
        boi = v / moc if moc else 0
        tag = "  ← ĂN" if boi >= 2 else ("  ← chết" if boi <= 0.5 else "")
        print(f"{i:>2}  {d}  {age:>4}d  {v:>9,}  ×{boi:>4.2f}  {t}{tag}")

    gaps = [(vids[i][1] - vids[i - 1][1]).days for i in range(1, min(len(vids), 10))]
    if any(g < 7 for g in gaps):
        print("\n⚠️  Có video trong 10 video đầu đăng cách video trước < 7 ngày. Giai đoạn thử phải đợi đủ 7 ngày.")

    passed = [t for t, _, v in vids if v >= CUA]
    print()
    if passed:
        print(f"CỬA: ĐẠT. {len(passed)} video ≥ {CUA:,} view. Chuyển sang cày 3-4 video/tuần, từ giờ được đổi khuôn, GIỮ Angle.")
    elif len(vids) < 10:
        print(f"CỬA: chưa kết luận được. Mới {len(vids)}/10 video. Chưa đủ 10 thì chưa được bỏ.")
    elif (today - vids[9][1]).days < 90:
        print("CỬA: đủ 10 video nhưng video thứ 10 chưa đủ 3 tháng, view chưa chín. Đợi.")
    else:
        print("CỬA: CHƯA ĐẠT. 10 video đều dưới 20.000. Bỏ nhóm này, lấy NHÓM SỐ 2 (không đổi Angle).")


if __name__ == "__main__":
    main()
