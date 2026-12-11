"""ElevenLabs (tuỳ chọn): đọc kịch bản thành giọng + mốc thời gian thật.

Dùng endpoint with-timestamps: trả audio (base64) + mốc từng ký tự → dựng .srt theo câu.
Bài dài được cắt thành khúc ≤ MAX_CHARS đúng ranh giới đoạn, đọc từng khúc rồi ghép."""
from __future__ import annotations

import base64
import re
import subprocess
from pathlib import Path

import httpx

from . import media

API = "https://api.elevenlabs.io/v1/text-to-speech/{voice}/with-timestamps"
MAX_CHARS = 4500
MODEL = "eleven_multilingual_v2"

# ---- Gemini TTS (cùng key với vẽ ảnh) ----
GEMINI_API = "https://generativelanguage.googleapis.com/v1beta/interactions"
GEMINI_MODELS = {"gemini-3.8-flash-tts": ("Flash TTS — ngữ điệu tốt nhất", 9.0),
                 "gemini-3.8-flash-lite-tts": ("Flash-Lite TTS — rẻ hơn", 6.0)}
VOICES = ["Charon", "Kore", "Puck", "Zephyr", "Fenrir", "Leda", "Orus", "Aoede", "Callirrhoe", "Autonoe",
          "Enceladus", "Iapetus", "Umbriel", "Algieba", "Despina", "Erinome", "Algenib", "Rasalgethi",
          "Laomedeia", "Achernar", "Alnilam", "Schedar", "Gacrux", "Pulcherrima", "Achird",
          "Zubenelgenubi", "Vindemiatrix", "Sadachbia", "Sadaltager", "Sulafat"]
GEMINI_MAX_CHARS = 2500

# ---- Edge TTS (giọng neural của Microsoft, miễn phí, không cần key) ----
EDGE_VOICES = ["en-US-AndrewMultilingualNeural", "en-US-AvaMultilingualNeural", "en-US-BrianNeural",
               "en-US-EmmaNeural", "en-US-AriaNeural", "en-US-GuyNeural", "en-US-JennyNeural",
               "en-GB-RyanNeural", "en-GB-SoniaNeural", "vi-VN-NamMinhNeural", "vi-VN-HoaiMyNeural"]
EDGE_DEFAULT = "en-US-AndrewMultilingualNeural"
DEFAULT_VOICE = "Charon"
DEFAULT_STYLE = ("warm documentary narrator, conversational and unhurried; vary the pace, lean in on the "
                 "surprising numbers, and take a short beat before each twist")


class TTSError(RuntimeError):
    pass


def chunk_paragraphs(paragraphs: list[str], limit: int | None = None) -> list[str]:
    limit = limit or MAX_CHARS
    chunks, cur = [], ""
    for p in paragraphs:
        if len(p) > limit:
            raise TTSError(f"Một đoạn dài {len(p)} ký tự vượt trần {limit} — tách đoạn đó ở cổng Kịch bản rồi chạy lại.")
        if cur and len(cur) + 2 + len(p) > limit:
            chunks.append(cur)
            cur = p
        else:
            cur = f"{cur}\n\n{p}" if cur else p
    if cur:
        chunks.append(cur)
    return chunks


def assign_lines(chunks: list[str], lines: list[dict]) -> list[list[dict]]:
    """Chia các câu của bản đọc vào từng khúc THEO THỨ TỰ, mỗi câu đúng một khúc.

    Không dò chuỗi con trong cả khúc: câu ngắn ("June 8th, 1867.") lặp lại ở đoạn sau
    sẽ bị nhét vào hai khúc và TTS đọc hai lần (lỗi thật ở video 2)."""
    out: list[list[dict]] = [[] for _ in chunks]
    k, pos = 0, 0
    for l in lines:
        t = (l.get("text") or "").strip()
        if not t:
            continue
        while k < len(chunks):
            i = chunks[k].find(t, pos)
            if i >= 0:
                out[k].append(l)
                pos = i + len(t)
                break
            k, pos = k + 1, 0
    return out


def sentence_cues(text: str, chars: list[str], starts: list[float], ends: list[float], offset: float) -> list[dict]:
    """Ghép mốc ký tự thành cue theo câu."""
    joined = "".join(chars)
    cues, pos = [], 0
    for sent in media.sentences(text.replace("\n\n", " ")):
        i = joined.find(sent[:20], pos)
        if i < 0:
            continue
        j = min(len(chars) - 1, i + len(sent) - 1)
        cues.append({"start": round(starts[i] + offset, 3), "end": round(ends[j] + offset, 3), "text": sent})
        pos = j + 1
    return cues


