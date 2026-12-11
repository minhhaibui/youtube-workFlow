"""Ô 2 · Dựng kênh, lộ trình 30 video, và ô 4 · đọc số."""
from __future__ import annotations

import httpx

from . import niche, niche_flow, prompts, schemas
from .youtube import YouTubeAPI

MODES = ["Người que", "Flat vector", "Chibi", "Toon cổ điển", "Anime", "Màu nước", "Cổ tích thiếu nhi",
         "Cắt giấy", "Đất nặn 3D", "Điện ảnh", "Pixel 8-bit"]
MODE_VAN = {"Người que": "stick", "Chibi": "chibi", "Toon cổ điển": "toon", "Màu nước": "full-body cartoon",
            "Điện ảnh": "realistic", "Anime": "anime", "Flat vector": "full-body cartoon",
            "Cổ tích thiếu nhi": "full-body cartoon", "Cắt giấy": "full-body cartoon", "Đất nặn 3D": "chibi",
            "Pixel 8-bit": "chibi"}
FORMATS = ["Kể chuyện", "Mascot / Host", "Element brand"]


def empty_profile() -> dict:
    return {
        "market": "US · English", "language": "English", "niche": "", "format": "Kể chuyện",
        "template": "", "phrase": "", "angle": "", "title_tail": "",
        "rulers": [], "format_channel": "", "voice_channel": "", "voice": {}, "thumb_rules": {},
        "mode": "", "van": "", "aesthetic_lock": "",
        "brand": {"text_color": "#E8B423", "stroke_color": "#0C7A52", "font_path": ""},
        "narrator": {"enabled": False, "name": "Narrator", "kind": "người", "lock": ""},
        "anti_clone": {"signature_line": "", "thumbnail_color_motif": "", "citation_style": ""},
        "voice_source": "file", "funnel": "", "own_channel_url": "",
        "safety": {"gmail": False, "adsense": False, "tax": False, "branding": False},
    }


def create_channel(store, name: str, run_id: int | None = None) -> int:
    p = empty_profile()
    roadmap = []
    if run_id:
        run = store.get("niche_runs", run_id)
        p.update({"market": run["market"], "language": "Tiếng Việt" if "Việt" in run["market"] else "English",
                  "template": run["template"], "phrase": run["phrase"], "angle": run["angle"],
                  "niche": run.get("chosen_group", "").title(),
                  "rulers": [{"channel": r["channel"], "url": r["url"], "thumbs": r.get("thumbs", [])}
                             for r in run["rulers"] if r["in_kho"]]})
        roadmap = niche_flow.roadmap_candidates(run)
        openers = [o.lower() for o in run.get("openers", [])]
        roadmap.sort(key=lambda r: (r["topic"].lower() not in openers,))
    return store.insert("channels", {"name": name, "run_id": run_id, "profile": p, "roadmap": roadmap,
                                     "roadmap_locked": False})


def missing(ch: dict) -> list[tuple[str, str]]:
    """Bảng KIỂM TRƯỚC KHI CHẠY: (mức, việc)."""
    p = ch["profile"]
    out = []
    if not (p.get("template") and p.get("angle")):
        out.append(("CHẶN", "Chưa có KHUÔN + ANGLE — làm Tìm ngách hoặc điền tay ở Hồ sơ."))
    if not p.get("mode"):
        out.append(("CHẶN", "Chưa chọn mode hình ảnh."))
    if not p.get("voice"):
        out.append(("NHẮC", "Chưa rút giọng kể từ kênh học giọng — kịch bản sẽ theo giọng mặc định."))
    if p.get("format") == "Mascot / Host" and not p["narrator"].get("lock"):
        out.append(("NHẮC", "Kênh Mascot/Host chưa có khoá nhận dạng nhân vật."))
    if not p["anti_clone"].get("signature_line"):
        out.append(("NHẮC", "Chưa qua cổng chống clone (nên xong trước khi ĐĂNG video 1)."))
    from .policy import persona_risk

    risk = persona_risk(ch)
    if risk:
        out.append(("NHẮC", risk))
    if not ch.get("roadmap_locked"):
        out.append(("NHẮC", "Chưa chốt lộ trình 30 video (nên xong trước video 2)."))
    return out


def extract_voice(store, llm, ch: dict, source: str, pasted: str = "") -> dict:
    """Rút giọng từ kênh học giọng. Dán transcript sẽ chính xác nhất; không có thì dùng tiêu đề + mô tả."""
    samples: list[str] = [pasted] if pasted.strip() else []
    name = source
    if not samples and source:
        yt = YouTubeAPI(store.get_setting("youtube_api_key"))
        info, vids = yt.channel_videos(source, limit=15)
        name = info["title"]
        data = yt._get("videos", part="snippet", id=",".join(v["id"] for v in vids[:15]))
        samples = [f"{i['snippet']['title']}\n{i['snippet'].get('description', '')[:1200]}" for i in data.get("items", [])]
    ctx = {"channel": name, "samples": samples, "language": ch["profile"]["language"]}
    system, prompt = prompts.voice_profile(ctx)
    out = llm.run("voice_profile", schemas.VoiceProfile, system, prompt, ctx)
    ch["profile"]["voice"] = out.model_dump()
    ch["profile"]["voice_channel"] = name
    store.save("channels", ch)
    return ch


