"""Text → scenes, SRT, audio timing, placeholder images, thumbnail compositing,
ffmpeg render and the loose-kit export."""
from __future__ import annotations

import json
import re
import shutil
import subprocess
import textwrap
import zipfile
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

CHARS_PER_SEC = 14.5  # ~150 wpm English narration
FONT_CANDIDATES = [
    "/System/Library/Fonts/Supplemental/Arial Bold.ttf",
    "/System/Library/Fonts/Supplemental/Arial Unicode.ttf",
    "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
]


class MediaError(RuntimeError):
    pass


# ---- text ----------------------------------------------------------------
def sentences(text: str) -> list[str]:
    parts = re.split(r"(?<=[.!?…])\s+(?=[\"'“(A-ZÀ-Ỹ0-9])", text.strip())
    return [p.strip() for p in parts if p.strip()]


OVERFLOW = 1.3          # cảnh được phép dài hơn trần tới 30% nếu cắt sẽ để lại cảnh vụn


def _best_split(durations: list[float], k: int, budget: float, hard_max: float) -> list[int]:
    """Chia dãy câu thành đúng k cảnh sao cho độ dài cân nhất (quy hoạch động).

    Chấm điểm bằng bình phương độ lệch so với ngân sách, phạt nặng cảnh vượt mức co giãn.
    Nhờ chọn TOÀN CỤC nên không còn cảnh 12s đứng cạnh cảnh 2s như cách cắt tham lam.
    """
    n = len(durations)
    pre = [0.0]
    for d in durations:
        pre.append(pre[-1] + d)

    def cost(i: int, j: int) -> float:          # cảnh gồm câu i..j-1
        dur = pre[j] - pre[i]
        return (dur - budget) ** 2 + (1e6 if dur > hard_max else 0)

    INF = float("inf")
    best = [[INF] * (k + 1) for _ in range(n + 1)]
    cut = [[0] * (k + 1) for _ in range(n + 1)]
    best[0][0] = 0.0
    for j in range(1, k + 1):
        for i in range(1, n + 1):
            for m in range(j - 1, i):
                if best[m][j - 1] == INF:
                    continue
                c = best[m][j - 1] + cost(m, i)
                if c < best[i][j]:
                    best[i][j], cut[i][j] = c, m
    bounds, i = [n], n
    for j in range(k, 0, -1):
        i = cut[i][j]
        bounds.append(i)
    return sorted(bounds)


def split_scenes(paragraphs: list[str], pace_s: float = 10.0, min_s: float | None = None) -> list[dict]:
    """Cắt kịch bản thành cảnh, nhắm khoảng [min_s, pace_s] giây nhưng CO GIÃN.

    Mỗi đoạn kịch bản được chia thành k cảnh (k = độ dài đoạn ÷ mức giữa khoảng), rồi chọn
    cách cắt CÂN NHẤT trong mọi cách cắt ở ranh giới câu. Vì vậy độ dài lệch nhau tự nhiên
    (7,4s · 9,1s · 11,8s…) chứ không đều như máy, và không có cảnh dài đứng cạnh cảnh vụn.
    Cảnh được phép dài tới pace_s × 1,3; câu đơn dài hơn thế thành cảnh riêng và bị tô VÀNG.
    """
    pace_s = max(1.0, pace_s)
    min_s = pace_s * 0.8 if min_s is None else min(min_s, pace_s)
    target, hard_max = (min_s + pace_s) / 2, pace_s * OVERFLOW
    scenes: list[dict] = []
    for pi, para in enumerate(paragraphs):
        ss = sentences(para)
        if not ss:
            continue
        durs = [est_seconds(x) for x in ss]
        total = sum(durs)
        k = max(1, min(len(ss), round(total / target)))
        while k < len(ss) and total / k > hard_max:      # đoạn dài quá thì tăng số cảnh
            k += 1
        bounds = _best_split(durs, k, total / k, hard_max)
        for a, b in zip(bounds, bounds[1:]):
            scenes.append({"text": " ".join(ss[a:b]), "para": pi})

    # cảnh vụn: gộp vào cảnh trước, không được thì gộp vào cảnh sau
    merged: list[dict] = []
    for sc in scenes:
        prev = merged[-1] if merged else None
        if (prev and est_seconds(sc["text"]) < min_s
                and est_seconds(prev["text"] + " " + sc["text"]) <= hard_max):
            prev["text"] += " " + sc["text"]
        else:
            merged.append(sc)
    for i in range(len(merged) - 1):
        if (est_seconds(merged[i]["text"]) < min_s * 0.6
                and est_seconds(merged[i]["text"] + " " + merged[i + 1]["text"]) <= hard_max):
            merged[i + 1]["text"] = merged[i]["text"] + " " + merged[i + 1]["text"]
            merged[i] = None
    merged = [m for m in merged if m]

    for i, sc in enumerate(merged):
        sc["n"] = i + 1
        sc["est_s"] = round(est_seconds(sc["text"]), 1)
        sc["too_long"] = sc["est_s"] > hard_max * 1.05
        sc["too_short"] = sc["est_s"] < min_s * 0.6
    return merged