def synthesize(paragraphs: list[str], api_key: str, voice_id: str, out_mp3: Path,
               client: httpx.Client | None = None) -> tuple[Path, list[dict]]:
    if not api_key or not voice_id:
        raise TTSError("Chưa có ElevenLabs API key / voice ID — thêm ở Cài đặt.")
    http = client or httpx.Client(timeout=300)
    parts, cues, offset = [], [], 0.0
    for k, chunk in enumerate(chunk_paragraphs(paragraphs)):
        r = http.post(API.format(voice=voice_id), params={"output_format": "mp3_44100_128"},
                      headers={"xi-api-key": api_key}, json={"text": chunk, "model_id": MODEL})
        if r.status_code == 401:
            raise TTSError("ElevenLabs từ chối key (401).")
        if r.status_code >= 400:
            raise TTSError(f"ElevenLabs lỗi {r.status_code}: {r.text[:200]}")
        data = r.json()
        part = out_mp3.with_name(f"_tts{k}.mp3")
        part.write_bytes(base64.b64decode(data["audio_base64"]))
        al = data.get("alignment") or data.get("normalized_alignment") or {}
        cues += sentence_cues(chunk, al.get("characters", []), al.get("character_start_times_seconds", []),
                              al.get("character_end_times_seconds", []), offset)
        offset += media.audio_duration(part)
        parts.append(part)
    if len(parts) == 1:
        parts[0].replace(out_mp3)
    else:
        lst = out_mp3.with_name("_tts.txt")
        lst.write_text("".join(f"file '{p.name}'\n" for p in parts))
        subprocess.run([media.need("ffmpeg"), "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", lst.name,
                        "-c", "copy", out_mp3.name], check=True, cwd=out_mp3.parent)
        lst.unlink()
        for p in parts:
            p.unlink(missing_ok=True)
    return out_mp3, cues


# ---- Gemini TTS ----------------------------------------------------------
def gemini_style(ch: dict, extra: str = "") -> str:
    """Ghép chỉ dẫn ngữ điệu từ giọng kể đã rút ở hồ sơ kênh."""
    v = (ch.get("profile", {}) or {}).get("voice") or {}
    bits = [extra.strip() or DEFAULT_STYLE]
    for k in ("opening_style", "sentence_length", "address_form", "transitions"):
        if v.get(k):
            bits.append(str(v[k]))
    return "; ".join(bits)[:600]


GEMINI_VND_PER_MIN = 450   # đo thật: ~32 token audio/giây


def gemini_quote(paragraphs: list[str]) -> int:
    """Báo giá trước (đồng) theo độ dài ước của lời đọc."""
    return int(media.est_seconds(" ".join(paragraphs)) / 60 * GEMINI_VND_PER_MIN) + 1


def gemini_speak(paragraphs: list[str], api_key: str, out_mp3: Path, voice: str = DEFAULT_VOICE,
                 style: str = DEFAULT_STYLE, model: str = "gemini-3.8-flash-tts",
                 client: httpx.Client | None = None, limit: int | None = None,
                 lines: list[dict] | None = None) -> tuple[Path, list[dict], int]:
    """Đọc kịch bản bằng Gemini TTS. Trả (file mp3, cue phụ đề, số token audio).

    Đọc theo ĐOẠN chứ không theo cảnh: đọc từng cảnh thì mỗi cảnh giọng reset về trung tính,
    nghe như đọc danh sách. Mốc thời gian đo thật ở từng đoạn, trong đoạn thì chia theo số ký tự.
    """
    if not api_key:
        raise TTSError("Chưa có key Gemini — thêm ở Cài đặt hoặc KEYAI trong app/.env.")
    http = client or httpx.Client(timeout=600)
    parts, cues, offset, tokens = [], [], 0.0, 0
    chunks = chunk_paragraphs(paragraphs, limit or GEMINI_MAX_CHARS)
    per_chunk = assign_lines(chunks, lines or [])
    for k, chunk in enumerate(chunks):
        # có bản đọc → chỉ đạo TỪNG CÂU; không có → một chỉ đạo chung cho cả đoạn
        picked = per_chunk[k]
        content = ([{"type": "text", "text": l["text"],
                     "annotations": [{"type": "speech_metadata", "style": (l.get("style") or style)[:200]}]}
                    for l in picked]
                   if picked else
                   [{"type": "text", "text": chunk, "annotations": [{"type": "speech_metadata", "style": style}]}])
        body = {"model": model,
                "input": [{"type": "user_input", "content": content}],
                "response_format": {"type": "audio", "mime_type": "audio/wav", "sample_rate": 24000},
                "generation_config": {"speech_config": [{"voice": voice}]}}
        r = http.post(GEMINI_API, headers={"x-goog-api-key": api_key, "Content-Type": "application/json"}, json=body)
        if r.status_code == 429:
            raise TTSError("Hết hạn mức Gemini (429) — chờ ít phút hoặc nạp thêm credit.")
        if r.status_code >= 400:
            raise TTSError(f"Gemini TTS lỗi {r.status_code}: {r.text[:300]}")
        data = r.json()
        blob = _gemini_audio(data)
        if not blob:
            raise TTSError(f"Gemini TTS không trả audio: {str(data)[:250]}")
        u = data.get("usage") or {}
        tokens += int(u.get("total_output_tokens") or u.get("total_tokens") or 0)
        wav = out_mp3.with_name(f"_tts{k}.wav")
        wav.write_bytes(base64.b64decode(blob))
        dur = media.audio_duration(wav)
        cues += estimate_cues(chunk, dur, offset)
        offset += dur
        parts.append(wav)
    _join(parts, out_mp3)
    return out_mp3, cues, tokens


