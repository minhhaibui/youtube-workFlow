"""Luật kiếm tiền YouTube (YPP) — phần code đếm được.

Nguồn: support.google.com/youtube/answer/1311392 (bản chép ở docs/youtube-policy/) và
support.google.com/youtube/answer/14328491 (nhãn nội dung AI). Ba mục chính:
Generic or Repetitive · Unsatisfying or Off-putting · AI Personas Related to Sensitive Topics.

Code đếm (độ lặp giữa các video, từ khoá nhạy cảm, mode ảnh chân thực, nhịp đăng);
AI chấm phần cần hiểu nghĩa (mạch kể, góc nhìn riêng) ở bước QC kịch bản.
"""
from __future__ import annotations

import datetime
import re

# Ngưỡng tự đặt — YouTube không công bố con số nào; đây là mức phòng ngừa.
BODY_OVERLAP_WARN = 0.12   # ≥12% cụm 5 từ của kịch bản đã có ở một video trước
HOOK_OVERLAP_WARN = 0.25   # hook mở bài giống hook video trước
MIN_DAYS_BETWEEN = 7       # luật 5 của guide

SENSITIVE = (
    "health", "medical", "medicine", "doctor", "diet", "weight loss", "supplement", "wellness", "remedy",
    "finance", "financial", "money", "invest", "stock", "crypto", "wealth", "trading", "retire",
    "legal", "lawyer", "law ", "tax", "politic", "election",
    "sức khỏe", "sức khoẻ", "y tế", "bệnh", "thuốc", "giảm cân", "tài chính", "đầu tư", "chứng khoán",
    "tiền ảo", "pháp luật", "pháp lý", "luật sư", "thuế", "chính trị", "bầu cử",
)
REALISTIC_MODES = {"Điện ảnh"}


# ---- câu chữ ký (slogan) --------------------------------------------------------
def _norm(s: str) -> str:
    return re.sub(r"[^\w]+", " ", s.lower()).strip()


def ensure_signature(paragraphs: list[str], line: str) -> list[str]:
    """HOOK trước, câu chữ ký ngay sau: chèn vào đầu đoạn 2 nếu AI quên.
    Không đặt ở giây đầu tiên — 15 giây đầu là để giữ người xem."""
    line = (line or "").strip()
    if not line or not paragraphs:
        return paragraphs
    if any(_norm(line) in _norm(p) for p in paragraphs[:2]):
        return paragraphs
    out = list(paragraphs)
    if len(out) == 1:
        out[0] = f"{out[0]} {line}"
    else:
        out[1] = f"{line} {out[1]}"
    return out


# ---- độ lặp giữa các video (Generic or Repetitive) ------------------------------
def shingles(text: str, n: int = 5) -> set[tuple[str, ...]]:
    w = re.findall(r"\w+", text.lower())
    return {tuple(w[i:i + n]) for i in range(len(w) - n + 1)}


def overlap(a: str, b: str, n: int = 5) -> float:
    """Tỉ lệ cụm n từ của `a` đã xuất hiện trong `b`."""
    sa, sb = shingles(a, n), shingles(b, n)
    return len(sa & sb) / len(sa) if sa else 0.0


def _strip(text: str, line: str) -> str:
    return re.sub(re.escape(line), " ", text, flags=re.I) if line else text


def similar_videos(store, vid: int) -> list[dict]:
    """So kịch bản video này với các video khác cùng kênh. Bỏ câu chữ ký ra trước khi so."""
    v = store.get("videos", vid)
    if not v.get("script"):
        return []
    ch = store.get("channels", v["parent"])
    sig = ch["profile"].get("anti_clone", {}).get("signature_line", "")
    body, hook = _strip(" ".join(v["script"]), sig), _strip(v["script"][0], sig)
    out = []
    for o in store.list("videos", v["parent"]):
        if o["id"] == vid or not o.get("script"):
            continue
        b = overlap(body, _strip(" ".join(o["script"]), sig))
        h = overlap(hook, _strip(o["script"][0], sig), 3)
        if b >= BODY_OVERLAP_WARN or h >= HOOK_OVERLAP_WARN:
            out.append({"id": o["id"], "title": o.get("title") or o["topic"], "body": round(b * 100),
                        "hook": round(h * 100)})
    return sorted(out, key=lambda x: -max(x["body"], x["hook"]))


def previous_hooks(store, ch_id: int, vid: int, k: int = 5) -> list[str]:
    """Hook của các video trước — đưa cho AI để tránh mở bài cùng một kiểu."""
    hooks = [o["script"][0] for o in store.list("videos", ch_id) if o["id"] != vid and o.get("script")]
    return hooks[-k:]


# ---- AI persona + chủ đề nhạy cảm --------------------------------------------------
def sensitive_hits(ch: dict) -> list[str]:
    p = ch.get("profile", {})
    text = " ".join(str(p.get(k, "")) for k in ("niche", "angle", "template")).lower() + " "
    return [k.strip() for k in SENSITIVE if k in text]


def persona_risk(ch: dict) -> str | None:
    """AI persona nói về sức khoẻ/pháp lý/tài chính/chính trị → không được kiếm tiền."""
    p = ch.get("profile", {})
    hits = sensitive_hits(ch)
    has_persona = p.get("narrator", {}).get("enabled") or p.get("format") == "Mascot / Host"
    if hits and has_persona:
        return (f"Ngách chạm chủ đề nhạy cảm ({', '.join(hits[:3])}) mà kênh có người dẫn AI — YouTube KHÔNG cho "
                "kiếm tiền với 'AI persona' khuyên về sức khoẻ/pháp lý/tài chính/chính trị. Tắt người dẫn, "
                "hoặc chỉ kể chuyện/giải thích, không đưa lời khuyên.")
    return None


