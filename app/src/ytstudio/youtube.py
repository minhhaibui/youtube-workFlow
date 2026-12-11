"""YouTube data: YouTube Data API v3 (free key, 10k units/day) or Apify CSV import.

A video record is a dict: {id, channel, channel_id, title, views, date (YYYY-MM-DD),
duration_s, url, thumb}."""
from __future__ import annotations

import csv
import io
import re
from datetime import date, datetime, timedelta

import httpx

API = "https://www.googleapis.com/youtube/v3"


class YouTubeError(RuntimeError):
    pass


def parse_duration(iso: str) -> int:
    m = re.fullmatch(r"P(?:(\d+)D)?T?(?:(\d+)H)?(?:(\d+)M)?(?:(\d+)S)?", iso or "")
    if not m:
        return 0
    d, h, mi, s = (int(x or 0) for x in m.groups())
    return d * 86400 + h * 3600 + mi * 60 + s


class YouTubeAPI:
    def __init__(self, key: str, client: httpx.Client | None = None):
        if not key:
            raise YouTubeError("Chưa có YouTube Data API key — thêm ở Cài đặt (miễn phí, console.cloud.google.com).")
        self.key = key
        self.http = client or httpx.Client(timeout=30)

    def _get(self, path: str, **params) -> dict:
        r = self.http.get(f"{API}/{path}", params={**params, "key": self.key})
        if r.status_code == 403:
            raise YouTubeError("YouTube API từ chối (403): hết quota ngày hoặc key bị giới hạn — "
                               "đặt Application restrictions = None.")
        if r.status_code >= 400:
            raise YouTubeError(f"YouTube API lỗi {r.status_code}: {r.text[:200]}")
        return r.json()

    def resolve_channel(self, url_or_id: str) -> dict:
        s = url_or_id.strip()
        m = re.search(r"(UC[\w-]{22})", s)
        if m:
            params = {"id": m.group(1)}
        else:
            h = re.search(r"@([\w.\-]+)", s)
            if not h:
                raise YouTubeError(f"Không đọc được kênh từ '{s}'. Dán dạng youtube.com/@tenkenh hoặc ID UC…")
            params = {"forHandle": "@" + h.group(1)}
        items = self._get("channels", part="snippet,statistics,contentDetails", **params).get("items", [])
        if not items:
            raise YouTubeError(f"Không tìm thấy kênh '{s}'.")
        c = items[0]
        return {
            "id": c["id"],
            "title": c["snippet"]["title"],
            "subs": int(c["statistics"].get("subscriberCount", 0)),
            "total_views": int(c["statistics"].get("viewCount", 0)),
            "video_count": int(c["statistics"].get("videoCount", 0)),
            "uploads": c["contentDetails"]["relatedPlaylists"]["uploads"],
            "url": f"https://www.youtube.com/channel/{c['id']}",
        }

    def channel_videos(self, url_or_id: str, limit: int = 100) -> tuple[dict, list[dict]]:
        ch = self.resolve_channel(url_or_id)
        ids: list[str] = []
        token = None
        while len(ids) < limit:
            data = self._get("playlistItems", part="contentDetails", playlistId=ch["uploads"],
                             maxResults=50, **({"pageToken": token} if token else {}))
            ids += [i["contentDetails"]["videoId"] for i in data.get("items", [])]
            token = data.get("nextPageToken")
            if not token:
                break
        return ch, self.videos(ids[:limit])

    def videos(self, ids: list[str]) -> list[dict]:
        out = []
        for i in range(0, len(ids), 50):
            data = self._get("videos", part="snippet,statistics,contentDetails", id=",".join(ids[i:i + 50]))
            for v in data.get("items", []):
                sn = v["snippet"]
                out.append({
                    "id": v["id"],
                    "channel": sn["channelTitle"],
                    "channel_id": sn["channelId"],
                    "title": sn["title"],
                    "views": int(v["statistics"].get("viewCount", 0)),
                    "date": sn["publishedAt"][:10],
                    "duration_s": parse_duration(v["contentDetails"].get("duration", "")),
                    "live": sn.get("liveBroadcastContent", "none") != "none",
                    "url": f"https://www.youtube.com/watch?v={v['id']}",
                    "thumb": (sn.get("thumbnails", {}).get("high") or sn.get("thumbnails", {}).get("default") or {}).get("url"),
                })
        return out

    def search_videos(self, query: str, n: int = 20, this_year: bool = False) -> list[dict]:
        params = dict(part="id", q=query, type="video", maxResults=min(n, 50), order="relevance")
        if this_year:
            params["publishedAfter"] = (datetime.utcnow() - timedelta(days=365)).strftime("%Y-%m-%dT%H:%M:%SZ")
        ids = [i["id"]["videoId"] for i in self._get("search", **params).get("items", [])]
        return self.videos(ids)

    def search_channels_by_template(self, template_phrase: str, this_year: bool = True) -> list[dict]:
        """Bước 2: gõ cụm khuôn, gom kênh có video mang đúng cụm đó."""
        vids = self.search_videos(f'"{template_phrase}"', n=50, this_year=this_year)
        seen: dict[str, dict] = {}
        for v in vids:
            if template_phrase.lower() in v["title"].lower():
                seen.setdefault(v["channel_id"], {"id": v["channel_id"], "title": v["channel"], "hits": 0})
                seen[v["channel_id"]]["hits"] += 1
        return sorted(seen.values(), key=lambda c: -c["hits"])


