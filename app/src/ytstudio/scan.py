"""Đo nhanh nhiều ngách cùng lúc — chọn ngách nào đáng đưa vào Ô 1 (Tìm ngách).

Không cần YouTube API key: đọc thẳng trang tìm kiếm + tab Videos của YouTube (ytInitialData),
KHÔNG gửi cookie → không đụng feed của tài khoản theo dõi nào.

Code đếm (sub, trung vị 20 video, khuôn, cờ từng kênh, điểm ngách); phần "hợp app · RPM · an toàn"
là đánh giá cảm tính ghi sẵn trong NICHES — giao diện ghi rõ như vậy.
Đây là đo SƠ BỘ, không thay cho Tìm ngách đầy đủ: kết quả tìm kiếm nghiêng về kênh to.
"""
from __future__ import annotations

import json
import re
import statistics
import threading
import time
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime
from urllib.parse import quote

from . import niche

UA = ("Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 "
      "(KHTML, like Gecko) Chrome/128 Safari/537.36")
SP_THIS_YEAR = ["EgQIBRgC", "EgQIBRgD"]   # năm nay + dài >20 phút · năm nay + 4-20 phút
MAX_CHANNELS = 14

SMALL_SUBS = 15_000        # cửa 2 của guide
YOUNG_VIDEOS = 50          # "kênh trẻ": còn ít video
YOUNG_MEDIAN = 50_000
YOUNG_MAX_SUBS = 200_000   # to hơn mức này thì không còn chứng minh được "người mới chen được"
MEDIA_VIDEOS = 1000        # kênh tin tức / podcast / tổ chức — không so được với kênh faceless
FALLING = 0.3              # trung vị 5 video mới < 30% trung vị 20 → kênh đang tụt
DEAD_MEDIAN = 1_000        # kênh nhỏ mà trung vị dưới mức này = làm mà không ai xem

