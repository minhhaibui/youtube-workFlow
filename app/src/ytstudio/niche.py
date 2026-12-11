"""Phần C — tìm ngách. Mọi phép ĐẾM làm bằng code (chính xác, không đoán);
AI chỉ làm việc cần hiểu nghĩa: đọc ANGLE, chia nhóm, kê chủ đề."""
from __future__ import annotations

import re
from collections import Counter, defaultdict
from datetime import date
from statistics import median

from .youtube import age_days

CUA = 20_000          # một con số cho cả quy trình
MIN_AGE_DAYS = 90     # video phải "ăn xong" view
MIN_RULER_VIDEOS = 5
MIN_GROUP_VIDEOS = 5
MIN_GROUP_CHANNELS = 3
MIN_CONTENT_SECONDS = 120
ARTICLES = {"the", "a", "an"}


def words(title: str) -> list[str]:
    ws = re.findall(r"[\w']+", title.lower())
    while ws and ws[0] in ARTICLES:
        ws = ws[1:]
    return ws


def content_only(videos: list[dict]) -> list[dict]:
    """Loại video không phải nội dung: dưới 2 phút, live."""
    return [v for v in videos if not v.get("live") and (v.get("duration_s") or 999) >= MIN_CONTENT_SECONDS]


def find_template(titles: list[str]) -> dict:
    """Cụm mở đầu DÀI NHẤT lặp QUÁ NỬA số tiêu đề (bỏ mạo từ đầu câu).
    `titles` phải là 20 tiêu đề mới nhất (hoặc ít hơn nếu kênh ít video)."""
    tw = [words(t) for t in titles if t.strip()]
    total = len(tw)
    if not total:
        return {"phrase": None, "count": 0, "total": 0}
    for n in range(max(len(w) for w in tw), 0, -1):
        counts = Counter(tuple(w[:n]) for w in tw if len(w) > n)  # phải còn chỗ trống sau cụm
        if not counts:
            continue
        prefix, c = counts.most_common(1)[0]
        if c * 2 > total:
            return {"phrase": " ".join(prefix), "count": c, "total": total}
    return {"phrase": None, "count": 0, "total": total}


def has_phrase(title: str, phrase: str) -> bool:
    return " ".join(words(title)).startswith(phrase.lower())


_TAILS = [r"\s+in\s+(?:just\s+)?\d+\s+min(?:ute)?s?\b.*$", r"\s*[|\(\[].*$", r"\s+explained\b.*$",
          r"\s*[-–—:]\s.*$", r"[?!.]+$"]


def topic_of(title: str, phrase: str) -> str:
    """Phần tiêu đề SAU khuôn, cắt đuôi kiểu 'in 11 Minutes', '| Documentary'."""
    raw = title.strip()
    # vị trí sau cụm khuôn trong tiêu đề gốc (giữ nguyên hoa/thường)
    pattern = r"^(?:(?:the|a|an)\s+)*" + r"\W+".join(re.escape(w) for w in phrase.split()) + r"\W*"
    m = re.match(pattern, raw, flags=re.I)
    rest = raw[m.end():] if m else raw
    for t in _TAILS:
        rest = re.sub(t, "", rest, flags=re.I)
    return rest.strip() or raw


def latest(videos: list[dict], n: int = 20) -> list[dict]:
    return sorted(videos, key=lambda v: v["date"], reverse=True)[:n]


def step1_scout(videos: list[dict], today: date | None = None, scrape_limit: int = 100) -> dict:
    """Bước 1 · kênh chỉ đường: 3 cửa."""
    content = content_only(videos)
    tpl = find_template([v["title"] for v in latest(content)])
    top = max((v["views"] for v in videos), default=0)
    oldest = min((v["date"] for v in videos), default=None)
    truncated = len(videos) >= scrape_limit
    months = round(age_days(oldest, today) / 30.4, 1) if oldest else None
    gates = {
        "khuon": tpl["phrase"] is not None,
        "an_that": top > CUA,
        "moi": (not truncated) and months is not None and months < 24,
    }
    return {
        "template": tpl, "top_views": top, "oldest": oldest, "oldest_months": months,
        "truncated": truncated, "gates": gates, "passed": all(gates.values()),
    }