def search_score(videos: list[dict], threshold: int = 20_000) -> int:
    """Cửa gõ: trong 20 kết quả đầu có bao nhiêu video vượt 20.000 view."""
    return sum(1 for v in videos[:20] if v["views"] > threshold)


# --- Apify CSV import -----------------------------------------------------
_COLS = {
    "title": ("title",),
    "views": ("viewcount", "views"),
    "date": ("date", "uploaddate", "publishedat"),
    "duration": ("duration",),
    "channel": ("channelname", "channel"),
    "url": ("url", "videourl"),
    "type": ("type",),
}


def _norm(h: str) -> str:
    return re.sub(r"[\s_]", "", h.lower())


def _to_date(s: str) -> str | None:
    m = re.match(r"(\d{4}-\d{2}-\d{2})", (s or "").strip())
    if m:
        return m.group(1)
    for fmt in ("%m/%d/%Y", "%d/%m/%Y"):
        try:
            return datetime.strptime(s.strip(), fmt).date().isoformat()
        except ValueError:
            pass
    return None


def _to_seconds(s: str) -> int:
    s = (s or "").strip()
    if s.startswith("P"):
        return parse_duration(s)
    total = 0
    for p in s.split(":"):
        if not p.isdigit():
            return 0
        total = total * 60 + int(p)
    return total


def parse_apify_csv(text: str, channel: str | None = None) -> tuple[list[dict], list[str]]:
    """Returns (videos, warnings). Applies the guide's checks: missing fields,
    Shorts/streams, truncated scrape (100 rows)."""
    rows = list(csv.DictReader(io.StringIO(text.lstrip("﻿"))))
    warnings: list[str] = []
    if not rows:
        return [], ["File CSV rỗng."]
    header = {_norm(h): h for h in rows[0].keys()}
    col = {k: next((header[c] for c in cands if c in header), None) for k, cands in _COLS.items()}
    if not (col["title"] and col["views"] and col["date"]):
        return [], [f"Thiếu cột tiêu đề/view/ngày. Các cột có: {', '.join(rows[0].keys())}"]
    out, bad, shorts = [], 0, 0
    for r in rows:
        views = re.sub(r"[^\d]", "", r.get(col["views"]) or "")
        d = _to_date(r.get(col["date"]) or "")
        title = (r.get(col["title"]) or "").strip()
        if not title or not views or not d:
            bad += 1
            continue
        dur = _to_seconds(r.get(col["duration"]) or "") if col["duration"] else 0
        kind = (r.get(col["type"]) or "").lower() if col["type"] else ""
        if kind in ("short", "shorts", "stream", "live"):
            shorts += 1
            continue
        out.append({
            "id": (r.get(col["url"]) or title)[-40:],
            "channel": (r.get(col["channel"]) or channel or "").strip() if col["channel"] else (channel or ""),
            "channel_id": "",
            "title": title,
            "views": int(views),
            "date": d,
            "duration_s": dur,
            "live": False,
            "url": r.get(col["url"]) or "",
            "thumb": None,
        })
    if bad:
        warnings.append(f"Kiểm 1: loại {bad} dòng thiếu tiêu đề/view/ngày.")
    if shorts:
        warnings.append(f"Loại {shorts} dòng Shorts/Stream — lần cào sau đặt Max shorts = 0, Max streams = 0.")
    if len(rows) >= 100:
        warnings.append("Kiểm 3: đúng 100 dòng — bản cào BỊ CẮT; tuổi kênh phải xem trực tiếp trên YouTube.")
    chans = {v["channel"] for v in out if v["channel"]}
    if channel and chans and not any(channel.lower() in c.lower() for c in chans):
        warnings.append(f"Tên kênh khai '{channel}' không khớp dữ liệu ({', '.join(chans)}) — có thể dán nhầm file.")
    return out, warnings


def age_days(d: str, today: date | None = None) -> int:
    return ((today or date.today()) - date.fromisoformat(d)).days