# fit/rpm/safe: 0-2, đánh giá cảm tính (AI), KHÔNG phải số đo
NICHES = [
    {"id": "lich-su-dai", "name": "Lịch sử toàn tập (quốc gia, đế chế)", "fit": 2, "rpm": 1, "safe": 1,
     "queries": ["the entire history of", "history of the roman empire documentary"],
     "note": "Nhu cầu rất lớn. Tránh chiến tranh/tôn giáo/chính trị để khỏi bị tắt quảng cáo. Video dài → tốn ảnh."},
    {"id": "lich-su-ngu", "name": "Lịch sử kể trước giờ ngủ", "fit": 2, "rpm": 0, "safe": 2,
     "queries": ["boring history for sleep", "bedtime history documentary"],
     "note": "Video 1-3 giờ, người xem ngủ nên RPM thấp, nhiều kênh AI."},
    {"id": "nhan-vat", "name": "Tiểu sử nhân vật lịch sử", "fit": 2, "rpm": 1, "safe": 1,
     "queries": ["the untold story of the man who", "biography documentary history"],
     "note": "Hợp ảnh minh hoạ, cần nhân vật nhất quán — app làm được."},
    {"id": "van-minh-co", "name": "Nền văn minh cổ đại", "fit": 2, "rpm": 1, "safe": 2,
     "queries": ["ancient civilizations documentary", "lost civilization explained"],
     "note": "Ảnh AI dễ vẽ, an toàn quảng cáo."},
    {"id": "vu-tru", "name": "Vũ trụ giải thích", "fit": 2, "rpm": 1, "safe": 2,
     "queries": ["every explained in minutes space", "the universe explained documentary"],
     "note": "Không có người thật trong hình, ảnh AI dễ, an toàn quảng cáo."},
    {"id": "vu-tru-dang-so", "name": "Vũ trụ đáng sợ", "fit": 2, "rpm": 1, "safe": 2,
     "queries": ["is far more terrifying than you think", "scariest things in the universe"],
     "note": "Góc cảm xúc 'đáng sợ' của vũ trụ."},
    {"id": "khoa-hoc-gia-dinh", "name": "Khoa học 'nếu như…'", "fit": 2, "rpm": 1, "safe": 2,
     "queries": ["what would happen if explained", "science explained documentary"],
     "note": "Giả định khoa học, minh hoạ tự do."},
    {"id": "dong-vat", "name": "Động vật & đại dương", "fit": 1, "rpm": 1, "safe": 2,
     "queries": ["deep sea creatures explained", "animal facts documentary"],
     "note": "Người xem quen footage thật, ảnh AI dễ lộ."},
    {"id": "co-the", "name": "Cơ thể người", "fit": 2, "rpm": 2, "safe": 1,
     "queries": ["what happens to your body when", "human body explained"],
     "note": "RPM sức khoẻ cao nhưng dễ dính luật lời khuyên y tế."},
    {"id": "tam-ly", "name": "Tâm lý học", "fit": 2, "rpm": 2, "safe": 1,
     "queries": ["the psychology of", "psychology explained documentary"],
     "note": "Không được đưa lời khuyên chuyên gia (policy.py)."},
    {"id": "triet-hoc", "name": "Triết học", "fit": 2, "rpm": 1, "safe": 2,
     "queries": ["philosophy explained documentary", "stoicism explained"],
     "note": "Kênh to (Eternalised) đã chiếm, cần góc riêng."},
    {"id": "than-thoai", "name": "Thần thoại", "fit": 2, "rpm": 1, "safe": 2,
     "queries": ["greek mythology explained", "mythology stories documentary"],
     "note": "Nhân vật cố định, hợp ảnh minh hoạ."},
    {"id": "bi-an", "name": "Bí ẩn chưa giải", "fit": 2, "rpm": 1, "safe": 1,
     "queries": ["unsolved mysteries documentary", "strangest mysteries explained"],
     "note": "Dễ trượt sang tội phạm → tắt quảng cáo."},
    {"id": "dia-ly", "name": "Địa lý giải thích", "fit": 1, "rpm": 1, "safe": 1,
     "queries": ["why this country exists geography", "geography explained why"],
     "note": "Cần bản đồ chính xác — ảnh AI hay vẽ sai chữ."},
    {"id": "kinh-te", "name": "Kinh tế đời thường", "fit": 2, "rpm": 2, "safe": 2,
     "queries": ["why is so expensive explained", "the economics of"],
     "note": "RPM gần tài chính."},
    {"id": "cong-ty", "name": "Thăng trầm công ty / thương hiệu", "fit": 2, "rpm": 2, "safe": 2,
     "queries": ["the rise and fall of company", "how company makes money explained"],
     "note": "Đã đo 25/09: nhiều kênh AI mới gần 0 view (Nokia)."},
    {"id": "lich-su-cong-nghe", "name": "Lịch sử công nghệ / phần mềm", "fit": 2, "rpm": 2, "safe": 2,
     "queries": ["the untold story of software", "history of computers documentary"],
     "note": "Lợi thế của dev. Đã đo 25/09: chưa thấy kênh trẻ thắng ở thị trường Mỹ."},
    {"id": "cong-nghe-hoat-dong", "name": "Công nghệ hoạt động thế nào", "fit": 1, "rpm": 2, "safe": 2,
     "queries": ["how it actually works explained", "how computers actually work"],
     "note": "Kênh thắng thường dùng hoạt hình kỹ thuật chính xác."},
    {"id": "tham-hoa-ky-thuat", "name": "Thảm hoạ kỹ thuật / phần mềm", "fit": 2, "rpm": 2, "safe": 1,
     "queries": ["engineering disaster documentary", "the software bug that"],
     "note": "Có người chết → một số video bị hạn chế quảng cáo."},
    {"id": "phat-minh", "name": "Phát minh & đồ vật đời thường", "fit": 2, "rpm": 1, "safe": 2,
     "queries": ["how was invented history of", "the surprising history of everyday objects"],
     "note": "Kênh Hindi đang thắng lớn với khuôn này; tiếng Anh chưa rõ."},
    {"id": "tuong-lai", "name": "Tương lai & dòng thời gian", "fit": 2, "rpm": 1, "safe": 2,
     "queries": ["timeline of the far future", "what the world will look like in"],
     "note": "Minh hoạ tự do, không cần fact lịch sử."},
    {"id": "thanh-pho", "name": "Siêu dự án & thành phố", "fit": 1, "rpm": 2, "safe": 2,
     "queries": ["megaprojects explained", "the history of the city documentary"],
     "note": "Người xem muốn thấy công trình thật."},
    {"id": "ngon-ngu", "name": "Ngôn ngữ & chữ viết", "fit": 2, "rpm": 1, "safe": 2,
     "queries": ["history of the english language", "why languages explained"],
     "note": "Ảnh AI vẽ chữ hay méo — cẩn thận."},
    {"id": "kinh-doanh-thoi-su", "name": "Kinh doanh theo chuyện đang xảy ra", "fit": 2, "rpm": 2, "safe": 2,
     "queries": ["why is taking over america", "the collapse of company explained"],
     "note": "Khác 'thăng trầm công ty' ở chỗ kể chuyện ĐANG xảy ra, không kể lại chuyện cũ. Mẫu: @InvisibleGameCo."},
    {"id": "kich-ban-ai", "name": "Kịch bản tương lai AI / công nghệ", "fit": 2, "rpm": 2, "safe": 1,
     "queries": ["ai takeover realistic scenario", "what would actually happen if ai"],
     "note": "Gần chuyên môn dev. Mẫu: @AISpecies. Cẩn thận nội dung gây hoang mang, nhãn AI."},
    {"id": "de-che-nguoi-giau", "name": "Mổ xẻ đế chế người giàu / doanh nhân", "fit": 1, "rpm": 2, "safe": 1,
     "queries": ["how he built a million dollar empire", "exposing empire business breakdown"],
     "note": "Nói về người thật còn sống → cẩn thận phỉ báng, không dùng ảnh AI chân thực mặt họ."},
    {"id": "quan-su", "name": "Lịch sử quân sự", "fit": 2, "rpm": 1, "safe": 0,
     "queries": ["military history documentary", "the battle that changed history"],
     "note": "View cao nhưng bạo lực → tắt quảng cáo nhiều."},
    # thêm 2026-09-26: nhóm thiên nhiên / cổ đại (đo tay qua Chrome trước, xem kenh/_tong-hop-ngach.md)
    {"id": "doi-song-xua", "name": "Đời sống con người thời xưa", "fit": 2, "rpm": 1, "safe": 2,
     "queries": ["what life was like in medieval times", "why it sucked to be a"],
     "note": "Góc 'một ngày của người thường' — chứa được Ai Cập, tiền sử, trung cổ. Mẫu: @BarelyEvolved, @BeginningToNoww (NO AI)."},
    {"id": "tien-su", "name": "Người tiền sử", "fit": 0, "rpm": 1, "safe": 2,
     "queries": ["life million years ago early humans", "prehistoric humans documentary"],
     "note": "Kênh thắng dùng video AI giống thật (Veo/Kling) — HyperFrames không làm được. Trend nóng, dễ bão hoà nhanh."},
    {"id": "ky-bang-ha", "name": "Kỷ băng hà & thú khổng lồ", "fit": 2, "rpm": 1, "safe": 2,
     "queries": ["ice age megafauna documentary", "megafauna that would have eaten you"],
     "note": "Mẫu: @JackdawJPG — nhân vật hoạt hình phẳng + ảnh thật."},
    {"id": "khung-long", "name": "Khủng long & kỷ tiền sử", "fit": 1, "rpm": 1, "safe": 2,
     "queries": ["dinosaur documentary", "how long you'd last in every prehistoric era"],
     "note": "Nhiều kênh trẻ con/AI; kênh thắng trộn bản đồ + tranh + vẽ nét."},
    {"id": "dai-duong-sau", "name": "Đại dương sâu", "fit": 0, "rpm": 1, "safe": 2,
     "queries": ["what lives at the bottom of the ocean", "mariana trench documentary"],
     "note": "Kênh thắng dùng footage ROV thật + người dẫn → vướng bản quyền."},
    {"id": "sa-mac", "name": "Sa mạc", "fit": 0, "rpm": 1, "safe": 2,
     "queries": ["desert documentary", "life in the sahara desert"],
     "note": "Chủ yếu kênh du lịch/footage thật."},
    {"id": "ai-cap", "name": "Ai Cập cổ đại", "fit": 2, "rpm": 1, "safe": 1,
     "queries": ["ancient egypt documentary", "life in ancient egypt"],
     "note": "Kênh mới thắng đa số là tôn giáo tiếng Urdu/Hindi (Musa–Pharaoh)."},
    {"id": "trai-dat", "name": "Lịch sử Trái Đất", "fit": 2, "rpm": 1, "safe": 2,
     "queries": ["history of earth documentary", "how earth formed"],
     "note": "Minh hoạ tự do, nhiều kênh AI dài 2-3 giờ."},
    {"id": "rome-hy-lap", "name": "Rome & Hy Lạp cổ", "fit": 1, "rpm": 1, "safe": 1,
     "queries": ["life in ancient rome", "ancient greece documentary"],
     "note": "Kênh thắng mới là vlog người thật hoặc tái dựng AI."},
    {"id": "noi-xa-xoi", "name": "Rừng & nơi xa xôi", "fit": 0, "rpm": 1, "safe": 2,
     "queries": ["amazon rainforest documentary", "most remote places on earth"],
     "note": "Kênh thắng là vlog/footage thật."},
    # thêm 2026-09-27: user đề xuất
    {"id": "vu-khi-co", "name": "Vũ khí cổ đại", "fit": 2, "rpm": 1, "safe": 1,
     "queries": ["ancient weapons documentary", "the weapon that changed history"],
     "note": "Ảnh bảo tàng public domain nhiều. Kênh mạnh hay là người thật cầm vũ khí; tả cách giết chi tiết → dễ bị giới hạn quảng cáo."},
]