def realistic(ch: dict) -> bool:
    p = ch.get("profile", {})
    return p.get("mode") in REALISTIC_MODES or p.get("van") == "realistic"


# ---- bảng kiểm trước khi đăng -------------------------------------------------------
def checklist(store, vid: int) -> list[dict]:
    """Mỗi dòng: level g (ổn) · y (xem lại) · r (phải làm/sửa), text."""
    v = store.get("videos", vid)
    ch = store.get("channels", v["parent"])
    d = store.video_dir(vid)
    out: list[dict] = []

    def add(level, text):
        out.append({"level": level, "text": text})

    # nhãn nội dung AI
    if realistic(ch):
        add("r", "Hình chân thực (mode Điện ảnh) → khi upload BẬT 'Altered or synthetic content' = Yes. "
                 "Bật nhãn không mất kiếm tiền; giấu mới bị phạt.")
    else:
        add("g", "Hình cách điệu/hoạt hình → không bắt buộc bật nhãn AI (giọng AI, kịch bản AI cũng không bắt buộc).")
    if (d / "music.mp3").exists():
        add("y", "Có nhạc nền: nếu nhạc do AI tạo (Suno…) thì bật nhãn AI — YouTube liệt kê nhạc AI trong ví dụ phải bật.")

    # ảnh thật (HyperFrames): phải có nguồn + giấy phép dùng được
    if v.get("engine") == "hyperframes":
        from .hyperframes import is_photo

        photos = [s for s in v.get("scenes") or [] if is_photo(s)]
        no_credit = [s["n"] for s in photos if not (s.get("photo_credit") or "").strip()]
        if no_credit:
            add("r", f"Ảnh thật cảnh {', '.join(map(str, no_credit[:8]))} chưa ghi nguồn/giấy phép — chỉ dùng ảnh public "
                     "domain hoặc CC (Wikimedia Commons, Library of Congress, bảo tàng open access), ghi nguồn để tránh "
                     "khiếu nại bản quyền.")
        elif photos:
            add("g", f"{len(photos)} ảnh thật đều đã ghi nguồn (tự thêm vào mục Image credits của mô tả). Kiểm lại "
                     "giấy phép CC BY/BY-SA có yêu cầu ghi tên tác giả + giấy phép đúng cách chưa.")

    # persona nhạy cảm
    risk = persona_risk(ch)
    if risk:
        add("r", risk)

    # độ lặp
    sim = similar_videos(store, vid)
    for s in sim[:3]:
        add("y", f"Giống video #{s['id']} '{s['title']}': {s['body']}% đoạn văn, hook {s['hook']}% — "
                 "viết lại phần trùng để mỗi video 'khác biệt thật' (luật Generic or Repetitive).")
    if not sim and v.get("script"):
        add("g", "Kịch bản không lặp đoạn văn/hook với các video trước của kênh.")

    # AI chấm phần cần hiểu nghĩa
    q = v.get("qc") or {}
    if "narrative_arc_ok" in q:
        if not q["narrative_arc_ok"]:
            add("r", "Máy chấm: kịch bản chưa có mạch kể rõ — dễ bị coi là 'slideshow không có narrative'.")
        if q.get("reads_like_reference"):
            add("r", "Máy chấm: kịch bản đọc như bài bách khoa/đọc lại tài liệu — thêm phân tích, góc nhìn riêng.")
        if q.get("shock_without_story"):
            add("y", "Máy chấm: có đoạn bạo lực/mất mát chỉ để gây sốc — gắn nó vào mạch kể hoặc bỏ.")
        if q.get("advice_on_sensitive"):
            add("r", "Máy chấm: có câu khuyên như chuyên gia về sức khoẻ/pháp lý/tài chính/chính trị — bỏ.")
        n = len(q.get("insight_lines") or [])
        add("g" if n >= 3 else "y", f"{n} câu thể hiện góc nhìn riêng của kênh (nên ≥ 3).")

    # câu chữ ký
    sig = ch["profile"].get("anti_clone", {}).get("signature_line", "")
    if sig and v.get("script") and any(_norm(sig) in _norm(p) for p in v["script"][:2]):
        add("g", f"Câu chữ ký sau hook: “{sig}”")
    elif not sig:
        add("y", "Kênh chưa có câu chữ ký — đặt ở Hồ sơ › Cổng chống clone.")
    elif v.get("script"):
        add("y", f"Kịch bản chưa có câu chữ ký “{sig}” sau hook — mở lại ô ④ để chèn.")

    # nhịp đăng
    last = [o.get("finished_at") for o in store.list("videos", v["parent"])
            if o["id"] != vid and o.get("finished_at")]
    if last:
        gap = (datetime.date.today() - datetime.date.fromisoformat(max(last))).days
        if gap < MIN_DAYS_BETWEEN:
            add("y", f"Video trước xong cách đây {gap} ngày — giai đoạn thử nên đăng cách nhau ≥ {MIN_DAYS_BETWEEN} ngày. "
                     "Đăng dày là dấu hiệu 'mass-produced'.")

    add("y", "Người duyệt YPP đọc cả tên kênh, mục About, tiêu đề/thumbnail — viết About nói rõ kênh làm gì, "
             "nguồn tư liệu từ đâu.")
    return out
