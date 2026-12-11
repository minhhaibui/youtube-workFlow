"""Làn dựng hình HyperFrames: Claude (CLI, opus) vẽ cảnh bằng HTML/SVG/GSAP, chỉ vài cảnh dùng ảnh Gemini.

Chia việc:
- CODE làm phần đếm/đo: chọn cảnh nào dùng ảnh, chia video thành đoạn ~90s, ghép giọng + phụ đề +
  các đoạn vào `index.html` gốc, gọi `npx hyperframes render`.
- CLAUDE chỉ làm phần cần gu: mỗi đoạn một lượt `claude -p` viết `compositions/seg-NN.html`.

Mỗi đoạn có thư mục làm việc riêng `hf/work/seg-NN/` (host tạm + skill + ảnh của riêng đoạn đó) để
Claude lint/snapshot đoạn của mình mà không đụng đoạn khác đang viết song song.
"""
from __future__ import annotations

import hashlib
import html
import json
import os
import re
import shutil
import subprocess
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

HF_VERSION = "0.8.75"          # ghim bản CLI để video dựng lại vẫn ra y hệt
IMAGE_RATIO = 0.1              # mặc định ~10% cảnh dùng ảnh Gemini
PHOTO_RATIO = 0.1              # ~10% cảnh dùng ẢNH THẬT (tư liệu public domain/CC, user tự nạp)
SEGMENT_S = 90.0               # một lượt Claude viết tối đa ~90 giây hình
SEG_TIMEOUT = 90 * 60          # một đoạn 90s mất ~40 phút opus — cho dư
SIZE = (1920, 1080)
RESOLUTION = "4k"              # chốt 28/09/2026 (video 2+): bố cục vẫn 1920x1080, Chrome chụp DPR 2 → 3840x2160
BURN_CAPTIONS = False          # chốt 28/09/2026: không in phụ đề vào hình, chỉ tải captions.srt lên YouTube làm CC
CAPTION_TRACK = 90
XFADE = 0.8                    # hai đoạn liền nhau chồng lên nhau 0,8s và mờ dần sang nhau — không cắt cụt

AGENT_TOOLS = ["Skill", "Read", "Write", "Edit", "Glob", "Grep", "Bash(npx hyperframes:*)",
               f"Bash(npx hyperframes@{HF_VERSION}:*)", "Bash(npx --yes hyperframes:*)",
               f"Bash(npx --yes hyperframes@{HF_VERSION}:*)", "Bash(ls:*)", "Bash(mkdir:*)"]


class HFError(RuntimeError):
    pass


# ---- chế độ ---------------------------------------------------------------------
def engine(store, v: dict) -> str:
    """images (ảnh tĩnh + zoom, ffmpeg) | hyperframes. Video ghi riêng thì theo video, không thì theo Cài đặt."""
    e = v.get("engine") or store.get_setting("render_engine") or "images"
    return e if e in ("images", "hyperframes") else "images"


def _ratio(store, key: str, default: float) -> float:
    try:
        return max(0.0, min(1.0, float(store.get_setting(key) or default)))
    except ValueError:
        return default


def image_ratio(store) -> float:
    return _ratio(store, "hf_image_ratio", IMAGE_RATIO)


def photo_ratio(store) -> float:
    return _ratio(store, "hf_photo_ratio", PHOTO_RATIO)


def workers(store) -> int:
    try:
        return max(1, min(16, int(store.get_setting("hf_workers") or 2)))
    except ValueError:
        return 2