# ---- tải trang -------------------------------------------------------------

def http_fetch(url: str) -> str:
    import httpx

    for i in range(3):
        try:
            r = httpx.get(url, headers={"User-Agent": UA, "Accept-Language": "en-US,en;q=0.9"},
                          timeout=25, follow_redirects=True)
            if r.status_code == 200:
                return r.text
        except httpx.HTTPError:
            pass
        time.sleep(1.5 * (i + 1))
    return ""


def initial_data(html: str) -> dict:
    key = "var ytInitialData = "
    i = html.find(key)
    if i < 0:
        return {}
    try:
        return json.JSONDecoder().raw_decode(html, i + len(key))[0]
    except ValueError:
        return {}


def _walk(o, key, out):
    if isinstance(o, dict):
        if key in o:
            out.append(o[key])
        for v in o.values():
            _walk(v, key, out)
    elif isinstance(o, list):
        for v in o:
            _walk(v, key, out)
    return out


def _txt(t) -> str:
    if not t:
        return ""
    return t.get("simpleText") or "".join(r.get("text", "") for r in t.get("runs", []))


def parse_count(s: str | None) -> float | None:
    """'1.2K views' → 1200 · '33.5K' → 33500 · 'No views' → 0."""
    if not s:
        return None
    if re.search(r"no views", s, re.I):
        return 0
    m = re.search(r"(\d[\d.]*)\s*([KMB])?", s.replace(",", ""), re.I)
    if not m:
        return None
    return float(m.group(1)) * {"K": 1e3, "M": 1e6, "B": 1e9}.get((m.group(2) or "").upper(), 1)


