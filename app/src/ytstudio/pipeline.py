"""Ô 3 · Dây chuyền 9 ô với cổng duyệt.

① Chủ đề → ② Tiêu đề + Thumbnail → ③ Research → ④ Kịch bản → ⑤ Chia cảnh
→ ⑥ Nhân vật + bối cảnh → ⑦ Cảnh → ⑧ Giọng → ⑨ Đóng gói

Mỗi ô: máy chạy (status=running) → dừng ở cổng (status=gate) → người duyệt (done) → ô sau.
"""
from __future__ import annotations

import json
import re
import threading
import traceback
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from . import hyperframes, media, policy, prompts, schemas
from .llm import LLMError

STEPS = {1: "Chủ đề", 2: "Tiêu đề + Thumbnail", 3: "Research", 4: "Kịch bản", 5: "Chia cảnh",
         6: "Nhân vật + bối cảnh", 7: "Cảnh", 8: "Giọng", 9: "Đóng gói"}
CHAR_REF_MIN = 2   # nhân vật xuất hiện ≥2 cảnh thì có ảnh gốc
LOC_REF_MIN = 4    # bối cảnh ≥4 cảnh


def slug(s: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-") or "x"


def create_video(store, channel_id: int, topic: str, minutes: float = 8, pace: float = 10,
                 pace_min: float = 8) -> int:
    vid = store.insert("videos", {
        "topic": topic.strip(), "minutes": minutes, "pace": pace, "pace_min": pace_min, "step": 1,
        "status": {str(i): "locked" for i in STEPS}, "error": None, "kills": 0,
    }, parent=channel_id)
    return vid


# ---- job runner -------------------------------------------------------------
_running: set[int] = set()
_jobs_lock = threading.Lock()


def run_async(store, vid: int, fn, *args, background: bool = True):
    """Chạy một bước máy; lỗi được ghi vào video để UI hiện hộp đỏ + nút thử lại."""
    def work():
        try:
            fn(*args)
        except (LLMError, media.MediaError, hyperframes.HFError, ValueError) as e:
            _fail(store, vid, str(e))
        except Exception as e:  # noqa: BLE001 — hiện mọi lỗi cho người dùng, kèm dấu vết
            _fail(store, vid, f"{type(e).__name__}: {e}\n{traceback.format_exc(limit=3)}")
        finally:
            with _jobs_lock:
                _running.discard(vid)

    with _jobs_lock:
        if vid in _running:
            return
        _running.add(vid)
    if background:
        threading.Thread(target=work, daemon=True).start()
    else:
        work()


def is_running(vid: int) -> bool:
    return vid in _running


def _fail(store, vid, msg):
    v = store.get("videos", vid)
    v["status"][str(v["step"])] = "error"
    v["error"] = msg
    store.save("videos", v)


def _set(store, v, step, status, **fields):
    v.update(fields)
    v["step"] = step
    v["status"][str(step)] = status
    v["error"] = None
    store.save("videos", v)


def _ch(store, v):
    return store.get("channels", v["parent"])


# ---- ① Chủ đề -------------------------------------------------------------------
def run_ideas(store, llm, vid):
    v = store.get("videos", vid)
    _set(store, v, 1, "running")
    ch = _ch(store, v)
    from .channel_flow import next_topics
    ctx = {"channel": ch, "seed": v["topic"], "roadmap": next_topics(ch)[:10]}
    system, prompt = prompts.ideas(ctx)
    out = llm.run("ideas", schemas.Ideas, system, prompt, ctx)
    ideas = [{**i.model_dump(), "topic": clean_topic(ch, i.topic)} for i in out.ideas]
    _set(store, v, 1, "gate", ideas=ideas)


def clean_topic(ch: dict, topic: str) -> str:
    """AI hay trả nguyên tiêu đề ('The Entire History of X') — cắt về đúng phần điền vào [X]."""
    from .niche import has_phrase, topic_of

    phrase = ch.get("profile", {}).get("phrase") or ""
    topic = topic.strip()
    return topic_of(topic, phrase) if phrase and has_phrase(topic, phrase) else topic


def approve_idea(store, llm, vid, topic: str):
    v = store.get("videos", vid)
    _set(store, v, 1, "done", topic=clean_topic(_ch(store, v), topic))
    run_packaging(store, llm, vid)


# ---- ② Đóng gói ---------------------------------------------------------------
def run_packaging(store, llm, vid, feedback: str = ""):
    v = store.get("videos", vid)
    _set(store, v, 2, "running")
    ch = _ch(store, v)
    ctx = {"channel": ch, "topic": v["topic"], "feedback": feedback}
    system, prompt = prompts.packaging(ctx)
    out = llm.run("packaging", schemas.Packaging, system, prompt, ctx)
    pk = out.model_dump()
    _set(store, v, 2, "gate", packaging=pk, title=pk["titles"][min(pk["recommended"], len(pk["titles"]) - 1)]["title"],
         thumb_text=pk["thumb_text"], concept=0)


def compose_thumb(store, vid, background: Path | None = None) -> Path:
    v = store.get("videos", vid)
    ch = _ch(store, v)
    d = store.video_dir(vid)
    bg = background or next((p for p in (d / "thumb-bg.png", d / "thumb-bg.jpg") if p.exists()), None)
    if bg is None:
        concept = v["packaging"]["concepts"][v.get("concept", 0)]
        bg = media.thumb_placeholder(d / "_thumb-tmp.png", "Nền tạm — vẽ nền ở G-Labs: " + concept["concept"])
    return media.compose_thumbnail(d / "thumbnail.jpg", v["thumb_text"], bg, ch["profile"].get("brand"))


def kill_packaging(store, llm, vid, feedback: str):
    v = store.get("videos", vid)
    v["kills"] = v.get("kills", 0) + 1
    store.save("videos", v)
    run_packaging(store, llm, vid, feedback)


def approve_packaging(store, llm, vid, title: str, thumb_text: str, concept: int, notes: str = ""):
    v = store.get("videos", vid)
    _set(store, v, 2, "done", title=title.strip(), thumb_text=thumb_text.strip(), concept=concept)
    compose_thumb(store, vid)
    run_research(store, llm, vid, notes)


# ---- ③ Research ------------------------------------------------------------------
def run_research(store, llm, vid, notes: str = ""):
    v = store.get("videos", vid)
    _set(store, v, 3, "running", notes=notes)
    web = ""
    if hasattr(llm, "web_notes") and store.get_setting("research_web", "1") == "1":
        web = llm.web_notes(
            f"Research for a YouTube video titled '{v['title']}' (topic: {v['topic']}). Search the web and write "
            "concise notes: key timeline dates, surprising verified numbers, vivid sensory details, key people. "
            "Cite a source URL for every fact. Say explicitly when sources disagree or a claim is unverified.")
        v = store.get("videos", vid)
        v["web_notes"] = web
        store.save("videos", v)
    ctx = {"channel": _ch(store, v), "title": v["title"], "topic": v["topic"],
           "notes": "\n\n".join(x for x in (notes, web) if x)}
    system, prompt = prompts.research(ctx)
    out = llm.run("research", schemas.Research, system, prompt, ctx, effort="high")
    _set(store, v, 3, "gate", facts=[f.model_dump() for f in out.facts], angles=out.angles,
         open_questions=out.open_questions, angle_choice=out.angles[0] if out.angles else "")


def approve_research(store, llm, vid, facts: list[dict], angle_choice: str):
    v = store.get("videos", vid)
    _set(store, v, 3, "done", facts=[f for f in facts if f.get("text", "").strip()], angle_choice=angle_choice)
    run_script(store, llm, vid)


# ---- ④ Kịch bản ------------------------------------------------------------------
def run_script(store, llm, vid, feedback: str = ""):
    v = store.get("videos", vid)
    _set(store, v, 4, "running")
    ch = _ch(store, v)
    ctx = {"channel": ch, "title": v["title"], "facts": v["facts"], "minutes": v["minutes"],
           "angle_choice": v.get("angle_choice", ""), "feedback": feedback, "previous": v.get("script", []),
           "previous_hooks": policy.previous_hooks(store, v["parent"], vid)}
    system, prompt = prompts.script(ctx)
    out = llm.run("script", schemas.Script, system, prompt, ctx, effort="high")
    v = store.get("videos", vid)
    v["script"] = policy.ensure_signature(out.paragraphs, ch["profile"].get("anti_clone", {}).get("signature_line", ""))
    v["frame"] = out.frame
    store.save("videos", v)
    run_qc(store, llm, vid)


def run_qc(store, llm, vid):
    v = store.get("videos", vid)
    ch = _ch(store, v)
    text = "\n\n".join(v["script"])
    ctx = {"angle": ch["profile"]["angle"], "title": v["title"], "facts": v["facts"], "script": text}
    system, prompt = prompts.script_qc(ctx)
    qc = llm.run("script_qc", schemas.ScriptQC, system, prompt, ctx)
    stats = media.ai_voice_stats(text, v["minutes"])
    _set(store, v, 4, "gate", qc=qc.model_dump(), stats=stats, similar=policy.similar_videos(store, vid))


def save_script(store, llm, vid, paragraphs: list[str], recheck: bool = False):
    v = store.get("videos", vid)
    v["script"] = [p.strip() for p in paragraphs if p.strip()]
    store.save("videos", v)
    if recheck:
        run_qc(store, llm, vid)


def approve_script(store, vid):
    v = store.get("videos", vid)
    _set(store, v, 4, "done")
    build_storyboard_base(store, vid)


# ---- ⑤ Chia cảnh -----------------------------------------------------------------
def build_storyboard_base(store, vid):
    v = store.get("videos", vid)
    scenes = media.split_scenes(v["script"], v["pace"], v.get("pace_min"))
    _set(store, v, 5, "running", scenes=scenes)


def run_visuals(store, llm, vid):
    v = store.get("videos", vid)
    if not v.get("scenes"):
        build_storyboard_base(store, vid)
        v = store.get("videos", vid)
    _set(store, v, 5, "running")
    ch = _ch(store, v)
    scenes = v["scenes"]
    out_scenes = []
    for i in range(0, len(scenes), 60):  # lô 60 cảnh / lượt để JSON không quá dài
        chunk = scenes[i:i + 60]
        ctx = {"channel": ch, "scenes": chunk}
        system, prompt = prompts.scene_visuals(ctx)
        out = llm.run("scene_visuals", schemas.SceneVisuals, system, prompt, ctx)
        if len(out.scenes) != len(chunk):
            raise ValueError(f"AI trả {len(out.scenes)} mô tả cho {len(chunk)} cảnh — lệch, bấm thử lại.")
        out_scenes += out.scenes
    for sc, vis in zip(scenes, out_scenes):
        sc.update(vis.model_dump())
    _set(store, v, 5, "gate", scenes=scenes)


def edit_scenes(store, vid, action: str, n: int, visual: str | None = None, text: str | None = None):
    v = store.get("videos", vid)
    sc = v["scenes"]
    i = next(k for k, s in enumerate(sc) if s["n"] == n)
    if action == "split":
        a, b = media.split_scene_text(sc[i]["text"])
        if a and b:
            second = {**sc[i], "text": b}
            sc[i] = {**sc[i], "text": a}
            sc.insert(i + 1, second)
    elif action == "merge" and i + 1 < len(sc):
        sc[i]["text"] = sc[i]["text"] + " " + sc[i + 1]["text"]
        del sc[i + 1]
    elif action == "edit":
        if visual is not None:
            sc[i]["visual"] = visual
        if text is not None:
            sc[i]["text"] = text
    mn = v.get("pace_min") or v["pace"] * 0.8
    for k, s in enumerate(sc):
        s["n"] = k + 1
        s["est_s"] = round(media.est_seconds(s["text"]), 1)
        s["too_long"] = s["est_s"] > v["pace"] * 1.6
        s["too_short"] = s["est_s"] < mn * 0.6
    store.save("videos", v)


def storyboard_summary(v) -> dict:
    sc = v.get("scenes") or []
    total = sum(s["est_s"] for s in sc)
    lens = [s["est_s"] for s in sc]
    return {"n": len(sc), "total_s": round(total), "avg_s": round(total / len(sc), 1) if sc else 0,
            "yellow": sum(1 for s in sc if s.get("too_long")),
            "short": sum(1 for s in sc if s.get("too_short")),
            "min_s": min(lens) if lens else 0, "max_s": max(lens) if lens else 0}


def set_engine(store, vid, eng: str):
    """Chọn cách dựng hình cho riêng video này: images (ảnh tĩnh + zoom) | hyperframes (vẽ bằng code + vài ảnh)."""
    v = store.get("videos", vid)
    v["engine"] = eng if eng in ("images", "hyperframes") else "images"
    if v["engine"] == "hyperframes" and v.get("scenes"):
        hyperframes.assign_kinds(v["scenes"], hyperframes.image_ratio(store), hyperframes.photo_ratio(store))
    store.save("videos", v)


def toggle_kind(store, vid, n: int, kind: str | None = None):
    """HyperFrames: đổi loại một cảnh code → ảnh Gemini → ảnh thật → code (hoặc đặt thẳng `kind`)."""
    v = store.get("videos", vid)
    ks = hyperframes.KINDS
    for s in v["scenes"]:
        if s["n"] == n:
            cur = s.get("kind", "image")
            s["kind"] = kind if kind in ks else ks[(ks.index(cur) + 1) % len(ks)]
    store.save("videos", v)


def approve_storyboard(store, llm, vid):
    v = store.get("videos", vid)
    v["engine"] = hyperframes.engine(store, v)          # chốt cách dựng từ đây, đổi Cài đặt sau không ảnh hưởng
    if v["engine"] == "hyperframes" and any("kind" not in s for s in v["scenes"]):
        hyperframes.assign_kinds(v["scenes"], hyperframes.image_ratio(store), hyperframes.photo_ratio(store))
    _set(store, v, 5, "done")
    run_casting(store, llm, vid)


# ---- ⑥ Nhân vật + bối cảnh ---------------------------------------------------------
def run_casting(store, llm, vid):
    v = store.get("videos", vid)
    _set(store, v, 6, "running")
    ch = _ch(store, v)
    drawn = _drawn_scenes(v)                  # HyperFrames: chỉ cảnh dùng ảnh mới cần ảnh gốc
    cc = Counter(c for s in drawn for c in s.get("characters", []))
    lc = Counter(s.get("location", "") for s in drawn if s.get("location"))
    narrator = ch["profile"]["narrator"]
    chars = [c for c, k in cc.items() if k >= CHAR_REF_MIN]
    if narrator.get("enabled") and narrator.get("name") and narrator["name"] not in chars:
        chars.insert(0, narrator["name"])
    locs = [l for l, k in lc.items() if k >= LOC_REF_MIN]
    ctx = {"characters": chars, "locations": locs, "title": v["title"]}
    looks = {"characters": [], "locations": []}
    if chars or locs:
        system, prompt = prompts.casting(ctx)
        out = llm.run("casting", schemas.Casting, system, prompt, ctx)
        looks = out.model_dump()
    look_of = {x["name"]: x["look"] for x in looks["characters"] + looks["locations"]}
    if narrator.get("enabled") and narrator.get("lock"):
        look_of[narrator["name"]] = narrator["lock"]
    cast = {
        "characters": [{"name": c, "look": look_of.get(c, c), "scenes": cc.get(c, 0), "ref": f"ref-{slug(c)}.png",
                        "keep": c == narrator.get("name")} for c in chars],
        "locations": [{"name": l, "look": look_of.get(l, l), "scenes": lc[l], "ref": f"ref-{slug(l)}.png",
                       "keep": False} for l in locs],
        "inline_characters": sorted(c for c, k in cc.items() if k < CHAR_REF_MIN),
        "inline_locations": sorted(l for l, k in lc.items() if k < LOC_REF_MIN),
    }
    # tái dùng ảnh gốc đã ⭐ của kênh (0 đồng, mặt không đổi)
    kept = ch.get("kept_refs", {})
    d = store.video_dir(vid)
    for item in cast["characters"] + cast["locations"]:
        src = kept.get(item["name"])
        if src and Path(src).exists() and not (d / item["ref"]).exists():
            (d / item["ref"]).write_bytes(Path(src).read_bytes())
    _set(store, v, 6, "gate", cast=cast)


def merge_cast(store, vid, keep: str, drop: str):
    """Gộp hai ô là cùng một người: mọi cảnh có `drop` đổi thành `keep`."""
    v = store.get("videos", vid)
    for s in v["scenes"]:
        s["characters"] = [keep if c == drop else c for c in s.get("characters", [])]
        s["characters"] = list(dict.fromkeys(s["characters"]))
        if s.get("location") == drop:
            s["location"] = keep
    v["cast"]["characters"] = [c for c in v["cast"]["characters"] if c["name"] != drop]
    v["cast"]["locations"] = [c for c in v["cast"]["locations"] if c["name"] != drop]
    store.save("videos", v)


def ref_prompts(store, vid) -> str:
    v = store.get("videos", vid)
    ch = _ch(store, v)
    lock = ch["profile"].get("aesthetic_lock", "")
    lines = []
    for c in v["cast"]["characters"]:
        lines.append(f"{c['ref'][:-4]} | {lock}. Character reference sheet, full body, neutral pose, plain background: {c['look']}")
    for l in v["cast"]["locations"]:
        lines.append(f"{l['ref'][:-4]} | {lock}. Establishing shot, no people: {l['look']}")
    return "\n".join(lines)


def refs_status(store, vid) -> dict:
    v = store.get("videos", vid)
    d = store.video_dir(vid)
    items = v.get("cast", {}).get("characters", []) + v.get("cast", {}).get("locations", [])
    have = [i["ref"] for i in items if (d / i["ref"]).exists()]
    return {"total": len(items), "have": len(have), "missing": [i["name"] for i in items if i["ref"] not in have]}


def approve_casting(store, vid):
    v = store.get("videos", vid)
    ch = _ch(store, v)
    d = store.video_dir(vid)
    kept = ch.setdefault("kept_refs", {})
    for item in v["cast"]["characters"] + v["cast"]["locations"]:
        if item.get("keep") and (d / item["ref"]).exists():
            dst = store.dir / "channel-refs" / str(ch["id"])
            dst.mkdir(parents=True, exist_ok=True)
            (dst / item["ref"]).write_bytes((d / item["ref"]).read_bytes())
            kept[item["name"]] = str(dst / item["ref"])
    store.save("channels", ch)
    _set(store, v, 6, "done")
    v = store.get("videos", vid)
    _set(store, v, 7, "gate")


# ---- ⑦ Cảnh ---------------------------------------------------------------------
def _drawn_scenes(v) -> list[dict]:
    """Cảnh cần ảnh: mọi cảnh (chế độ ảnh) hoặc chỉ cảnh kind=image (chế độ HyperFrames)."""
    sc = v.get("scenes") or []
    if v.get("engine") == "hyperframes":
        return [s for s in sc if hyperframes.is_image(s)]
    return sc


def scene_file(n: int) -> str:
    return f"scene-{n:03d}.png"


def scene_prompts(store, vid, only_missing: bool = True) -> str:
    v = store.get("videos", vid)
    ch = _ch(store, v)
    d = store.video_dir(vid)
    lock = ch["profile"].get("aesthetic_lock", "")
    refs = {c["name"]: c for c in v["cast"]["characters"] + v["cast"]["locations"]}
    lines = []
    for s in _drawn_scenes(v):
        if only_missing and (d / scene_file(s["n"])).exists():
            continue
        parts = [f"{lock}.", f"{s.get('shot', 'medium')} shot.", s.get("visual") or s["text"]]
        for c in s.get("characters", []):
            r = refs.get(c)
            parts.append(f"{c} (reference image {r['ref']}): {r['look']}." if r else f"{c}.")
        loc = refs.get(s.get("location", ""))
        if loc:
            parts.append(f"Location (reference image {loc['ref']}): {loc['look']}.")
        parts.append("Absolutely no text anywhere: no letters, words, labels, map names, signs, book titles, "
                     "captions or watermarks — use blank surfaces, symbols and shapes instead. 16:9.")
        lines.append(f"{scene_file(s['n'])[:-4]} | " + " ".join(p for p in parts if p))
    return "\n".join(lines)


def photos_status(store, vid) -> dict:
    """HyperFrames: cảnh dùng ảnh thật — đã nạp chưa, đã ghi nguồn chưa."""
    v = store.get("videos", vid)
    d = store.video_dir(vid)
    sc = [s for s in v.get("scenes") or [] if hyperframes.is_photo(s)]
    missing = [s["n"] for s in sc if not (d / hyperframes.photo_file(s["n"])).exists()]
    no_credit = [s["n"] for s in sc if s["n"] not in missing and not (s.get("photo_credit") or "").strip()]
    return {"total": len(sc), "have": len(sc) - len(missing), "missing": missing, "no_credit": no_credit}


def save_photo(store, vid, n: int, data: bytes | None, credit: str | None = None) -> str:
    """Nạp ảnh thật cho cảnh n (giữ nguyên tỷ lệ, JPEG) + ghi nguồn/giấy phép."""
    from io import BytesIO
    from PIL import Image

    v = store.get("videos", vid)
    sc = next(s for s in v["scenes"] if s["n"] == n)
    name = hyperframes.photo_file(n)
    if data:
        img = Image.open(BytesIO(data)).convert("RGB")
        img.thumbnail((3200, 3200))
        img.save(store.video_dir(vid) / name, "JPEG", quality=92)
        sc["kind"] = "photo"
    if credit is not None:
        sc["photo_credit"] = credit.strip()
    store.save("videos", v)
    return name


def photo_credits(v) -> list[str]:
    return [s["photo_credit"].strip() for s in v.get("scenes") or []
            if hyperframes.is_photo(s) and (s.get("photo_credit") or "").strip()]


def scenes_status(store, vid) -> dict:
    v = store.get("videos", vid)
    d = store.video_dir(vid)
    sc = _drawn_scenes(v)
    missing = [s["n"] for s in sc if not (d / scene_file(s["n"])).exists()]
    code = sum(1 for s in v.get("scenes") or [] if s.get("kind") == "code") if v.get("engine") == "hyperframes" else 0
    return {"total": len(sc), "have": len(sc) - len(missing), "missing": missing, "code": code}


def match_upload(name: str, v: dict) -> str | None:
    """Tên file ảnh app vẽ về → tên chuẩn trong dự án (scene-NNN.png / ref-xxx.png)."""
    base = Path(name).stem.lower()
    m = re.search(r"scene[-_ ]?0*(\d+)", base) or re.fullmatch(r"0*(\d+)", base)
    if m:
        return scene_file(int(m.group(1)))
    for item in v.get("cast", {}).get("characters", []) + v.get("cast", {}).get("locations", []):
        if base.startswith(item["ref"][:-4]) or base == slug(item["name"]):
            return item["ref"]
    return None


def save_upload(store, vid, filename: str, data: bytes) -> str | None:
    from io import BytesIO
    from PIL import Image

    v = store.get("videos", vid)
    target = match_upload(filename, v)
    if not target:
        return None
    img = Image.open(BytesIO(data)).convert("RGB")
    img.save(store.video_dir(vid) / target)
    return target


def demo_images(store, vid, which: str):
    """Ảnh placeholder để đi hết dây chuyền khi chưa vẽ ở G-Labs."""
    v = store.get("videos", vid)
    d = store.video_dir(vid)
    if which == "refs":
        for item in v["cast"]["characters"] + v["cast"]["locations"]:
            if not (d / item["ref"]).exists():
                media.placeholder_image(d / item["ref"], item["name"], item["look"], color="#2d3a2a")
    else:
        for s in _drawn_scenes(v):
            if not (d / scene_file(s["n"])).exists():
                media.placeholder_image(d / scene_file(s["n"]), f"Scene {s['n']}", s.get("visual") or s["text"])


def auto_draw(store, vid, which: str):
    """Vẽ tự động bằng Gemini. `which` = refs | scenes.
    Ảnh cảnh được đính ảnh gốc của chính nhân vật/bối cảnh trong cảnh đó làm tham chiếu,
    để 200-400 cảnh vẫn cùng một gương mặt."""
    from . import imagegen

    gen = imagegen.make(store)
    if gen is None:
        raise ValueError("Chưa bật làn vẽ tự động — thêm key Gemini ở Cài đặt.")
    v = store.get("videos", vid)
    d = store.video_dir(vid)
    jobs: list[tuple[str, str, list[bytes]]] = []   # (tên file, prompt, ảnh tham chiếu)
    if which == "refs":
        for line in ref_prompts(store, vid).splitlines():
            name, _, prompt = line.partition(" | ")
            if prompt and not (d / f"{name}.png").exists():
                jobs.append((f"{name}.png", prompt, []))
    else:
        refs = {c["name"]: c["ref"] for c in v["cast"]["characters"] + v["cast"]["locations"]}
        by_n = {s["n"]: s for s in v["scenes"]}
        for line in scene_prompts(store, vid, only_missing=True).splitlines():
            name, _, prompt = line.partition(" | ")
            n = int(re.search(r"(\d+)", name).group(1))
            sc = by_n.get(n, {})
            imgs = []
            for who in list(sc.get("characters", [])) + [sc.get("location", "")]:
                f = refs.get(who)
                if f and (d / f).exists():
                    imgs.append((d / f).read_bytes())
            jobs.append((f"{name}.png", prompt, imgs))
    if not jobs:
        return
    v["draw"] = {"total": len(jobs), "done": 0, "errors": [], "model": gen.model, "size": gen.size,
                 "cost": round(len(jobs) * gen.cost_per_image(), 2), "tokens": 0,
                 "workers": imagegen.workers(store)}
    store.save("videos", v)
    vnd_each = int(gen.cost_per_image() * imagegen.USD_VND)
    try:
        imagegen.check_cap(store, vnd_each * len(jobs))   # chặn trước cả lô
    except imagegen.ImageError as e:
        raise ValueError(str(e)) from e

    lock = threading.Lock()
    stop: list[str] = []          # lỗi khiến cả lô phải dừng (key/quota/trần chi)

    def one(job):
        fname, prompt, imgs = job
        if stop:
            return
        try:
            with lock:                      # kiểm trần tuần tự cho khỏi lệch giữa các luồng
                imagegen.check_cap(store, vnd_each)
            data = imagegen.generate_retry(gen, prompt, imgs)   # tính tiền SAU khi vẽ được
        except imagegen.ImageError as e:
            with lock:
                v = store.get("videos", vid)
                v["draw"]["errors"].append(f"{fname}: {e}")
                store.save("videos", v)
                if any(k in str(e) for k in ("403", "hạn mức", "trần chi")):
                    stop.append(str(e))
            return
        (d / fname).write_bytes(data)
        with lock:
            imagegen.add_spend(store, vnd_each)
            v = store.get("videos", vid)
            v["draw"]["done"] += 1
            v["draw"]["tokens"] += int((gen.last_usage or {}).get("totalTokenCount") or 0)
            store.save("videos", v)

    n = imagegen.workers(store)
    if n == 1:
        for job in jobs:
            one(job)
    else:
        with ThreadPoolExecutor(max_workers=n) as pool:
            list(pool.map(one, jobs))
    if stop:
        raise ValueError(stop[0])


def drop_missing_scenes(store, vid):
    """Bỏ N cảnh · sang Giọng — cảnh bị bỏ không có trong video; lời thoại gộp vào cảnh trước."""
    v = store.get("videos", vid)
    d = store.video_dir(vid)
    if v.get("engine") == "hyperframes":      # không bỏ cảnh — cảnh thiếu ảnh / ảnh thật chuyển sang vẽ bằng code
        for s in v["scenes"]:
            if ((hyperframes.is_image(s) and not (d / scene_file(s["n"])).exists()) or
                    (hyperframes.is_photo(s) and not (d / hyperframes.photo_file(s["n"])).exists())):
                s["kind"] = "code"
        store.save("videos", v)
        return
    kept = []
    for s in v["scenes"]:
        if (d / scene_file(s["n"])).exists() or not kept:
            kept.append(s)
        else:
            kept[-1]["text"] += " " + s["text"]
    v["scenes"] = kept
    store.save("videos", v)


def approve_scenes(store, vid):
    st = scenes_status(store, vid)
    if st["missing"]:
        raise ValueError(f"Còn thiếu {len(st['missing'])} ảnh cảnh — vẽ tiếp, hoặc bấm 'Bỏ cảnh thiếu'.")
    ph = photos_status(store, vid)
    if ph["missing"]:
        raise ValueError(f"Còn thiếu {len(ph['missing'])} ảnh thật (cảnh {', '.join(map(str, ph['missing'][:8]))}) — "
                         "nạp ảnh, hoặc chuyển các cảnh đó sang vẽ bằng code.")
    v = store.get("videos", vid)
    _set(store, v, 7, "done")
    v = store.get("videos", vid)
    _set(store, v, 8, "gate")


# ---- ⑧ Giọng ---------------------------------------------------------------------
def narration_text(v) -> str:
    return "\n\n".join(v["script"])


def save_voice(store, vid, mp3: bytes | None, srt: bytes | None, mp3_name: str = "voice.mp3"):
    v = store.get("videos", vid)
    d = store.video_dir(vid)
    voice = v.get("voice") or {}
    if mp3:
        ext = Path(mp3_name).suffix.lower() or ".mp3"
        p = d / f"voice{ext}"
        p.write_bytes(mp3)
        voice = {"file": p.name, "srt": None}  # đổi file giọng thì .srt cũ tự gỡ
        (d / "voice.srt").unlink(missing_ok=True)
    if srt:
        (d / "voice.srt").write_bytes(srt)
        voice["srt"] = "voice.srt"
    if voice.get("file"):
        voice["duration"] = round(media.audio_duration(d / voice["file"]), 2)
        voice["expected"] = round(media.est_seconds(narration_text(v)), 1)
    v["voice"] = voice
    store.save("videos", v)


def demo_voice(store, vid):
    v = store.get("videos", vid)
    d = store.video_dir(vid)
    mp3 = media.demo_tts(narration_text(v), d / "voice.mp3")
    dur = media.audio_duration(mp3)
    cues = media.estimate_srt(media.sentences(" ".join(v["script"])), dur)
    (d / "voice.srt").write_text(media.write_srt(cues), encoding="utf-8")
    v["voice"] = {"file": "voice.mp3", "srt": "voice.srt", "duration": round(dur, 2), "demo": True,
                  "expected": round(media.est_seconds(narration_text(v)), 1)}
    store.save("videos", v)


def elevenlabs_voice(store, vid, client=None):
    """Nguồn giọng thứ hai (Nâng cao): Studio tự đọc bằng ElevenLabs, mốc thời gian có sẵn."""
    from . import tts

    v = store.get("videos", vid)
    d = store.video_dir(vid)
    try:
        mp3, cues = tts.synthesize(v["script"], store.get_setting("elevenlabs_api_key"),
                                   store.get_setting("elevenlabs_voice_id"), d / "voice.mp3", client)
    except tts.TTSError as e:
        raise ValueError(str(e)) from e
    (d / "voice.srt").write_text(media.write_srt(cues), encoding="utf-8")
    v = store.get("videos", vid)
    v["voice"] = {"file": "voice.mp3", "srt": "voice.srt", "duration": round(media.audio_duration(mp3), 2),
                  "expected": round(media.est_seconds(narration_text(v)), 1), "source": "elevenlabs"}
    store.save("videos", v)


def write_delivery(store, llm, vid):
    """Claude viết lại kịch bản cho TAI nghe: ngắt nhịp, nhấn nhá, kèm chỉ đạo từng câu.
    Chữ dùng cho mọi giọng; phần chỉ đạo chỉ Gemini TTS đọc được."""
    v = store.get("videos", vid)
    ch = _ch(store, v)
    ctx = {"channel": ch, "title": v["title"], "script": "\n\n".join(v["script"])}
    system, prompt = prompts.delivery(ctx)
    out = llm.run("delivery", schemas.Delivery, system, prompt, ctx)
    v = store.get("videos", vid)
    v["delivery"] = [l.model_dump() for l in out.lines]
    store.save("videos", v)


def spoken_paragraphs(v) -> list[str]:
    """Chữ đem đi đọc: ưu tiên bản đọc Claude soạn, không có thì dùng kịch bản."""
    if v.get("delivery"):
        return [l["text"] for l in v["delivery"] if l.get("text", "").strip()]
    return v["script"]


def edge_voice(store, vid):
    """Ô ⑧ · đọc bằng giọng neural Microsoft (miễn phí), mốc thời gian đo thật."""
    from . import tts

    v = store.get("videos", vid)
    d = store.video_dir(vid)
    try:
        mp3, cues = tts.edge_speak(spoken_paragraphs(v), d / "voice.mp3",
                                   store.get_setting("edge_voice") or tts.EDGE_DEFAULT,
                                   store.get_setting("edge_rate") or "+0%")
    except tts.TTSError as e:
        raise ValueError(str(e)) from e
    (d / "voice.srt").write_text(media.write_srt(cues), encoding="utf-8")
    v = store.get("videos", vid)
    v["voice"] = {"file": "voice.mp3", "srt": "voice.srt", "duration": round(media.audio_duration(mp3), 2),
                  "expected": round(media.est_seconds(narration_text(v)), 1), "source": "edge",
                  "voice_name": store.get_setting("edge_voice") or tts.EDGE_DEFAULT,
                  "delivery": bool(v.get("delivery"))}
    store.save("videos", v)


def gemini_voice(store, vid, client=None):
    """Ô ⑧ · đọc bằng Gemini TTS, ngữ điệu lấy từ giọng kể của kênh."""
    from . import imagegen, tts

    v = store.get("videos", vid)
    ch = _ch(store, v)
    d = store.video_dir(vid)
    key = store.get_setting("gemini_api_key") or imagegen.key_from_env()
    style = tts.gemini_style(ch, store.get_setting("tts_style", ""))
    try:
        imagegen.check_cap(store, tts.gemini_quote(spoken_paragraphs(v)), "đọc giọng")
    except imagegen.ImageError as e:
        raise ValueError(str(e)) from e
    try:
        mp3, cues, tokens = tts.gemini_speak(
            spoken_paragraphs(v), key, d / "voice.mp3", store.get_setting("tts_voice") or tts.DEFAULT_VOICE, style,
            store.get_setting("tts_model") or "gemini-3.8-flash-tts", client, lines=v.get("delivery"))
    except tts.TTSError as e:
        raise ValueError(str(e)) from e
    (d / "voice.srt").write_text(media.write_srt(cues), encoding="utf-8")
    dur = media.audio_duration(mp3)
    vnd = int(dur / 60 * tts.GEMINI_VND_PER_MIN) + 1
    imagegen.add_spend(store, vnd)   # tính theo độ dài audio THẬT, sau khi đọc xong
    v = store.get("videos", vid)
    v["voice"] = {"file": "voice.mp3", "srt": "voice.srt", "duration": round(dur, 2),
                  "expected": round(media.est_seconds(narration_text(v)), 1), "source": "gemini",
                  "voice_name": store.get_setting("tts_voice") or tts.DEFAULT_VOICE, "tokens": tokens,
                  "style": style, "vnd": vnd}
    store.save("videos", v)


def approve_voice(store, llm, vid):
    v = store.get("videos", vid)
    if not (v.get("voice") or {}).get("file"):
        raise ValueError("Chưa nạp file giọng (.mp3).")
    _set(store, v, 8, "done")
    run_package(store, llm, vid)


# ---- ⑨ Đóng gói ------------------------------------------------------------------
def run_package(store, llm, vid, render: bool = True, size=(1920, 1080), fps: int = 30, keep_meta: bool = False,
                rewrite: bool = False):
    """keep_meta: ráp lại (ảnh/giọng mới) mà giữ mô tả + tag đã có — không gọi AI lại.
    rewrite (HyperFrames): bắt Claude vẽ lại mọi đoạn; mặc định chỉ vẽ đoạn còn thiếu hoặc đã đổi."""
    v = store.get("videos", vid)
    old_meta = (v.get("package") or {}).get("meta") if keep_meta else None
    _set(store, v, 9, "running")
    ch = _ch(store, v)
    d = store.video_dir(vid)
    audio = d / v["voice"]["file"]
    dur = media.audio_duration(audio)
    cues = media.parse_srt((d / v["voice"]["srt"]).read_text(encoding="utf-8")) if v["voice"].get("srt") else None
    scenes, mode = media.align_scenes([dict(s) for s in v["scenes"]], cues, dur)
    # phụ đề: dùng .srt thật nếu có, không thì sinh theo cảnh
    sub_cues = cues or [{"start": s["start"], "end": s["end"], "text": s["text"]} for s in scenes]
    if (d / "captions.srt").exists():   # phụ đề hiển thị riêng (mốc thật từng câu) — KHÔNG đụng mốc cảnh ở voice.srt
        sub_cues = media.parse_srt((d / "captions.srt").read_text(encoding="utf-8"))
    (d / "subtitles.srt").write_text(media.write_srt(sub_cues), encoding="utf-8")

    # chương theo đoạn kịch bản
    starts, seen = [], set()
    for s in scenes:
        if s["para"] not in seen:
            seen.add(s["para"])
            starts.append((s["start"], s["text"][:80]))
    ctx = {"title": v["title"], "language": ch["profile"]["language"], "section_starts": [t for _, t in starts],
           "funnel": ch["profile"].get("funnel"), "music_credit": v.get("music_credit")}
    if old_meta and len(old_meta.get("chapter_titles", [])) == len(starts):
        meta = dict(old_meta)
    else:
        system, prompt = prompts.metadata(ctx)
        meta = llm.run("metadata", schemas.Metadata, system, prompt, ctx).model_dump()
    chapters = [(t, name) for (t, _), name in zip(starts, meta["chapter_titles"])]
    if chapters:
        chapters[0] = (0.0, chapters[0][1])
    meta["chapters"] = [f"{int(t // 60):02d}:{int(t % 60):02d} {name}" for t, name in chapters]
    thumb = d / "thumbnail.jpg"
    if not thumb.exists():
        compose_thumb(store, vid)
    motions = media.motion_plan(scenes)
    for s, m in zip(scenes, motions):
        s["motion"] = m
    hf_mode = v.get("engine") == "hyperframes"

    def shown(s):
        if hf_mode and hyperframes.is_photo(s):
            return hyperframes.photo_file(s["n"])
        return scene_file(s["n"]) if not hf_mode or hyperframes.is_image(s) else None

    timeline = [{"n": s["n"], "image": shown(s),
                 "start": s["start"], "end": s["end"], "text": s["text"], "motion": s["motion"]} for s in scenes]
    (d / "timeline.json").write_text(json.dumps(timeline, ensure_ascii=False, indent=1), encoding="utf-8")
    desc = meta["description"] + ("\n\n" + "\n".join(meta["chapters"]) if len(meta["chapters"]) >= 3 else "")
    credits = photo_credits(v) if hf_mode else []
    if credits:
        desc += "\n\nImage credits:\n" + "\n".join(f"- {c}" for c in dict.fromkeys(credits))
    meta_txt = f"TITLE:\n{v['title']}\n\nDESCRIPTION:\n{desc}\n\nTAGS:\n{', '.join(meta['tags'])}\n"
    (d / "metadata.txt").write_text(meta_txt, encoding="utf-8")
    files = {f"images/{t['image']}": d / t["image"] for t in timeline if t["image"] and (d / t["image"]).exists()}
    files.update({f"audio/{v['voice']['file']}": audio, "subtitles.srt": d / "subtitles.srt",
                  "thumbnail.jpg": thumb, "timeline.json": d / "timeline.json", "metadata.txt": d / "metadata.txt"})
    music = d / "music.mp3" if (d / "music.mp3").exists() else None
    if music:
        files["audio/music.mp3"] = music
    media.export_kit(d / "bo-roi.zip", files, {"HUONG-DAN.txt": KIT_README})
    v = store.get("videos", vid)
    v["package"] = {"mode": mode, "duration": round(dur, 1), "scenes": len(scenes), "meta": meta,
                    "kit": "bo-roi.zip", "mp4": None, "render": "pending" if render else "skipped",
                    "description": desc, "engine": v.get("engine") or "images"}
    store.save("videos", v)
    if render and hf_mode:
        hyperframes.build(store, vid, scenes, audio, sub_cues, music, d / "video.mp4", rewrite=rewrite)
        v = store.get("videos", vid)
        v["package"]["mp4"] = "video.mp4"
        v["package"]["render"] = "done"
    elif render:
        def progress(i, n):
            if i % 10 == 0 or i == n:
                vv = store.get("videos", vid)
                vv["package"]["render"] = f"{i}/{n}"
                store.save("videos", vv)
        media.render_video(scenes, {s["n"]: d / scene_file(s["n"]) for s in scenes}, audio, d / "subtitles.srt",
                           d / "video.mp4", music=music, size=size, fps=fps, progress=progress)
        v = store.get("videos", vid)
        v["package"]["mp4"] = "video.mp4"
        v["package"]["render"] = "done"
    _set(store, v, 9, "gate")


def set_main(store, vid, name: str) -> str:
    """Đặt một bản MP4 đã dựng làm bản chính (video.mp4). Bản chính cũ được giữ lại, đổi tên."""
    d = store.video_dir(vid)
    src = (d / name).resolve()
    if src.parent != d.resolve() or src.suffix != ".mp4" or not src.exists():
        raise ValueError(f"Không thấy bản {name}.")
    if src.name == "video.mp4":
        return "video.mp4"
    main = d / "video.mp4"
    kept = ""
    if main.exists():
        k = 1
        while (d / f"ban-chinh-cu-{k}.mp4").exists():
            k += 1
        kept = f"ban-chinh-cu-{k}.mp4"
        main.rename(d / kept)
    src.rename(main)
    v = store.get("videos", vid)
    pk = v.get("package")
    if pk is not None:
        pk["mp4"] = "video.mp4"
        pk["main_from"] = name
        store.save("videos", v)
    return kept


def finish(store, vid):
    import datetime

    v = store.get("videos", vid)
    _set(store, v, 9, "done", finished_at=datetime.date.today().isoformat())
    ch = _ch(store, v)
    ch.setdefault("done_topics", []).append(v["topic"])
    store.save("channels", ch)


def reopen(store, vid, step: int):
    """Sửa tay ô đã xong: đưa ô đó về cổng; các ô sau khoá lại (phải duyệt lại)."""
    v = store.get("videos", vid)
    for i in STEPS:
        if i > step:
            v["status"][str(i)] = "locked"
    _set(store, v, step, "gate")


KIT_README = """BỘ NGUYÊN LIỆU RỜI
images/       ảnh cảnh theo thứ tự (scene-001.png …)
audio/        giọng đọc (+ nhạc nền nếu có)
subtitles.srt phụ đề canh giờ
timeline.json mỗi cảnh: ảnh, giây bắt đầu, giây kết thúc, lời thoại
metadata.txt  tiêu đề · mô tả · tag · chương
thumbnail.jpg ảnh bìa

Dựng trong CapCut: kéo ảnh theo timeline.json vào track hình, kéo giọng vào track tiếng,
nhập subtitles.srt (Văn bản → Nhập phụ đề). Nghe lại 30 giây đầu, chỉnh nhịp vài chỗ, rồi xuất.
"""