def learn_thumbnails(store, llm, ch: dict) -> dict:
    """Nhìn 2 thumbnail ăn nhất của mỗi kênh thước → luật thumbnail (cần Claude có vision)."""
    images, titles = [], []
    for r in ch["profile"]["rulers"]:
        for url in r.get("thumbs", [])[:2]:
            try:
                resp = httpx.get(url, timeout=20)
                if resp.status_code == 200:
                    images.append((resp.content, "image/jpeg"))
                    titles.append(r["channel"])
            except httpx.HTTPError:
                pass
    ctx = {"titles": titles}
    system, prompt = prompts.thumbnail_rules(ctx)
    out = llm.run("thumbnail_rules", schemas.ThumbnailRules, system, prompt, ctx, images=images)
    ch["profile"]["thumb_rules"] = out.model_dump()
    if not ch["profile"]["mode"] and out.suggested_mode in MODES:
        ch["profile"]["mode_suggestion"] = out.suggested_mode
    store.save("channels", ch)
    return ch


def suggest_names(llm, ch: dict) -> list[str]:
    p = ch["profile"]
    ctx = {"niche": p["niche"] or p["template"], "angle": p["angle"], "language": p["language"],
           "avoid": [r["channel"] for r in p["rulers"]]}
    system, prompt = prompts.channel_names(ctx)
    return llm.run("channel_names", schemas.NameIdeas, system, prompt, ctx).names


def suggest_anti_clone(store, llm, ch: dict) -> dict:
    p = ch["profile"]
    ctx = {"name": ch["name"], "niche": p["niche"], "angle": p["angle"],
           "refs": [r["channel"] for r in p["rulers"]] + [p.get("voice_channel", "")]}
    system, prompt = prompts.anti_clone(ctx)
    p["anti_clone"] = llm.run("anti_clone", schemas.AntiClone, system, prompt, ctx).model_dump()
    store.save("channels", ch)
    return ch


def set_mode(store, llm, ch: dict, mode: str) -> dict:
    p = ch["profile"]
    p["mode"] = mode
    p["van"] = MODE_VAN.get(mode, "")  # mode mang sẵn van — chọn mode trước, van sau
    ctx = {"mode": mode}
    system, prompt = prompts.aesthetic_lock(ctx)
    p["aesthetic_lock"] = llm.run("aesthetic_lock", schemas.AestheticLock, system, prompt, ctx).aesthetic_lock
    store.save("channels", ch)
    return ch


# ---- Lộ trình 30 video ------------------------------------------------------
def roadmap_extend(store, llm, ch: dict) -> dict:
    if not ch.get("run_id"):
        raise ValueError("Kênh chưa có lượt Tìm ngách — thêm chủ đề tay.")
    run = store.get("niche_runs", ch["run_id"])
    ctx = {"template": run["template"], "group": run["chosen_group"],
           "all_topics": [r["topic"] for r in run["kho"]] + [r["topic"] for r in ch["roadmap"]], "n": 20}
    system, prompt = prompts.list_topics(ctx)
    out = llm.run("list_topics", schemas.TopicList, system, prompt, ctx)
    have = {r["topic"].lower() for r in ch["roadmap"]}
    for t in out.topics:
        if t.topic.lower() not in have:
            ch["roadmap"].append({"topic": t.topic, "source": "máy kê", "keep": True})
    ch["roadmap_land"] = niche.land_verdict(out.count_new)
    store.save("channels", ch)
    return ch


def next_topics(ch: dict) -> list[str]:
    done = {v.lower() for v in ch.get("done_topics", [])}
    return [r["topic"] for r in ch["roadmap"] if r.get("keep") and r["topic"].lower() not in done]


# ---- Ô 4 · Đọc số -----------------------------------------------------------
def sync_published(store, ch: dict) -> int:
    url = ch["profile"].get("own_channel_url")
    if not url:
        raise ValueError("Chưa điền link kênh của bạn ở Hồ sơ.")
    _, vids = YouTubeAPI(store.get_setting("youtube_api_key")).channel_videos(url, limit=100)
    existing = {p.get("yt_id"): p for p in store.list("published", ch["id"])}
    for v in niche.content_only(vids):
        row = existing.get(v["id"])
        if row:
            row["views"] = v["views"]
            store.save("published", row)
        else:
            store.insert("published", {"title": v["title"], "date": v["date"], "views": v["views"], "yt_id": v["id"],
                                       "ctr": None, "avd": None}, parent=ch["id"])
    return len(vids)


def analytics(store, ch: dict) -> dict:
    pubs = store.list("published", ch["id"])
    moc, rows = niche.multiples_of(pubs)
    return {"median": moc, "rows": rows, "gate": niche.gate_10(pubs) if pubs else None}