def parse_search(data: dict) -> list[dict]:
    out = []
    for v in _walk(data, "videoRenderer", []):
        run = ((v.get("ownerText") or {}).get("runs") or [{}])[0]
        handle = ((run.get("navigationEndpoint") or {}).get("browseEndpoint") or {}).get("canonicalBaseUrl", "")
        out.append({"title": _txt(v.get("title")), "channel": run.get("text", ""), "handle": handle,
                    "views": parse_count(_txt(v.get("viewCountText")))})
    return out


def parse_channel(data: dict) -> dict:
    s = json.dumps(data, ensure_ascii=False)
    subs = re.search(r'"([\d.,]+[KMB]?) subscribers"', s)
    nvid = re.search(r'"([\d.,]+[KM]?) videos?"', s)
    title = (data.get("metadata", {}).get("channelMetadataRenderer") or {}).get("title", "")
    vids = []
    for lk in _walk(data, "lockupViewModel", []):
        md = (lk.get("metadata") or {}).get("lockupMetadataViewModel") or {}
        rows = ((md.get("metadata") or {}).get("contentMetadataViewModel") or {}).get("metadataRows") or []
        parts = [(p.get("text") or {}).get("content", "") for r in rows for p in (r.get("metadataParts") or [])]
        length = re.search(r'"text": ?"(\d+(?::\d+)+)"', json.dumps(lk.get("contentImage") or {}))
        vids.append({"title": (md.get("title") or {}).get("content", ""),
                     "views": parse_count(next((p for p in parts if "ago" not in p), None)),
                     "age": next((p for p in parts if "ago" in p), ""),
                     "length": length.group(1) if length else ""})
    return {"name": title, "subs": parse_count(subs.group(1)) if subs else None,
            "videos": int(parse_count(nvid.group(1)) or 0) if nvid else None, "latest": vids[:20]}