def _gemini_audio(data: dict) -> str | None:
    """Audio nằm ở steps[].content[] (kiểu audio); bản tài liệu ghi interaction.output_audio."""
    for step in data.get("steps") or []:
        for c in step.get("content") or []:
            if c.get("type") == "audio" and c.get("data"):
                return c["data"]
    return ((data.get("interaction") or {}).get("output_audio") or {}).get("data")


def estimate_cues(text: str, duration: float, offset: float) -> list[dict]:
    """Chia một đoạn đã đo độ dài thành cue theo câu, tỉ lệ theo số ký tự."""
    out = []
    for c in media.estimate_srt(media.sentences(text.replace("\n\n", " ")), duration):
        out.append({"start": round(c["start"] + offset, 3), "end": round(c["end"] + offset, 3), "text": c["text"]})
    return out


def _join(parts: list[Path], out_mp3: Path) -> None:
    if len(parts) == 1:
        subprocess.run([media.need("ffmpeg"), "-y", "-loglevel", "error", "-i", str(parts[0]),
                        "-codec:a", "libmp3lame", "-q:a", "3", str(out_mp3)], check=True)
    else:
        lst = out_mp3.with_name("_tts.txt")
        lst.write_text("".join(f"file '{p.name}'\n" for p in parts))
        subprocess.run([media.need("ffmpeg"), "-y", "-loglevel", "error", "-f", "concat", "-safe", "0",
                        "-i", lst.name, "-codec:a", "libmp3lame", "-q:a", "3", out_mp3.name],
                       check=True, cwd=out_mp3.parent)
        lst.unlink()
    for p in parts:
        p.unlink(missing_ok=True)


# ---- Edge TTS ------------------------------------------------------------
def edge_speak(paragraphs: list[str], out_mp3: Path, voice: str = EDGE_DEFAULT,
               rate: str = "+0%", pitch: str = "+0Hz") -> tuple[Path, list[dict]]:
    """Đọc bằng giọng neural của Microsoft Edge — miễn phí, không cần key.

    Lấy luôn mốc từng TỪ (WordBoundary) nên phụ đề và mốc ảnh ↔ giọng là ĐO THẬT,
    không phải nhẩm. Đọc cả bài một lần để giọng liền mạch.
    """
    import asyncio

    import edge_tts

    text = "\n\n".join(p.strip() for p in paragraphs if p.strip())

    async def run() -> tuple[bytes, list[dict], list[dict]]:
        audio, words, sents = b"", [], []
        comm = edge_tts.Communicate(text, voice, rate=rate, pitch=pitch)
        async for chunk in comm.stream():
            if chunk["type"] == "audio":
                audio += chunk["data"]
            elif chunk["type"] in ("WordBoundary", "SentenceBoundary"):
                item = {"t": chunk["offset"] / 1e7, "d": chunk["duration"] / 1e7, "w": chunk.get("text", "")}
                (sents if chunk["type"] == "SentenceBoundary" else words).append(item)
        return audio, words, sents

    try:
        audio, words, sents = asyncio.run(run())
    except Exception as e:  # noqa: BLE001 — gói dùng endpoint ngoài, lỗi mạng hay đổi giao thức đều rơi vào đây
        raise TTSError(f"Edge TTS lỗi: {type(e).__name__}: {e}") from e
    if not audio:
        raise TTSError("Edge TTS không trả audio — kiểm tra mạng rồi thử lại.")
    out_mp3.write_bytes(audio)
    # bản edge-tts mới trả thẳng mốc từng CÂU; bản cũ chỉ có mốc từng TỪ
    cues = ([{"start": round(x["t"], 3), "end": round(x["t"] + x["d"], 3), "text": x["w"]} for x in sents]
            if sents else cues_from_words(text, words))
    for a, b in zip(cues, cues[1:]):
        a["end"] = max(a["end"], b["start"])
    return out_mp3, cues


def cues_from_words(text: str, words: list[dict]) -> list[dict]:
    """Ghép mốc từng từ thành cue theo câu."""
    if not words:
        return []
    cues, i = [], 0
    for sent in media.sentences(text.replace("\n\n", " ")):
        n = len(re.findall(r"[\w'’-]+", sent))
        if n == 0 or i >= len(words):
            continue
        take = words[i:i + n]
        cues.append({"start": round(take[0]["t"], 3), "end": round(take[-1]["t"] + take[-1]["d"], 3), "text": sent})
        i += n
    for a, b in zip(cues, cues[1:]):   # nối liền, không hở
        a["end"] = max(a["end"], b["start"])
    return cues
