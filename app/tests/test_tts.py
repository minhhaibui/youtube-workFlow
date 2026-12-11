import base64
import json
import shutil
import subprocess

import httpx
import pytest

from ytstudio import media, tts


def test_chunking_respects_paragraphs():
    paras = ["a" * 3000, "b" * 2000, "c" * 1000]
    assert [len(c) for c in tts.chunk_paragraphs(paras)] == [3000, 3002]
    with pytest.raises(tts.TTSError):
        tts.chunk_paragraphs(["x" * 5000])


@pytest.mark.skipif(not shutil.which("ffmpeg"), reason="ffmpeg missing")
def test_synthesize_two_chunks_offsets_cues(tmp_path, monkeypatch):
    monkeypatch.setattr(tts, "MAX_CHARS", 60)
    silence = tmp_path / "s.mp3"
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "lavfi", "-t", "2", "-i", "anullsrc=r=44100:cl=mono",
                    "-codec:a", "libmp3lame", str(silence)], check=True)
    audio = base64.b64encode(silence.read_bytes()).decode()

    def handler(req: httpx.Request):
        assert req.headers["xi-api-key"] == "EL"
        text = json.loads(req.content)["text"]
        n = len(text)
        return httpx.Response(200, json={"audio_base64": audio, "alignment": {
            "characters": list(text), "character_start_times_seconds": [2 * i / n for i in range(n)],
            "character_end_times_seconds": [2 * (i + 1) / n for i in range(n)]}})

    paras = ["First sentence here. Second one too.", "Third paragraph starts. And ends here."]
    out, cues = tts.synthesize(paras, "EL", "voice1", tmp_path / "voice.mp3",
                               httpx.Client(transport=httpx.MockTransport(handler)))
    assert abs(media.audio_duration(out) - 4.0) < 0.3
    assert len(cues) == 4 and cues[0]["start"] == 0
    assert cues[2]["start"] >= 1.9  # khúc 2 được cộng độ dài khúc 1


# ---- Gemini TTS -----------------------------------------------------------
def gemini_handler(calls, wav_bytes):
    import base64 as b64

    def handler(req: httpx.Request):
        body = json.loads(req.content)
        calls.append(body)
        return httpx.Response(200, json={
            "steps": [{"type": "model_output",
                       "content": [{"type": "audio", "mime_type": "audio/wav",
                                    "data": b64.b64encode(wav_bytes).decode()}]}],
            "usage": {"total_output_tokens": 500}})
    return httpx.Client(transport=httpx.MockTransport(handler))


@pytest.mark.skipif(not shutil.which("ffmpeg"), reason="ffmpeg missing")
def test_gemini_tts_style_chunks_and_cues(tmp_path, monkeypatch):
    wav = tmp_path / "s.wav"
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "lavfi", "-t", "2",
                    "-i", "anullsrc=r=24000:cl=mono", str(wav)], check=True)
    calls = []
    paras = ["First sentence here. Second one too.", "Third paragraph starts. And ends here."]
    out, cues, tokens = tts.gemini_speak(paras, "K", tmp_path / "voice.mp3", voice="Kore",
                                         style="warm narrator", client=gemini_handler(calls, wav.read_bytes()),
                                         limit=60)
    assert len(calls) == 2 and tokens == 1000
    b = calls[0]
    assert b["model"] == "gemini-3.8-flash-tts"
    assert b["generation_config"]["speech_config"] == [{"voice": "Kore"}]
    assert b["input"][0]["content"][0]["annotations"][0]["style"] == "warm narrator"
    assert b["response_format"]["mime_type"] == "audio/wav"
    assert abs(media.audio_duration(out) - 4.0) < 0.3
    assert len(cues) == 4 and cues[0]["start"] == 0 and cues[2]["start"] >= 1.9


def test_style_built_from_channel_voice():
    ch = {"profile": {"voice": {"opening_style": "mở bằng câu hỏi giật", "address_form": "you/we"}}}
    st = tts.gemini_style(ch)
    assert "documentary" in st and "câu hỏi giật" in st and "you/we" in st
    assert tts.gemini_style(ch, "whispered urgently").startswith("whispered urgently")