# ---- lấy trọn tab Videos của một kênh (thay CSV Apify ở ô ① khi chưa có YouTube API key) -------
AGE_DAYS = {"second": 0, "minute": 0, "hour": 0, "day": 1, "week": 7, "month": 30.4, "year": 365.25}


def age_to_days(age: str) -> float | None:
    """'3 days ago' / '3d ago' / '1mo ago' / 'Streamed 2 weeks ago' → số ngày (ước lượng)."""
    m = re.search(r"(\d+)\s*(second|minute|hour|day|week|month|year|mo|[smhdwy])", age or "", re.I)
    if not m:
        return None
    unit = m.group(2).lower()
    unit = {"s": "second", "m": "minute", "h": "hour", "d": "day", "w": "week", "mo": "month", "y": "year"}.get(unit, unit)
    return int(m.group(1)) * AGE_DAYS[unit]


def channel_url(src: str) -> str:
    src = src.strip()
    if src.startswith("@"):
        src = "https://www.youtube.com/" + src
    elif not src.startswith("http"):
        src = "https://www.youtube.com/@" + src.lstrip("/")
    src = re.sub(r"/(videos|shorts|streams|featured|about)/?$", "", src.split("?")[0].rstrip("/"))
    return src + "/videos"


def _lockups(data: dict) -> list[dict]:
    out = []
    for lk in _walk(data, "lockupViewModel", []):
        md = (lk.get("metadata") or {}).get("lockupMetadataViewModel") or {}
        rows = ((md.get("metadata") or {}).get("contentMetadataViewModel") or {}).get("metadataRows") or []
        parts = [(p.get("text") or {}).get("content", "") for r in rows for p in (r.get("metadataParts") or [])]
        length = re.search(r'"text": ?"(\d+(?::\d+)+)"', json.dumps(lk.get("contentImage") or {}))
        out.append({"id": lk.get("contentId", ""), "title": (md.get("title") or {}).get("content", ""),
                     "views": parse_count(next((p for p in parts if "ago" not in p), None)),
                     "age": next((p for p in parts if "ago" in p), ""), "length": length.group(1) if length else ""})
    return out


def _post_json(url: str, body: dict) -> dict:
    import httpx
    try:
        r = httpx.post(url, json=body, headers={"User-Agent": UA, "Accept-Language": "en-US,en;q=0.9"}, timeout=25)
        return r.json() if r.status_code == 200 else {}
    except (httpx.HTTPError, ValueError):
        return {}