def scenes_in(scenes: list[dict], para_index: int) -> list[dict]:
    return [s for s in scenes if s["para"] == para_index]


def est_seconds(text: str) -> float:
    return len(re.sub(r"\s+", " ", text)) / CHARS_PER_SEC


def split_scene_text(text: str) -> tuple[str, str]:
    """Tách đôi tại điểm ngắt tự nhiên gần giữa nhất."""
    ss = sentences(text)
    if len(ss) >= 2:
        mid = min(range(1, len(ss)), key=lambda k: abs(len(" ".join(ss[:k])) - len(text) / 2))
        return " ".join(ss[:mid]), " ".join(ss[mid:])
    cuts = [m.end() for m in re.finditer(r"[,;:]\s", text)] or [len(text) // 2]
    c = min(cuts, key=lambda k: abs(k - len(text) / 2))
    return text[:c].strip(), text[c:].strip()


def ai_voice_stats(text: str, minutes: float) -> dict:
    """Phần đếm được bằng code của 5 luật chống 'mùi AI'."""
    fillers = re.findall(r"\b(honestly|actually|kind of|sort of|you know|i mean|basically|literally|so here's|look,|"
                         r"thật ra|kiểu như|nói thật|nói chung|thực ra)\b", text, re.I)
    n_words = max(1, len(re.findall(r"\w+", text)))
    dashes = text.count("—")
    return {
        "words": n_words,
        "filler_per_100": round(len(fillers) * 100 / n_words, 1),
        "dash_per_min": round(dashes / max(minutes, 0.1), 2),
        "filler_ok": 4 <= len(fillers) * 100 / n_words <= 6,
        "dash_ok": dashes / max(minutes, 0.1) <= 2,
    }


# ---- SRT -----------------------------------------------------------------
def _ts(t: str) -> float:
    h, m, rest = t.strip().replace(",", ".").split(":")
    return int(h) * 3600 + int(m) * 60 + float(rest)


def parse_srt(text: str) -> list[dict]:
    cues = []
    for block in re.split(r"\n\s*\n", text.replace("\r", "").strip()):
        lines = block.strip().split("\n")
        idx = next((i for i, l in enumerate(lines) if "-->" in l), None)
        if idx is None:
            continue
        a, b = lines[idx].split("-->")
        cues.append({"start": _ts(a), "end": _ts(b.split()[0]), "text": " ".join(lines[idx + 1:]).strip()})
    return cues


def fmt_ts(s: float) -> str:
    ms = int(round(s * 1000))
    h, ms = divmod(ms, 3_600_000)
    m, ms = divmod(ms, 60_000)
    sec, ms = divmod(ms, 1000)
    return f"{h:02d}:{m:02d}:{sec:02d},{ms:03d}"


def write_srt(cues: list[dict]) -> str:
    return "\n".join(f"{i + 1}\n{fmt_ts(c['start'])} --> {fmt_ts(c['end'])}\n{c['text']}\n" for i, c in enumerate(cues))


def estimate_srt(text_units: list[str], total_s: float) -> list[dict]:
    """Ước lượng mốc theo SỐ CHỮ CÁI (không theo số từ) — đường 'nhẩm'."""
    lens = [max(1, len(u)) for u in text_units]
    tot = sum(lens)
    t, out = 0.0, []
    for u, l in zip(text_units, lens):
        d = total_s * l / tot
        out.append({"start": t, "end": t + d, "text": u})
        t += d
    return out


def _norm(s: str) -> str:
    return re.sub(r"[^\w]", "", s.lower())


def align_scenes(scenes: list[dict], cues: list[dict] | None, audio_s: float) -> tuple[list[dict], str]:
    """Gán start/end cho từng cảnh. Có .srt → khớp theo VỊ TRÍ KÝ TỰ của cả bài ('do'),
    không có → chia theo số chữ ('nham'). Trả về (scenes, mode)."""
    script_norm = [_norm(s["text"]) for s in scenes]
    total_chars = sum(len(x) for x in script_norm) or 1
    mode = "nham"
    if cues:
        cue_norm = [_norm(c["text"]) for c in cues]
        cue_total = sum(len(x) for x in cue_norm) or 1
        ratio = cue_total / total_chars
        if 0.8 <= ratio <= 1.25:  # lệch tổng ≤20% (+ dung sai) → dùng mốc thật
            mode = "do"
            bounds, acc = [], 0
            for c, n in zip(cues, cue_norm):
                bounds.append((acc, acc + len(n), c["start"], c["end"]))
                acc += len(n)

            def time_at(pos_script: int) -> float:
                pos = pos_script * ratio
                for a, b, s, e in bounds:
                    if pos <= b:
                        return s + (e - s) * ((pos - a) / max(1, b - a))
                return bounds[-1][3]

            pos = 0
            for sc, n in zip(scenes, script_norm):
                sc["start"] = round(time_at(pos), 3)
                pos += len(n)
                sc["end"] = round(time_at(pos), 3)
    if mode == "nham":
        t = 0.0
        for sc, n in zip(scenes, script_norm):
            d = audio_s * len(n) / total_chars
            sc["start"], sc["end"] = round(t, 3), round(t + d, 3)
            t += d
    # liền mạch: cảnh sau bắt đầu đúng lúc cảnh trước kết thúc; cảnh cuối kéo tới hết giọng
    for a, b in zip(scenes, scenes[1:]):
        a["end"] = b["start"]
    if scenes:
        scenes[0]["start"] = 0.0
        scenes[-1]["end"] = max(scenes[-1]["end"], audio_s)
    return scenes, mode


# ---- audio ----------------------------------------------------------------
def need(tool: str) -> str:
    p = shutil.which(tool)
    if not p:
        raise MediaError(f"Chưa cài {tool} — cài bằng: brew install ffmpeg")
    return p


def audio_duration(path: Path) -> float:
    out = subprocess.run([need("ffprobe"), "-v", "error", "-show_entries", "format=duration", "-of", "json", str(path)],
                         capture_output=True, text=True)
    if out.returncode:
        raise MediaError(f"Không đọc được file âm thanh: {out.stderr[-200:]}")
    return float(json.loads(out.stdout)["format"]["duration"])


def demo_tts(text: str, out_mp3: Path, voice: str | None = None) -> Path:
    """Giọng máy của macOS (lệnh `say`) — chỉ để xem thử hình trước khi có giọng thật."""
    aiff = out_mp3.with_suffix(".aiff")
    say = shutil.which("say")
    if say:
        txt = out_mp3.with_suffix(".txt")
        txt.write_text(text, encoding="utf-8")
        subprocess.run([say, *(["-v", voice] if voice else []), "-o", str(aiff), "-f", str(txt)], check=True)
        src = ["-i", str(aiff)]
    else:  # không có `say`: tạo khoảng lặng đúng độ dài ước lượng
        src = ["-f", "lavfi", "-t", str(max(1.0, est_seconds(text))), "-i", "anullsrc=r=44100:cl=mono"]
    subprocess.run([need("ffmpeg"), "-y", "-loglevel", "error", *src, "-codec:a", "libmp3lame", "-q:a", "4", str(out_mp3)],
                   check=True)
    aiff.unlink(missing_ok=True)
    return out_mp3


# ---- images ---------------------------------------------------------------
def font(size: int, path: str | None = None) -> ImageFont.FreeTypeFont:
    for p in ([path] if path else []) + FONT_CANDIDATES:
        if p and Path(p).exists():
            return ImageFont.truetype(p, size)
    return ImageFont.load_default(size)


def placeholder_image(path: Path, title: str, body: str, size=(1920, 1080), color="#1f2a44") -> Path:
    img = Image.new("RGB", size, color)
    d = ImageDraw.Draw(img)
    w, h = size
    d.rectangle([40, 40, w - 40, h - 40], outline="#e8b423", width=6)
    d.text((80, 80), title, font=font(h // 12), fill="#e8b423")
    d.multiline_text((80, 80 + h // 8), textwrap.fill(body, width=55), font=font(h // 26), fill="#f2f2f2", spacing=10)
    img.save(path)
    return path


def thumb_placeholder(path: Path, note: str, size=(1280, 720)) -> Path:
    """Nền tối trơn + một dòng ghi chú nhỏ ở đáy — chữ tiêu đề đè lên không bị lẫn."""
    img = Image.new("RGB", size, "#1b2433")
    d = ImageDraw.Draw(img)
    f = font(size[1] // 36)
    d.text((size[0] // 40, size[1] - size[1] // 14), textwrap.shorten(note, 110), font=f, fill="#8a96a8")
    img.save(path)
    return path


def compose_thumbnail(out: Path, text: str, background: Path | None, brand: dict | None = None, size=(1280, 720)) -> Path:
    brand = brand or {}
    fill = brand.get("text_color") or "#E8B423"
    stroke = brand.get("stroke_color") or "#000000"
    if background and Path(background).exists():
        img = Image.open(background).convert("RGB")
        img = img.resize(size) if img.size != size else img
    else:
        img = Image.new("RGB", size, "#101820")
    d = ImageDraw.Draw(img)
    words = text.upper().split()
    lines = textwrap.wrap(" ".join(words), width=max(8, len(" ".join(words)) // 2 + 1)) or [""]
    fsize = size[1] // (4 if len(lines) == 1 else 5)
    f = font(fsize, brand.get("font_path"))
    y = size[1] // 12
    for line in lines[:3]:
        while d.textlength(line, font=f) > size[0] * 0.9 and fsize > 24:
            fsize -= 4
            f = font(fsize, brand.get("font_path"))
        d.text((size[0] // 20, y), line, font=f, fill=fill, stroke_width=max(4, fsize // 12), stroke_fill=stroke)
        y += int(fsize * 1.1)
    img.save(out, quality=92)
    return out


# ---- render ----------------------------------------------------------------
# ---- chuyển động máy: như người dựng, không phải một kiểu zoom lặp mãi ------------------
MOTIONS = ("push_in", "pull_out", "pan_right", "pan_left", "tilt_up")
# góc máy → kiểu chuyển động hợp: cận thì đẩy vào, toàn cảnh thì lia
SHOT_MOTIONS = {"close": ("push_in", "pull_out"), "detail": ("push_in",), "medium": ("push_in", "pull_out", "pan_right"),
                "wide": ("pan_right", "pan_left", "tilt_up"), "top-down": ("pan_left", "pan_right"),
                "over-shoulder": ("pull_out", "pan_left")}


def motion_plan(scenes: list[dict]) -> list[str]:
    """Kiểu chuyển động từng cảnh: theo góc máy, xoay vòng, hai cảnh liền nhau không trùng kiểu.
    Tất định theo số cảnh — dựng lại ra đúng như cũ."""
    out: list[str] = []
    for sc in scenes:
        opts = [m for m in SHOT_MOTIONS.get(sc.get("shot") or "", MOTIONS) if not out or m != out[-1]]
        if not opts:
            opts = [m for m in MOTIONS if m != out[-1]]
        out.append(opts[sc.get("n", len(out)) % len(opts)])
    return out


def _zoompan(motion: str, frames: int, amt: float, w: int, h: int, fps: int) -> str:
    t = f"(on/{max(1, frames - 1)})"
    ease = f"(0.5-0.5*cos(PI*{t}))"          # vào nhẹ, ra nhẹ — không giật như tuyến tính
    cx, cy = "iw/2-(iw/zoom/2)", "ih/2-(ih/zoom/2)"
    z, x, y = f"{1 + amt}", cx, cy
    if motion == "push_in":
        z = f"1+{amt}*{ease}"
    elif motion == "pull_out":
        z = f"{1 + amt}-{amt}*{ease}"
    elif motion == "pan_right":
        x = f"(iw-iw/zoom)*{ease}"
    elif motion == "pan_left":
        x = f"(iw-iw/zoom)*(1-{ease})"
    elif motion == "tilt_up":
        y = f"(ih-ih/zoom)*(1-{ease})"
    return f"zoompan=z='{z}':x='{x}':y='{y}':d={frames}:s={w}x{h}:fps={fps}"


def render_video(scenes: list[dict], images: dict[int, Path], audio: Path, srt: Path | None, out: Path,
                 music: Path | None = None, size=(1920, 1080), fps: int = 30, work: Path | None = None,
                 progress=None) -> Path:
    """Ảnh tĩnh + chuyển động máy theo `motion` từng cảnh (đẩy/kéo/lia, có easing), đúng mốc từng cảnh,
    ghép giọng (+ nhạc −24 dB), phụ đề mềm."""
    ffmpeg = need("ffmpeg")
    work = work or out.parent / "_render"
    work.mkdir(parents=True, exist_ok=True)
    w, h = size
    clips = []
    for i, sc in enumerate(scenes):
        img = images.get(sc["n"])
        if not img:
            continue
        dur = max(0.2, sc["end"] - sc["start"])
        frames = max(1, int(round(dur * fps)))
        clip = work / f"c{sc['n']:04d}.mp4"
        motion = sc.get("motion") or ("push_in" if sc["n"] % 2 else "pull_out")
        amt = (0.07, 0.10, 0.13)[sc["n"] % 3]      # biên độ đổi nhẹ giữa các cảnh
        vf = (f"scale={w * 2}:{h * 2}:force_original_aspect_ratio=increase,crop={w * 2}:{h * 2},"
              + _zoompan(motion, frames, amt, w, h, fps) + ",format=yuv420p")
        subprocess.run([ffmpeg, "-y", "-loglevel", "error", "-loop", "1", "-i", str(img), "-frames:v", str(frames),
                        "-vf", vf, "-c:v", "libx264", "-preset", "veryfast", "-crf", "22", str(clip)], check=True)
        clips.append(clip)
        if progress:
            progress(i + 1, len(scenes))
    if not clips:
        raise MediaError("Chưa có ảnh cảnh nào để dựng.")
    lst = work / "list.txt"
    lst.write_text("".join(f"file '{c.name}'\n" for c in clips))
    silent = work / "video.mp4"
    subprocess.run([ffmpeg, "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", str(lst), "-c", "copy",
                    str(silent)], check=True, cwd=work)
    cmd = [ffmpeg, "-y", "-loglevel", "error", "-i", str(silent), "-i", str(audio)]
    maps = ["-map", "0:v"]
    if music:
        cmd += ["-stream_loop", "-1", "-i", str(music)]
        filt = "[2:a]volume=-24dB[m];[1:a][m]amix=inputs=2:duration=first:dropout_transition=0[a]"
        cmd += ["-filter_complex", filt]
        maps += ["-map", "[a]"]
    else:
        maps += ["-map", "1:a"]
    if srt:
        cmd += ["-i", str(srt)]
        maps += ["-map", f"{3 if music else 2}:s", "-c:s", "mov_text", "-metadata:s:s:0", "language=eng"]
    cmd += maps + ["-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-shortest", str(out)]
    subprocess.run(cmd, check=True)
    shutil.rmtree(work, ignore_errors=True)
    return out


def export_kit(zip_path: Path, files: dict[str, Path], extra: dict[str, str]) -> Path:
    """Bộ nguyên liệu rời: ảnh theo thứ tự, giọng, srt, timeline, metadata, thumbnail."""
    with zipfile.ZipFile(zip_path, "w", zipfile.ZIP_DEFLATED) as z:
        for arc, p in files.items():
            if p and Path(p).exists():
                z.write(p, arc)
        for arc, text in extra.items():
            z.writestr(arc, text)
    return zip_path