def test_edge_cues_from_sentence_or_word_boundaries():
    """Bản edge-tts mới trả mốc từng câu; bản cũ chỉ có mốc từng từ — cả hai phải ra cue đúng."""
    text = "One two three. Four five."
    words = [{"t": 0.0, "d": 0.4, "w": "One"}, {"t": 0.4, "d": 0.3, "w": "two"}, {"t": 0.7, "d": 0.5, "w": "three"},
             {"t": 1.3, "d": 0.4, "w": "Four"}, {"t": 1.7, "d": 0.6, "w": "five"}]
    cues = tts.cues_from_words(text, words)
    assert [c["text"] for c in cues] == ["One two three.", "Four five."]
    assert cues[0]["start"] == 0.0 and cues[1]["end"] == 2.3
    assert cues[0]["end"] == cues[1]["start"]      # nối liền, không hở


def test_edge_errors_are_wrapped(monkeypatch):
    import sys
    import types as t

    fake = t.ModuleType("edge_tts")

    class Boom:
        def __init__(self, *a, **k): pass
        def stream(self): raise OSError("mạng hỏng")

    fake.Communicate = Boom
    monkeypatch.setitem(sys.modules, "edge_tts", fake)
    with pytest.raises(tts.TTSError, match="Edge TTS lỗi"):
        tts.edge_speak(["xin chào"], __import__("pathlib").Path("/tmp/x.mp3"))


def test_gemini_gets_per_line_style_when_delivery_exists(tmp_path):
    """Có bản đọc Claude soạn → mỗi câu gửi kèm chỉ đạo riêng; không có → một chỉ đạo chung."""
    wav = tmp_path / "s.wav"
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "lavfi", "-t", "1",
                    "-i", "anullsrc=r=24000:cl=mono", str(wav)], check=True)
    calls = []
    lines = [{"text": "One two three.", "style": "lean in, slower"},
             {"text": "Four five.", "style": "pick up speed"}]
    tts.gemini_speak(["One two three. Four five."], "K", tmp_path / "v.mp3",
                     client=gemini_handler(calls, wav.read_bytes()), lines=lines)
    content = calls[0]["input"][0]["content"]
    assert len(content) == 2
    assert [c["annotations"][0]["style"] for c in content] == ["lean in, slower", "pick up speed"]

    calls.clear()
    tts.gemini_speak(["One two three. Four five."], "K", tmp_path / "v2.mp3",
                     style="chung", client=gemini_handler(calls, wav.read_bytes()))
    content = calls[0]["input"][0]["content"]
    assert len(content) == 1 and content[0]["annotations"][0]["style"] == "chung"


def test_gemini_audio_read_from_both_response_shapes():
    """API thật trả audio ở steps[].content[]; tài liệu ghi interaction.output_audio — đọc được cả hai."""
    assert tts._gemini_audio({"steps": [{"content": [{"type": "audio", "data": "AAA"}]}]}) == "AAA"
    assert tts._gemini_audio({"interaction": {"output_audio": {"data": "BBB"}}}) == "BBB"
    assert tts._gemini_audio({"steps": [{"content": [{"type": "text", "text": "x"}]}]}) is None


def test_assign_lines_short_line_repeated_later_goes_to_one_chunk():
    # "June 8th, 1867." mở đầu, rồi lặp lại trong đoạn sau → trước đây bị đọc hai lần
    chunks = ["June 8th, 1867. A crown in Buda.", "He was crowned on June 8th, 1867. Then peace."]
    lines = [{"text": "June 8th, 1867."}, {"text": "A crown in Buda."},
             {"text": "He was crowned on June 8th, 1867."}, {"text": "Then peace."}]
    per = tts.assign_lines(chunks, lines)
    assert [len(p) for p in per] == [2, 2]
    assert sum(1 for p in per for l in p if l["text"] == "June 8th, 1867.") == 1