def channel_videos(src: str, limit: int = 100, fetch=http_fetch, post=_post_json, today=None) -> tuple[dict, list[dict], list[str]]:
    """Tab Videos của kênh, không cookie, không key: trang đầu + các trang 'tải thêm' tới `limit`,
    ngày đăng chính xác từ RSS cho ~15 video mới nhất, còn lại ước từ '3 weeks ago'.
    Trả (kênh, video theo đúng dạng parse_apify_csv, cảnh báo)."""
    from datetime import date, timedelta

    today = today or date.today()
    url = channel_url(src)
    html = fetch(url)
    data = initial_data(html)
    if not data:
        raise ValueError(f"Không đọc được {url} — kiểm tra lại link/handle kênh.")
    head = parse_channel(data)
    meta = data.get("metadata", {}).get("channelMetadataRenderer") or {}
    items = _lockups(data)
    key = re.search(r'"INNERTUBE_API_KEY":"([^"]+)"', html)
    ver = re.search(r'"INNERTUBE_CLIENT_VERSION":"([^"]+)"', html)
    page = data
    while len(items) < limit and key and ver:
        conts = _walk(_walk(page, "continuationItemRenderer", []), "continuationCommand", [])
        more = []
        for c in conts:            # trang có vài mã tải thêm (lưới video, nút sắp xếp…) — lấy mã nào ra video
            nxt = post(f"https://www.youtube.com/youtubei/v1/browse?key={key.group(1)}",
                       {"context": {"client": {"clientName": "WEB", "clientVersion": ver.group(1), "hl": "en", "gl": "US"}},
                        "continuation": c["token"]})
            more = _lockups(nxt)
            if more:
                page = nxt
                break
        if not more:
            break
        items += more
    items = items[:limit]
    exact = {}
    if meta.get("externalId"):
        rss = fetch(f"https://www.youtube.com/feeds/videos.xml?channel_id={meta['externalId']}")
        for vid, pub in re.findall(r"<yt:videoId>([^<]+)</yt:videoId>.*?<published>(\d{4}-\d{2}-\d{2})", rss, re.S):
            exact[vid] = pub
    vids, guessed = [], 0
    for it in items:
        d = exact.get(it["id"])
        if not d:
            days = age_to_days(it["age"])
            if days is None or it["views"] is None:
                continue
            d = (today - timedelta(days=round(days))).isoformat()
            guessed += 1
        secs = 0
        for p in (it["length"] or "0").split(":"):
            secs = secs * 60 + int(p)
        vids.append({"id": it["id"], "channel": head["name"] or meta.get("title", ""), "channel_id": meta.get("externalId", ""),
                     "title": it["title"], "views": int(it["views"] or 0), "date": d, "duration_s": secs, "live": False,
                     "url": f"https://www.youtube.com/watch?v={it['id']}",
                     "thumb": f"https://i.ytimg.com/vi/{it['id']}/mqdefault.jpg"})
    warns = []
    if guessed:
        warns.append(f"{guessed} video lấy ngày ƯỚC từ chữ '… ago' (sai lệch tới vài tuần; '1 year ago' có thể là 12-23 tháng). "
                     f"{len(vids) - guessed} video mới nhất có ngày chính xác từ RSS.")
    if head.get("videos") and head["videos"] > len(vids):
        warns.append(f"Kênh có {head['videos']} video, lấy được {len(vids)} — tuổi kênh có thể lớn hơn số đo.")
    ch = {"title": head["name"] or meta.get("title", "?"), "url": url.rsplit("/videos", 1)[0], "subs": head.get("subs"),
          "total_views": None}
    return ch, vids, warns


def search_videos(query: str, n: int = 20, fetch=http_fetch) -> list[dict]:
    """Gõ thử không cần key: trang kết quả tìm kiếm (chỉ video, vùng Mỹ, tiếng Anh), không cookie."""
    html = fetch(f"https://www.youtube.com/results?search_query={quote(query)}&sp=EgIQAQ%253D%253D&gl=US&hl=en")
    return [{"title": r["title"], "channel": r["channel"], "views": int(r["views"] or 0)}
            for r in parse_search(initial_data(html))][:n]


# ---- đếm ---------------------------------------------------------------------

def median20(latest: list[dict], n: int = 20) -> float | None:
    vs = [v["views"] for v in latest[:n] if v.get("views") is not None]
    return statistics.median(vs) if vs else None


def find_suffix(titles: list[str]) -> dict:
    """Như niche.find_template nhưng tìm cụm ĐUÔI lặp quá nửa ('... Explained in 9 Minutes' → 'explained in')."""
    tw = [[w for w in niche.words(t) if not w.isdigit()][::-1] for t in titles if t.strip()]
    total = len(tw)
    for n in range(max((len(w) for w in tw), default=0), 1, -1):   # đuôi phải ≥ 2 từ mới gọi là khuôn
        counts = Counter(tuple(w[:n]) for w in tw if len(w) > n)
        if counts:
            suf, c = counts.most_common(1)[0]
            if c * 2 > total:
                return {"phrase": " ".join(reversed(suf)), "count": c, "total": total}
    return {"phrase": None, "count": 0, "total": total}