def ruler_check(channel: str, videos: list[dict], phrase: str, today: date | None = None) -> dict:
    """Bước 2 · một kênh làm thước: cụm lặp phải chứa khuôn + ≥5 video >3 tháng + trung vị ≥ 20.000."""
    content = content_only(videos)
    tpl = find_template([v["title"] for v in latest(content)])
    runs_mine = bool(tpl["phrase"]) and phrase.lower() in tpl["phrase"]
    carrying = [v for v in content if has_phrase(v["title"], phrase)]
    aged = [v for v in carrying if age_days(v["date"], today) > MIN_AGE_DAYS]
    med = median(v["views"] for v in aged) if aged else 0
    reason = None
    if not runs_mine:
        reason = f"khuôn KHÁC: {tpl['phrase']}" if tpl["phrase"] else "không có khuôn"
    elif len(aged) < MIN_RULER_VIDEOS:
        reason = f"chưa đủ tuổi làm thước ({len(aged)} video > 3 tháng)"
    elif med < CUA:
        reason = f"trung vị {int(med):,} < 20.000".replace(",", ".")
    return {
        "channel": channel, "template": tpl, "runs_mine": runs_mine,
        "carrying": len(carrying), "aged": len(aged), "median": med,
        "in_kho": reason is None, "reason": reason,
        "rows": [{"channel": channel, "topic": topic_of(v["title"], phrase), "title": v["title"],
                  "views": v["views"], "date": v["date"],
                  "multiple": round(v["views"] / med, 2) if med else None}
                 for v in sorted(aged, key=lambda v: topic_of(v["title"], phrase).lower())],
    }


def build_kho(ruler_results: list[dict]) -> list[dict]:
    """KHO = video mang khuôn, đủ 3 tháng, của các kênh vào kho. Sắp theo KÊNH rồi CHỦ ĐỀ
    (không theo bội số — bước chia nhóm không được nhìn thứ hạng)."""
    rows = [r for res in ruler_results if res["in_kho"] for r in res["rows"]]
    return sorted(rows, key=lambda r: (r["channel"].lower(), r["topic"].lower()))


def group_table(kho: list[dict], groups: list[str]) -> list[dict]:
    """Bước 3 · tờ 3-NHOM: mỗi nhóm mấy video, mấy kênh, bội trung vị, đủ điều kiện?"""
    assert len(groups) == len(kho), "số dòng nhóm phải bằng số dòng kho"
    by: dict[str, list[dict]] = defaultdict(list)
    for row, g in zip(kho, groups):
        by[g.strip().upper()].append(row)
    table = []
    for g, rows in by.items():
        chans = {r["channel"] for r in rows}
        mults = [r["multiple"] for r in rows if r["multiple"] is not None]
        table.append({
            "group": g, "videos": len(rows), "channels": len(chans), "channel_names": sorted(chans),
            "median_multiple": round(median(mults), 2) if mults else 0,
            "eligible": len(rows) >= MIN_GROUP_VIDEOS and len(chans) >= MIN_GROUP_CHANNELS,
            "topics": [r["topic"] for r in rows],
        })
    return sorted(table, key=lambda t: (not t["eligible"], -t["median_multiple"]))


def is_tie(a: float, b: float, margin: float = 0.13) -> bool:
    return abs(a - b) < margin


def land_verdict(n: int) -> str:
    if n >= 20:
        return "rong"
    if n >= 15:
        return "sat"
    return "can"


def multiples_of(videos: list[dict], window: int = 20) -> tuple[float, list[dict]]:
    """Ô 4: bội số video của CHÍNH kênh bạn = view ÷ trung vị 20 video gần nhất."""
    if not videos:
        return 0, []
    vs = sorted(videos, key=lambda v: v["date"])
    moc = median(v["views"] for v in vs[-window:])
    return moc, [{**v, "multiple": round(v["views"] / moc, 2) if moc else 0} for v in vs]


def gate_10(videos: list[dict], today: date | None = None) -> dict:
    """CỬA sau 10 video: có video nào ≥ 20.000 view? Chờ video thứ 10 đủ 3 tháng mới kết luận đỏ."""
    vs = sorted(videos, key=lambda v: v["date"])
    passed = [v for v in vs if v["views"] >= CUA]
    too_fast = [vs[i]["title"] for i in range(1, min(len(vs), 10)) if age_days(vs[i - 1]["date"], today) - age_days(vs[i]["date"], today) < 7]
    if passed:
        state = "dat"
    elif len(vs) < 10:
        state = "chua_du"
    elif age_days(vs[9]["date"], today) < 90:
        state = "cho_chin"
    else:
        state = "chua_dat"
    return {"state": state, "passed": passed, "count": len(vs), "too_fast": too_fast}