def _spread_pick(scenes: list[dict], k: int, score, n_total: int) -> set[int]:
    """Lấy k cảnh điểm cao nhất, hai cảnh cách nhau ≥ gap (theo số cảnh) để không dồn cục."""
    n = len(scenes)
    k = min(n, k)
    if not k:
        return set()
    gap = max(1, n_total // (k * 2))
    order = sorted(range(n), key=lambda i: (-score(scenes[i]), i))
    picked: list[int] = []
    for i in order:
        if len(picked) == k:
            break
        if all(abs(scenes[i]["n"] - scenes[j]["n"]) >= gap for j in picked):
            picked.append(i)
    for i in order:                              # chưa đủ vì luật cách quãng → lấp nốt
        if len(picked) == k:
            break
        if i not in picked:
            picked.append(i)
    return {scenes[i]["n"] for i in picked}


def _count(n: int, ratio: float) -> int:
    k = min(n, round(n * ratio))
    return 1 if ratio > 0 and n and k == 0 else k


def pick_image_scenes(scenes: list[dict], ratio: float) -> set[int]:
    """Chọn cảnh dùng ảnh Gemini: ưu tiên cảnh có người + góc rộng/vừa (chỗ code vẽ kém nhất),
    rải đều theo video để không dồn cục một chỗ."""
    def score(s):
        return (2 if s.get("characters") else 0) + (1 if s.get("shot") in ("wide", "medium") else 0)
    return _spread_pick(scenes, _count(len(scenes), ratio), score, len(scenes))


def pick_photo_scenes(scenes: list[dict], ratio: float) -> set[int]:
    """Cảnh dùng ảnh thật: chỉ lấy cảnh Claude chấm photo_fit ≥ 2 (lời kể nhắc đúng thứ có thật) —
    thà ít hơn tỷ lệ còn hơn nhét ảnh thật vào cảnh không có gì thật để chiếu."""
    cands = [s for s in scenes if (s.get("photo_fit") or 0) >= 2]
    return _spread_pick(cands, _count(len(scenes), ratio), lambda s: s.get("photo_fit") or 0, len(scenes))


def assign_kinds(scenes: list[dict], image_ratio: float, photo_ratio: float = 0.0) -> None:
    photo = pick_photo_scenes(scenes, photo_ratio)
    img = pick_image_scenes([s for s in scenes if s["n"] not in photo], image_ratio * len(scenes) /
                            max(1, len(scenes) - len(photo)))
    for s in scenes:
        s["kind"] = "photo" if s["n"] in photo else "image" if s["n"] in img else "code"


KINDS = ("code", "image", "photo")


def is_image(s: dict) -> bool:
    return s.get("kind", "image") == "image"


def is_photo(s: dict) -> bool:
    return s.get("kind") == "photo"


def photo_file(n: int) -> str:
    return f"photo-{n:03d}.jpg"


# ---- chia đoạn ------------------------------------------------------------------
def split_segments(scenes: list[dict], max_s: float = SEGMENT_S) -> list[dict]:
    """Cảnh đã căn giờ (start/end) → các đoạn ≤ max_s, cắt ở ranh giới cảnh, ưu tiên ranh giới đoạn văn."""
    segs: list[list[dict]] = []
    cur: list[dict] = []
    for s in scenes:
        if cur:
            length = s["end"] - cur[0]["start"]
            new_para = s.get("para") != cur[-1].get("para")
            if length > max_s or (new_para and s["start"] - cur[0]["start"] >= max_s * 0.6):
                segs.append(cur)
                cur = []
        cur.append(s)
    if cur:
        segs.append(cur)
    out = []
    for i, group in enumerate(segs):
        start = group[0]["start"]
        end = segs[i + 1][0]["start"] if i + 1 < len(segs) else group[-1]["end"]
        out.append({"id": f"seg-{i + 1:02d}", "start": round(start, 3), "end": round(end, 3),
                    "tail": XFADE if i + 1 < len(segs) else 0.0,   # đuôi chồng lên đầu đoạn sau
                    "scenes": [s["n"] for s in group]})
    return out


def seg_fingerprint(seg: dict, scenes: dict[int, dict]) -> str:
    """Đổi lời/mô tả/mốc giờ/loại cảnh của đoạn → phải viết lại; không đổi → dùng lại, 0 quota."""
    raw = json.dumps([[scenes[n].get(k) for k in ("text", "visual", "kind", "start", "end", "photo_credit")]
                      for n in seg["scenes"]],
                     ensure_ascii=False)
    return hashlib.sha1(raw.encode()).hexdigest()[:12]


# ---- HTML do code sinh ---------------------------------------------------------------
CAP_MAX_CHARS = 110   # chữ 40px trong khung 1600px ≈ 70 ký tự/dòng → tối đa 2 dòng


_SENT_END = re.compile(r"(?<=[.?!])['’”\"]?\s+(?=['‘“\"]?[A-Z])")
MIN_CAP_CHARS = 18


def _split_sentences(cues: list[dict]) -> list[dict]:
    """Mỗi phụ đề MỘT câu: cue từ SRT có lúc chứa 2 câu (bộ tách câu bỏ sót dấu chấm trước dấu nháy đóng
    ".' In January…"). Mảnh ngắn hơn MIN_CAP_CHARS gộp vào mảnh kế; thời gian chia theo số ký tự."""
    out = []
    for c in cues:
        text = c["text"].strip()
        pieces, pos = [], 0
        for m in _SENT_END.finditer(text):
            pieces.append(text[pos:m.end()].strip())
            pos = m.end()
        pieces.append(text[pos:].strip())
        merged: list[str] = []
        for p in pieces:
            if merged and (len(p) < MIN_CAP_CHARS or len(merged[-1]) < MIN_CAP_CHARS):
                merged[-1] = f"{merged[-1]} {p}"
            else:
                merged.append(p)
        if len(merged) == 1:
            out.append(c)
            continue
        total = sum(len(p) for p in merged)
        t = c["start"]
        for k, p in enumerate(merged):
            end = c["end"] if k == len(merged) - 1 else t + (c["end"] - c["start"]) * len(p) / total
            out.append({"start": round(t, 3), "end": round(end, 3), "text": p})
            t = end
    return out


def split_long_cues(cues: list[dict], max_chars: int = CAP_MAX_CHARS) -> list[dict]:
    """Câu dài hơn 2 dòng → tách thành các phần GẦN BẰNG NHAU, cắt ở dấu câu gần điểm chia (không có thì
    ở dấu cách gần nhất), thời gian chia theo số ký tự. Chia đều để không còn đuôi mồ côi kiểu "soldiers."
    (Video 2: câu trích dài hiện phụ đề 4 dòng; bản đầu của hàm này để lại đuôi 1 chữ nháy 0,5s.)"""
    out = []
    for c in _split_sentences(cues):
        text = c["text"].strip()
        if len(text) <= max_chars:
            out.append(c)
            continue
        n = -(-len(text) // max_chars)
        parts, rest = [], text
        for k in range(n, 1, -1):
            target = len(rest) // k
            best = None
            # dấu KẾT CÂU được tìm trong vùng rộng (50-150% điểm chia) — ưu tiên hơn dấu phẩy
            for pncs, lo, hi in (((". ", "? ", "! ", ".' ", "?' ", "!' ", ".” ", '." ', "... "),
                                  int(target * 0.5), min(len(rest) - 1, int(target * 1.5), max_chars)),
                                 (("; ", ": ", ", ", " — "),
                                  int(target * 0.75), min(len(rest) - 1, int(target * 1.25), max_chars))):
                for pnc in pncs:
                    i = rest.rfind(pnc, lo, hi + 1)
                    while i >= 0:
                        cut = i + len(pnc)
                        if best is None or abs(cut - target) < abs(best - target):
                            best = cut
                        i = rest.rfind(pnc, lo, i)
                if best is not None:
                    break
            if best is None:
                # cắt ở dấu cách gần điểm chia nhưng KHÔNG ngay sau từ chức năng ("…in the" / "newspaper")
                spaces = [m.start() for m in re.finditer(" ", rest) if 0 < m.start() < max_chars]
                good = [x + 1 for x in spaces if not _FUNC_END.search(rest[:x])]
                cands = good or [x + 1 for x in spaces]
                best = min(cands, key=lambda x: abs(x - target)) if cands else max_chars
            parts.append(rest[:best].strip())
            rest = rest[best:].strip()
        parts.append(rest)
        total = sum(len(p) for p in parts)
        t = c["start"]
        for k, p in enumerate(parts):
            end = c["end"] if k == len(parts) - 1 else t + (c["end"] - c["start"]) * len(p) / total
            out.append({"start": round(t, 3), "end": round(end, 3), "text": p})
            t = end
    return out


_GLUE = re.compile(r"\b(a|an|the|of|in|on|at|by|to|for|from|with|and|or|his|her|its|their|our|this|that|no|not|is|was|are|were|as|than|into|onto|over)\s+(?=\S)", re.I)


_FUNC_END = re.compile(r"\b(a|an|the|of|in|on|at|by|to|for|from|with|and|or|his|her|its|their|our|this|that|no|not|is|was|are|were|as|than|into|onto|over|against|about|after|before|between|during|under|upon|within|without|through|toward|towards|among|via|like|but|so|if|when|while|because|'is)$", re.I)


def glue_short_words(text: str) -> str:
    """Nối từ chức năng ngắn với từ sau bằng khoảng trắng không ngắt (U+00A0) để trình duyệt không xuống dòng
    kiểu "in the / newspaper" hay "on an equal / footing"."""
    text = _GLUE.sub(lambda m: m.group(1) + "\u00a0", text)
    # tên riêng 2 chữ (Franz Ferdinand, Franz Joseph) không bị xuống dòng giữa chừng
    return re.sub(r"\b([A-Z][a-zà-ÿ]+) (?=[A-Z][a-zà-ÿ]+\b)", "\\1\u00a0", text)


def caption_clips(cues: list[dict], t0: float = 0.0, t1: float | None = None) -> str:
    rows = []
    for i, c in enumerate(split_long_cues(cues)):
        if t1 is not None and (c["end"] <= t0 or c["start"] >= t1):
            continue
        start = max(c["start"], t0) - t0
        end = (min(c["end"], t1) if t1 is not None else c["end"]) - t0
        if end - start < 0.05:
            continue
        rows.append(f'<div id="cap{i + 1}" class="clip cap" data-start="{start:.3f}" data-duration="{end - start:.3f}" '
                    f'data-track-index="{CAPTION_TRACK}"><span>{html.escape(glue_short_words(c["text"]))}</span></div>')
    return "\n      ".join(rows)


HEAD = """<!doctype html>
<html lang="en">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=1920, height=1080" />
    <script src="https://cdn.jsdelivr.net/npm/gsap@3.14.2/dist/gsap.min.js"></script>
    <link rel="preconnect" href="https://fonts.googleapis.com" />
    <link href="https://fonts.googleapis.com/css2?{fonts}&display=swap" rel="stylesheet" />
    <style>
      * {{ margin: 0; padding: 0; box-sizing: border-box; }}
      html, body {{ width: 1920px; height: 1080px; overflow: hidden; background: #000; }}
      body {{ font-family: "Inter", sans-serif; }}
      .cap {{ z-index: 70; position: absolute; left: 160px; width: 1600px; bottom: 54px; text-align: center;
        text-wrap: balance; line-height: 1.62; }}
      .cap span {{ display: inline; padding: 7px 26px; border-radius: 12px;   /* nền ôm TỪNG dòng, không rộng cố định */
        -webkit-box-decoration-break: clone; box-decoration-break: clone;
        background: rgba(10, 8, 14, 0.72); font: 600 40px/1.62 "Inter", sans-serif; color: #fbf6ea;
        text-shadow: 0 2px 6px rgba(0, 0, 0, 0.5); }}
    </style>
  </head>
"""

FONTS = "family=Inter:wght@400;600;800&family=Cinzel:wght@500;700&family=Playfair+Display:wght@600;800"


def host_html(duration: float, segs: list[dict], cues: list[dict], audio: str | None, music: str | None,
              t0: float = 0.0) -> str:
    """index.html gốc: giọng (+ nhạc −24 dB) + mỗi đoạn một ô sub-composition + phụ đề.
    Đoạn sau nằm lớp trên, mờ dần hiện ra trong XFADE giây đè lên đuôi của đoạn trước."""
    slots, fades = [], []
    for i, s in enumerate(segs):
        slots.append(f'<div id="{s["id"]}" data-composition-id="{s["id"]}" data-composition-src="compositions/{s["id"]}.html" '
                     f'data-start="{s["start"] - t0:.3f}" data-duration="{s["end"] - s["start"] + s.get("tail", 0):.3f}" '
                     f'data-track-index="{10 + i}" data-width="{SIZE[0]}" data-height="{SIZE[1]}"></div>')
        if i > 0:
            fades.append(f'tl.fromTo("#{s["id"]}", {{ opacity: 0 }}, {{ opacity: 1, duration: {XFADE}, ease: "sine.inOut" }}, '
                         f'{s["start"] - t0:.3f});')
    media_tags = []
    if audio:
        media_tags.append(f'<audio id="voice" src="{audio}" data-start="0" data-duration="{duration:.3f}" '
                          f'data-volume="1" data-track-index="0"></audio>')
    if music:
        media_tags.append(f'<audio id="music" src="{music}" data-start="0" data-duration="{duration:.3f}" '
                          f'data-volume="0.063" data-track-index="2"></audio>')   # −24 dB
    body = "\n      ".join(media_tags + slots + ([caption_clips(cues, t0, t0 + duration)] if BURN_CAPTIONS else []))
    return (HEAD.format(fonts=FONTS) + f"""  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="{duration:.3f}" data-width="{SIZE[0]}" data-height="{SIZE[1]}">
      {body}
    </div>
    <script>
      window.__timelines = window.__timelines || {{}};
      const tl = gsap.timeline({{ paused: true }});
      {chr(10).join("      " + f for f in fades).strip()}
      window.__timelines["main"] = tl;
    </script>
  </body>
</html>
""")


# ---- brief cho Claude ----------------------------------------------------------------
def seg_brief(ch: dict, title: str, seg: dict, scenes: dict[int, dict], prev_note: str) -> str:
    p = ch.get("profile", {})
    brand = p.get("brand") or {}
    dur = seg["end"] - seg["start"]
    edges = []
    if seg["start"] > 0:
        edges.append(f"- The first {XFADE} s are cross-faded over the end of the previous segment: be FULLY DRAWN at t=0 "
                     "(no fade-in from black, no build-up from empty) — just keep gentle motion.")
    if seg.get("tail"):
        edges.append(f"- The last {seg['tail']} s ({dur:.2f}→{dur + seg['tail']:.2f} s) are a cross-fade tail under the next "
                     "segment: keep the final beat's scene on screen and slowly moving; start nothing new, no fade to black.")
    edges = "\n".join(edges)
    beats = []
    for n in seg["scenes"]:
        s = scenes[n]
        a, b = s["start"] - seg["start"], s["end"] - seg["start"]
        line = f"- beat {n}: {a:.2f}s → {b:.2f}s · shot {s.get('shot', 'medium')}\n  NARRATION: {s['text']}\n  VISUAL IDEA: {s.get('visual') or '(none)'}"
        if is_image(s):
            line += (f"\n  ⚠️ IMAGE BEAT: use `assets/scene-{n:03d}.png` (16:9 illustration) full-bleed as the base layer "
                     "with slow camera motion; you may add light code-drawn overlays (labels, arrows, count-ups) on top.")
        elif is_photo(s):
            line += (f"\n  📷 REAL PHOTO BEAT: show `assets/{photo_file(n)}` — a real archival/documentary photo of "
                     f"{s.get('photo_subject') or 'the subject'} (any aspect ratio). Treat it like a documentary: never stretch, "
                     "crop or recolour it into something it isn't; present it framed (museum card / archive print / blurred "
                     "fill behind a contained photo) with slow push or pan, optional highlight circle or label. Put a small, "
                     f"legible credit line in a corner: \"{(s.get('photo_credit') or 'Source: see description').strip()[:120]}\".")
        beats.append(line)
    return f"""# Segment brief — {seg['id']} of "{title}"

SEGMENT_ID={seg['id']}

You are drawing ONE segment of a faceless YouTube video (market: {p.get('market', 'US')}, language: {p.get('language', 'English')})
as a HyperFrames **sub-composition**. Narration audio and captions are added by the host — you only draw visuals.

## Deliverable
Write `compositions/{seg['id']}.html` — a sub-composition (`<template>` wrapper, styles + markup + script INSIDE the template,
root `<div id="root" data-composition-id="{seg['id']}" data-width="1920" data-height="1080">`, timeline registered as
`window.__timelines["{seg['id']}"]`). Its length is exactly **{dur + seg.get('tail', 0):.2f} s**; time 0 = start of this segment.
{edges}
`index.html` in this folder is a host that mounts your file with the segment's captions, so preview/lint/snapshot work.
Do NOT edit `index.html`. Do NOT render an MP4.

## Channel look (keep it consistent — other segments are drawn by other runs with this same brief header)
- Visual mode: {p.get('mode', '')}
- Aesthetic: {p.get('aesthetic_lock', '')}
- Brand accent colours: {brand.get('text_color', '#E8B423')} / {brand.get('stroke_color', '#0C7A52')}
- Fonts already loaded by the host: Inter (sans), Cinzel and Playfair Display (display serif). Do not load other fonts.
- GSAP 3 is already loaded by the host.
- Keep the bottom 200 px free of important text (captions sit there).

## Hard rules
- Everything is drawn in code (HTML/CSS/inline SVG) EXCEPT the image / real-photo beats listed below. No other images, no image URLs,
  no stock media, no audio/video elements.
- Deterministic & seekable: one paused GSAP timeline; no setTimeout, no Math.random (seeded helper only), no CSS autoplay animations.
- Every beat must fully cover its time window with a layered scene (environment, depth, light) and movement.

## Transitions — must feel smooth and cinematic, never rough
- Between beats use soft transitions of **0.5–0.9 s** with easing (`sine.inOut` / `power2.inOut`): cross-dissolve, eased push/slide
  where both scenes move together, match-cut on a shared shape (coin → sun, map → icon), light blur-through or depth zoom.
  Start the transition ~0.3 s BEFORE the beat boundary so the new picture has landed when its words start.
- Never: hard cuts, black frames, flashes, white pops, spins/flips, iris wipes, or two transitions of the same kind in a row.
- Nothing appears or disappears instantly: every element eases in/out (≥ 0.35 s), stagger groups, keep a slow continuous
  camera drift (scale 1.00→1.06 or a gentle pan) under every beat so the frame is never frozen.
- Motion stays calm and readable: no bouncy/elastic easing on scenery, no shaking, at most one attention-grabbing move per beat.
- Start with the `/hyperframes` skill (route to `/general-video`), load `/hyperframes-core` (sub-compositions!),
  `/hyperframes-creative`, `/hyperframes-animation`, `/motion-graphics` as needed. Skip any TTS, music, image-generation
  or website-capture step. The brief is final — do not ask questions.
- Finish with `npx hyperframes lint` and `npx hyperframes validate` (0 errors), then `npx hyperframes snapshot`
  and look at the frames; fix overlaps and ugly frames.
{prev_note}
## Beats (times relative to this segment)
{chr(10).join(beats)}
"""


# ---- môi trường chạy -------------------------------------------------------------------
def node_env(store=None) -> dict:
    """PATH có Node ≥22 (HyperFrames cần). Ưu tiên Cài đặt `node_bin`, rồi nvm, rồi Homebrew."""
    env = dict(os.environ)
    cands = []
    if store is not None and store.get_setting("node_bin"):
        cands.append(Path(store.get_setting("node_bin")))
    nvm = Path.home() / ".nvm/versions/node"
    if nvm.exists():
        vers = sorted((p for p in nvm.iterdir() if re.match(r"v(2[2-9]|[3-9]\d)\.", p.name)),
                      key=lambda p: [int(x) for x in re.findall(r"\d+", p.name)], reverse=True)
        cands += [p / "bin" for p in vers]
    cands += [Path("/opt/homebrew/opt/node@22/bin"), Path("/opt/homebrew/bin"), Path("/usr/local/bin")]
    for c in cands:
        node = c / "node"
        if node.exists():
            try:
                out = subprocess.run([str(node), "-v"], capture_output=True, text=True, timeout=10).stdout
            except (OSError, subprocess.TimeoutExpired):
                continue
            m = re.match(r"v(\d+)", out.strip())
            if m and int(m.group(1)) >= 22:
                env["PATH"] = f"{c}{os.pathsep}{env.get('PATH', '')}"
                return env
    raise HFError("HyperFrames cần Node 22 trở lên — cài bằng `nvm install 22` hoặc điền thư mục bin của Node ở Cài đặt.")


def skills_dir(store) -> Path | None:
    """Bộ skill HyperFrames (cài bằng `npx skills add heygen-com/hyperframes`) — nằm ở gốc repo."""
    p = store.get_setting("hf_skills_dir") if store is not None else None
    cands = [Path(p)] if p else []
    root = Path(__file__).resolve().parents[3]   # app/src/ytstudio → repo
    cands += [root / ".agents/skills", root / ".claude/skills"]
    return next((c for c in cands if (c / "hyperframes").exists()), None)


def _prep_project(d: Path, skills: Path | None) -> None:
    d.mkdir(parents=True, exist_ok=True)
    (d / "assets").mkdir(exist_ok=True)
    (d / "compositions").mkdir(exist_ok=True)
    if not (d / "hyperframes.json").exists():
        (d / "hyperframes.json").write_text(json.dumps({
            "$schema": "https://hyperframes.heygen.com/schema/hyperframes.json",
            "paths": {"blocks": "compositions", "components": "compositions/components", "assets": "assets"},
            "media": {"autoProxy": True}}, indent=2))
    if not (d / "package.json").exists():
        (d / "package.json").write_text(json.dumps({"name": d.name, "private": True, "type": "module", "scripts": {
            "dev": f"npx --yes hyperframes@{HF_VERSION} preview",
            "check": f"npx --yes hyperframes@{HF_VERSION} check",
            "render": f"npx --yes hyperframes@{HF_VERSION} render"}}, indent=2))
    link = d / ".claude/skills"
    if skills and not link.exists():
        link.parent.mkdir(exist_ok=True)
        link.symlink_to(skills, target_is_directory=True)


def _link(src: Path, dst: Path) -> None:
    if dst.exists() or dst.is_symlink():
        dst.unlink()
    try:
        os.link(src, dst)          # hard link: không tốn chỗ, xoá thư mục làm việc không mất gốc
    except OSError:
        shutil.copy2(src, dst)


# ---- chạy ---------------------------------------------------------------------------------
def claude_cmd(store, prompt: str) -> list[str]:
    from .llm import LLMError, find_claude_cli

    bin_ = store.get_setting("cli_path") or find_claude_cli()
    if not bin_:
        raise LLMError("Không tìm thấy lệnh `claude` — HyperFrames cần Claude CLI để vẽ cảnh.")
    model = store.get_setting("hf_model") or "opus"
    return [bin_, "-p", prompt, "--model", model, "--permission-mode", "acceptEdits",
            "--allowedTools", ",".join(AGENT_TOOLS), "--setting-sources", "project", "--strict-mcp-config",
            "--no-session-persistence", "--output-format", "json"]


def write_segment(store, work: Path, seg: dict, env: dict, timeout: int = SEG_TIMEOUT) -> dict:
    """Một lượt Claude viết compositions/seg-NN.html trong thư mục làm việc của đoạn."""
    prompt = (f"Read BRIEF.md and do exactly what it says. Work only inside this folder. "
              f"Write compositions/{seg['id']}.html. Use the HyperFrames skills.")
    try:
        proc = subprocess.run(claude_cmd(store, prompt), capture_output=True, text=True, timeout=timeout,
                              cwd=work, env=env)
    except subprocess.TimeoutExpired as e:
        raise HFError(f"{seg['id']}: Claude viết quá {timeout // 60} phút.") from e
    try:
        data = json.loads(proc.stdout)
    except json.JSONDecodeError:
        raise HFError(f"{seg['id']}: Claude CLI lỗi (mã {proc.returncode}): "
                      f"{(proc.stderr or proc.stdout or '').strip()[-300:]}") from None
    if data.get("is_error") or data.get("subtype") != "success":
        msg = str(data.get("result") or data.get("subtype") or "")
        if "limit" in msg.lower():
            raise HFError(f"Hết hạn mức subscription: {msg[:300]}")
        raise HFError(f"{seg['id']}: Claude báo lỗi: {msg[:300]}")
    out = work / "compositions" / f"{seg['id']}.html"
    if not out.exists() or f'data-composition-id="{seg["id"]}"' not in out.read_text(encoding="utf-8"):
        raise HFError(f"{seg['id']}: Claude chạy xong nhưng không có compositions/{seg['id']}.html hợp lệ.")
    return {"minutes": round((data.get("duration_ms") or 0) / 60000, 1), "turns": data.get("num_turns"),
            "usd": data.get("total_cost_usd")}


def npx(env: dict) -> list[str]:
    exe = shutil.which("npx", path=env.get("PATH"))
    if not exe:
        raise HFError("Không thấy lệnh npx (Node) — cài Node 22.")
    return [exe, "--yes", f"hyperframes@{HF_VERSION}"]


LONG_RENDER_S = 300   # dài hơn 5 phút → render theo khúc (video 28 phút từng chết vì dồn ~51.000 khung ảnh)


def render(project: Path, out: Path, env: dict, progress=None, total_s: float = 0) -> Path:
    cmd = npx(env) + ["render", "--output", str(out), "--quality", "delivery", "--resolution", RESOLUTION]
    if total_s > LONG_RENDER_S:
        # render theo khúc, giữ khúc đã xong: lỗi giữa chừng thì Thử lại chạy tiếp, không làm lại từ đầu
        env = {**env, "HF_SEGMENTED_CAPTURE": "true"}
        cmd += ["--resume"]
    proc = subprocess.Popen(cmd, cwd=project, env=env, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)
    tail: list[str] = []
    log = (project / "render.log").open("w", encoding="utf-8")   # log đầy đủ — lỗi chỉ hiện 800 ký tự cuối
    for line in proc.stdout:  # type: ignore[union-attr]
        log.write(line)
        tail = (tail + [line])[-20:]
        m = re.search(r"frame (\d+)/(\d+)", line)
        if m and progress:
            progress(int(m.group(1)), int(m.group(2)))
    code = proc.wait()
    log.close()
    if code != 0 or not out.exists():
        raise HFError("Render HyperFrames lỗi (log đầy đủ: hf/render.log):\n" + "".join(tail)[-800:])
    return out


def build(store, vid: int, scenes: list[dict], audio: Path, cues: list[dict], music: Path | None,
          out: Path, rewrite: bool = False) -> Path:
    """Ô ⑨ ở chế độ HyperFrames: viết các đoạn còn thiếu/đã đổi (song song), ghép, render."""
    from . import pipeline

    v = store.get("videos", vid)
    ch = store.get("channels", v["parent"])
    d = store.video_dir(vid)
    hf = d / "hf"
    env = node_env(store)
    skills = skills_dir(store)
    _prep_project(hf, skills)
    _link(audio, hf / "assets" / audio.name)
    if music:
        _link(music, hf / "assets" / "music.mp3")
    by_n = {s["n"]: s for s in scenes}
    for s in scenes:
        if is_image(s) or is_photo(s):
            f = d / (pipeline.scene_file(s["n"]) if is_image(s) else photo_file(s["n"]))
            if not f.exists():
                raise HFError(f"Cảnh {s['n']} đặt dùng {'ảnh' if is_image(s) else 'ảnh thật'} nhưng chưa có {f.name} — "
                              "nạp ở ô ⑦ hoặc đổi sang vẽ bằng code.")
            _link(f, hf / "assets" / f.name)

    segs = split_segments(scenes)
    old = {s["id"]: s for s in (v.get("hf") or {}).get("segments", [])}
    for s in segs:
        s["hash"] = seg_fingerprint(s, by_n)
        prev = old.get(s["id"], {})
        done = (hf / "compositions" / f"{s['id']}.html").exists() and prev.get("hash") == s["hash"]
        s["status"] = "done" if done and not rewrite else "pending"
        s.update({k: prev[k] for k in ("minutes", "turns", "usd") if k in prev and s["status"] == "done"})
    v["hf"] = {"segments": segs, "skills": bool(skills), "workers": workers(store)}
    store.save("videos", v)

    def save_seg(sid, **fields):
        vv = store.get("videos", vid)
        for s in vv["hf"]["segments"]:
            if s["id"] == sid:
                s.update(fields)
        store.save("videos", vv)

    stop: list[str] = []

    def one(i: int):
        seg = segs[i]
        if seg["status"] == "done" or stop:
            return
        work = hf / "work" / seg["id"]
        if work.exists():
            shutil.rmtree(work)
        _prep_project(work, skills)
        for n in seg["scenes"]:
            if is_image(by_n[n]):
                _link(hf / "assets" / pipeline.scene_file(n), work / "assets" / pipeline.scene_file(n))
            elif is_photo(by_n[n]):
                _link(hf / "assets" / photo_file(n), work / "assets" / photo_file(n))
        prev_note = ""
        if i > 0:
            prev_note = (f"\nThe previous segment ends with: \"{by_n[segs[i - 1]['scenes'][-1]]['text'][:160]}\" — "
                         "open with a transition that feels continuous.\n")
        (work / "BRIEF.md").write_text(seg_brief(ch, v.get("title") or v["topic"], seg, by_n, prev_note), encoding="utf-8")
        (work / "index.html").write_text(host_html(seg["end"] - seg["start"] + seg["tail"], [seg], cues, None, None,
                                                   t0=seg["start"]), encoding="utf-8")
        save_seg(seg["id"], status="running", error=None)
        try:
            stats = write_segment(store, work, seg, env)
        except Exception as e:  # noqa: BLE001 — ghi lỗi vào đúng đoạn, đoạn khác vẫn chạy
            save_seg(seg["id"], status="error", error=str(e)[:400])
            if "hạn mức" in str(e):
                stop.append(str(e))
            return
        shutil.copy2(work / "compositions" / f"{seg['id']}.html", hf / "compositions" / f"{seg['id']}.html")
        save_seg(seg["id"], status="done", **stats)

    with ThreadPoolExecutor(max_workers=workers(store)) as pool:
        list(pool.map(one, range(len(segs))))
    bad = [s for s in store.get("videos", vid)["hf"]["segments"] if s["status"] != "done"]
    if bad:
        raise HFError(stop[0] if stop else
                      f"{len(bad)} đoạn chưa vẽ xong ({', '.join(s['id'] for s in bad)}): {bad[0].get('error') or ''}"
                      " — bấm Thử lại, các đoạn đã xong được giữ nguyên.")

    total = segs[-1]["end"] if segs else 0
    (hf / "index.html").write_text(host_html(total, segs, cues, f"assets/{audio.name}",
                                             "assets/music.mp3" if music else None), encoding="utf-8")

    def progress(i, n):
        if i % 150 == 0 or i == n:
            vv = store.get("videos", vid)
            vv["package"]["render"] = f"{i}/{n} khung"
            store.save("videos", vv)

    return render(hf, out, env, progress, total)