def template_of(titles: list[str]) -> str:
    head, tail = niche.find_template(titles), find_suffix(titles)
    if head["phrase"] and tail["phrase"]:
        return f"{head['phrase']} [X] {tail['phrase']}  ({min(head['count'], tail['count'])}/{head['total']})"
    if head["phrase"]:
        return f"{head['phrase']} [X]  ({head['count']}/{head['total']})"
    if tail["phrase"]:
        return f"[X] {tail['phrase']}  ({tail['count']}/{tail['total']})"
    return ""


def flags(ch: dict) -> list[str]:
    """P = qua cửa 2 guide · Y = kênh trẻ thắng · D = kênh nhỏ làm mà không ai xem · ↓ = đang tụt."""
    subs, med, n, recent = ch.get("subs"), ch.get("median"), ch.get("videos"), ch.get("recent")
    out = []
    if subs is not None and med is not None and subs < SMALL_SUBS and med >= niche.CUA:
        out.append("P")
    if (n is not None and med is not None and n <= YOUNG_VIDEOS and med >= YOUNG_MEDIAN
            and (subs is None or subs < YOUNG_MAX_SUBS)):
        out.append("Y")
    if subs is not None and med is not None and subs < SMALL_SUBS and med < DEAD_MEDIAN:
        out.append("D")
    if recent is not None and med and recent < FALLING * med:
        out.append("↓")
    if n is not None and n > MEDIA_VIDEOS:
        out.append("M")
    return out


def score_niche(n: dict) -> dict:
    """Điểm = số đo (kênh nhỏ/trẻ thắng, cầu, độ chết của kênh nhỏ) + đánh giá cảm tính (hợp app, RPM, an toàn)."""
    chs = [c for c in n.get("channels", []) if "M" not in c["flags"]]
    win = [c for c in chs if "↓" not in c["flags"]]   # đang tụt thì không tính là bằng chứng
    p = sum("P" in c["flags"] for c in win)
    y = sum("Y" in c["flags"] for c in win)
    small = [c for c in chs if c.get("subs") is not None and c["subs"] < SMALL_SUBS]
    dead = sum("D" in c["flags"] for c in small)
    dead_ratio = dead / len(small) if small else 0
    top = max((c["median"] or 0 for c in chs), default=0)
    measured = 3 * p + 2 * min(y, 3) + (1 if top >= 200_000 else 0) - (2 if dead_ratio >= 0.6 and len(small) >= 3 else 0)
    judged = n.get("fit", 0) + n.get("rpm", 0) + n.get("safe", 0)
    return {"pass": p, "young": y, "small": len(small), "dead": dead, "dead_ratio": round(dead_ratio, 2),
            "top_median": top, "measured": measured, "judged": judged, "score": measured * 2 + judged}


def verdict(sc: dict) -> str:
    if sc["pass"] + sc["young"] == 0:
        return "đỏ"
    return "xanh" if sc["measured"] >= 4 else "vàng"


def notable(n: dict, k: int = 5) -> list[dict]:
    """Kênh đáng chú ý: kênh nhỏ/trẻ thắng trước, rồi kênh có trung vị cao."""
    return sorted(n.get("channels", []),
                  key=lambda c: ("↓" in c["flags"], -len({"P", "Y"} & set(c["flags"])), -(c["median"] or 0)))[:k]


# ---- chạy ---------------------------------------------------------------------

def measure(defn: dict, fetch=http_fetch, cache: dict | None = None) -> dict:
    cache = {} if cache is None else cache
    seen: dict[str, dict] = {}
    for q in defn["queries"]:
        for sp in SP_THIS_YEAR:
            html = fetch(f"https://www.youtube.com/results?search_query={quote(q)}&sp={sp}&gl=US&hl=en")
            for v in parse_search(initial_data(html)):
                if v["handle"] and v["handle"] not in seen:
                    seen[v["handle"]] = v
    chans = []
    for handle, hit in list(seen.items())[:MAX_CHANNELS]:
        if handle not in cache:
            try:
                cache[handle] = parse_channel(initial_data(fetch(f"https://www.youtube.com{quote(handle, safe="/@")}/videos?gl=US&hl=en")))
            except Exception:  # một kênh đọc lỗi thì bỏ kênh đó, không bỏ cả ngách
                continue
        c = dict(cache[handle])
        c.update(handle=handle, name=c.get("name") or hit["channel"], hit=hit["title"], hit_views=hit["views"])
        chans.append(c)
    out = {k: defn[k] for k in ("id", "name", "fit", "rpm", "safe", "queries", "note")}
    out["channels"] = chans
    return rescore(out)


def rescore(n: dict) -> dict:
    """Tính lại mọi con số từ dữ liệu thô đã lưu — đổi ngưỡng thì không phải đo lại."""
    for c in n.get("channels", []):
        c.update(median=median20(c["latest"]), recent=median20(c["latest"], 5),
                 template=template_of([v["title"] for v in c["latest"]]))
        c["flags"] = flags(c)
    n["channels"] = sorted(n.get("channels", []), key=lambda c: -(c["median"] or 0))
    defn = next((d for d in NICHES if d["id"] == n.get("id")), None)
    if defn:  # đánh giá cảm tính lấy bản mới nhất trong NICHES
        n.update({k: defn[k] for k in ("name", "fit", "rpm", "safe", "note")})
    n.update(score_niche(n))
    n["verdict"] = verdict(n)
    return n


def ranked(result: dict) -> list[dict]:
    return sorted((rescore(n) for n in result.get("niches", [])), key=lambda n: -n["score"])


def summary_path():
    """Nhận định soát tay (AI viết, người đọc) — tách khỏi số đo, hiện ở đầu tab."""
    from pathlib import Path

    return Path(__file__).resolve().parents[3] / "kenh" / "_tong-hop-ngach.md"


def path(store):
    return store.dir / "scan.json"


def load(store) -> dict:
    p = path(store)
    return json.loads(p.read_text(encoding="utf-8")) if p.exists() else {}


def save(store, result: dict) -> None:
    path(store).write_text(json.dumps(result, ensure_ascii=False, indent=1), encoding="utf-8")


_state = {"running": False, "done": 0, "total": 0, "error": ""}
_lock = threading.Lock()


def status() -> dict:
    return dict(_state)


def run(store, ids: list[str] | None = None, fetch=http_fetch, workers: int = 4) -> dict:
    """Đo các ngách (mặc định: tất cả), gộp vào kết quả cũ (ngách không đo lại thì giữ nguyên)."""
    defs = [d for d in NICHES if not ids or d["id"] in ids]
    _state.update(running=True, done=0, total=len(defs), error="")
    cache: dict = {}
    result = load(store) or {"niches": []}
    try:
        def one(d):
            r = measure(d, fetch, cache)
            with _lock:
                _state["done"] += 1
            return r

        with ThreadPoolExecutor(workers) as ex:
            fresh = list(ex.map(one, defs))
        keep = [n for n in result.get("niches", []) if n["id"] not in {f["id"] for f in fresh}]
        result = {"updated": datetime.now().strftime("%Y-%m-%d %H:%M"), "niches": keep + fresh}
        save(store, result)
        return result
    except Exception as e:  # ghi lỗi để giao diện hiện ra, không nuốt im
        _state["error"] = f"{type(e).__name__}: {e}"
        raise
    finally:
        _state["running"] = False


def run_background(store, ids=None) -> bool:
    if _state["running"]:
        return False
    threading.Thread(target=lambda: _safe_run(store, ids), daemon=True).start()
    return True


def _safe_run(store, ids):
    try:
        run(store, ids)
    except Exception:
        pass  # lỗi đã ghi vào _state["error"]


if __name__ == "__main__":  # uv run python -m ytstudio.scan [id ...]
    import sys

    from .store import Store

    s = Store()
    r = run(s, sys.argv[1:] or None)
    for n in ranked(r):
        print(f"{n['score']:>3} {n['verdict']:<4} P{n['pass']} Y{n['young']} chết {n['dead']}/{n['small']}  {n['name']}")
