import base64
import json
import shutil
import subprocess

import httpx
import pytest

from ytstudio import channel_flow, imagegen, pipeline
from ytstudio.llm import FakeLLM
from ytstudio.store import Store

PNG = b"\x89PNG\r\n\x1a\n" + b"x" * 40


def fake_api(calls, status=200):
    def handler(req: httpx.Request):
        body = json.loads(req.content)
        calls.append({"model": req.url.path.split("/")[-1].split(":")[0],
                      "key": req.headers.get("x-goog-api-key"), "body": body})
        if status != 200:
            return httpx.Response(status, json={"error": {"message": "Your project has been denied access."}})
        return httpx.Response(200, json={"candidates": [{"content": {"parts": [
            {"inlineData": {"mimeType": "image/png", "data": base64.b64encode(PNG).decode()}}]}}]})
    return httpx.Client(transport=httpx.MockTransport(handler))


def test_generate_sends_prompt_refs_and_config():
    calls = []
    gen = imagegen.GeminiImages("K", "gemini-3.1-flash-image", "2K", fake_api(calls))
    out = gen.generate("vẽ cảnh 1", refs=[PNG, PNG], aspect="16:9")
    assert out == PNG
    b = calls[0]["body"]
    assert calls[0]["key"] == "K" and calls[0]["model"] == "gemini-3.1-flash-image"
    assert b["contents"][0]["parts"][0]["text"] == "vẽ cảnh 1"
    assert len([p for p in b["contents"][0]["parts"] if "inlineData" in p]) == 2
    assert b["generationConfig"]["imageConfig"] == {"aspectRatio": "16:9", "imageSize": "2K"}
    assert b["generationConfig"]["responseModalities"] == ["IMAGE"]


def test_403_explains_how_to_fix():
    gen = imagegen.GeminiImages("K", client=fake_api([], status=403))
    with pytest.raises(imagegen.ImageError, match="Workspace"):
        gen.generate("x")


def test_key_read_from_dotenv(tmp_path, monkeypatch):
    for n in ("KEYAI", "GEMINI_API_KEY", "GOOGLE_API_KEY"):
        monkeypatch.delenv(n, raising=False)
    env = tmp_path / ".env"
    env.write_text('# ghi chú\nKEYAI="AQ.abc123"\n')
    assert imagegen.key_from_env(env) == "AQ.abc123"
    monkeypatch.setenv("KEYAI", "từ-môi-trường")
    assert imagegen.key_from_env(env) == "từ-môi-trường"


def _video_at_casting(store):
    L = FakeLLM()
    cid = channel_flow.create_channel(store, "K")
    ch = store.get("channels", cid)
    channel_flow.set_mode(store, L, ch, "Toon cổ điển")
    ch = store.get("channels", cid)
    ch["profile"]["narrator"].update(enabled=True, name="Narrator", lock="a woman with a green scarf")
    store.save("channels", ch)
    vid = pipeline.create_video(store, cid, "x", minutes=0.5)
    pipeline.run_ideas(store, L, vid)
    pipeline.approve_idea(store, L, vid, "x")
    v = store.get("videos", vid)
    pipeline.approve_packaging(store, L, vid, v["title"], "T", 0)
    v = store.get("videos", vid)
    pipeline.approve_research(store, L, vid, v["facts"], v["angles"][0])
    pipeline.approve_script(store, vid)
    pipeline.run_visuals(store, L, vid)
    pipeline.approve_storyboard(store, L, vid)
    return vid


def test_auto_draw_refs_then_scenes_with_reference_images(tmp_path, monkeypatch):
    store = Store(tmp_path)
    store.set_setting("gemini_api_key", "K")
    vid = _video_at_casting(store)
    calls = []
    monkeypatch.setattr(imagegen, "make", lambda st: imagegen.GeminiImages("K", client=fake_api(calls)))

    pipeline.auto_draw(store, vid, "refs")
    v = store.get("videos", vid)
    assert v["draw"]["done"] == v["draw"]["total"] > 0 and not v["draw"]["errors"]
    assert pipeline.refs_status(store, vid)["missing"] == []
    assert all(not any("inlineData" in p for p in c["body"]["contents"][0]["parts"]) for c in calls)  # ref: không có ảnh vào

    pipeline.approve_casting(store, vid)
    calls.clear()
    pipeline.auto_draw(store, vid, "scenes")
    assert pipeline.scenes_status(store, vid)["missing"] == []
    # cảnh có nhân vật/bối cảnh thì phải đính ảnh gốc làm tham chiếu
    withrefs = [c for c in calls if any("inlineData" in p for p in c["body"]["contents"][0]["parts"])]
    assert withrefs, "không cảnh nào được đính ảnh gốc"
    assert store.get("videos", vid)["draw"]["cost"] > 0


def test_auto_draw_stops_on_key_error(tmp_path, monkeypatch):
    store = Store(tmp_path)
    vid = _video_at_casting(store)
    monkeypatch.setattr(imagegen, "make", lambda st: imagegen.GeminiImages("K", client=fake_api([], status=403)))
    with pytest.raises(ValueError, match="403"):
        pipeline.auto_draw(store, vid, "refs")
    v = store.get("videos", vid)
    assert v["draw"]["done"] == 0                                  # không ảnh nào được vẽ
    assert 1 <= len(v["draw"]["errors"]) <= imagegen.workers(store)  # dừng sau tối đa 1 lượt luồng
    assert imagegen.spent_today(store) == 0                        # ảnh lỗi KHÔNG bị tính tiền


def test_price_scales_with_size_and_default_is_1k():
    assert imagegen.DEFAULT_SIZE == "1K"
    cheap = imagegen.GeminiImages("k", "gemini-3.1-flash-image", "1K").cost_per_image()
    big = imagegen.GeminiImages("k", "gemini-3.1-flash-image", "2K").cost_per_image()
    lite = imagegen.GeminiImages("k", "gemini-3.1-flash-lite-image", "1K").cost_per_image()
    assert big == round(cheap * 3, 3) and lite < cheap


def test_tokens_are_recorded(tmp_path, monkeypatch):
    store = Store(tmp_path)
    vid = _video_at_casting(store)
    calls = []

    def handler(req):
        calls.append(1)
        return httpx.Response(200, json={
            "candidates": [{"content": {"parts": [{"inlineData": {"mimeType": "image/png",
                                                                  "data": base64.b64encode(PNG).decode()}}]}}],
            "usageMetadata": {"totalTokenCount": 1290}})

    monkeypatch.setattr(imagegen, "make",
                        lambda st: imagegen.GeminiImages("K", client=httpx.Client(transport=httpx.MockTransport(handler))))
    pipeline.auto_draw(store, vid, "refs")
    d = store.get("videos", vid)["draw"]
    assert d["tokens"] == 1290 * d["done"] and d["size"] == "1K"


def test_daily_spend_cap_stops_drawing(tmp_path, monkeypatch):
    store = Store(tmp_path)
    store.set_setting("image_daily_cap", "2000")      # chỉ đủ ~1 ảnh 1K (1.040đ)
    vid = _video_at_casting(store)
    calls = []
    monkeypatch.setattr(imagegen, "make", lambda st: imagegen.GeminiImages("K", client=fake_api(calls)))
    with pytest.raises(ValueError, match="trần chi"):
        pipeline.auto_draw(store, vid, "refs")
    assert len(calls) <= 1                              # dừng ngay khi chạm trần
    assert imagegen.spent_today(store) <= 2000
    store.set_setting("image_daily_cap", "0")           # 0 = không giới hạn
    calls.clear()
    pipeline.auto_draw(store, vid, "refs")
    assert pipeline.refs_status(store, vid)["missing"] == []


def test_parallel_draw_is_faster_and_costs_the_same(tmp_path, monkeypatch):
    """Song song chỉ nhanh hơn — số lần gọi (tức tiền) không đổi."""
    import time

    store = Store(tmp_path)
    store.set_setting("image_workers", "4")
    vid = _video_at_casting(store)
    calls = []

    def slow_handler(req):
        time.sleep(0.15)
        calls.append(1)
        return httpx.Response(200, json={"candidates": [{"content": {"parts": [
            {"inlineData": {"mimeType": "image/png", "data": base64.b64encode(PNG).decode()}}]}}]})

    monkeypatch.setattr(imagegen, "make",
                        lambda st: imagegen.GeminiImages("K", client=httpx.Client(transport=httpx.MockTransport(slow_handler))))
    t = time.time()
    pipeline.auto_draw(store, vid, "refs")
    par = time.time() - t
    v = store.get("videos", vid)
    n = v["draw"]["total"]
    assert n >= 3 and v["draw"]["done"] == n and len(calls) == n and v["draw"]["workers"] == 4
    assert par < n * 0.15                      # nhanh hơn chạy lần lượt
    assert imagegen.spent_today(store) == n * int(imagegen.GeminiImages("K").cost_per_image() * imagegen.USD_VND)


def test_rate_limit_is_retried(monkeypatch):
    monkeypatch.setattr("time.sleep", lambda *_: None)
    tries = []

    def handler(req):
        tries.append(1)
        if len(tries) < 3:
            return httpx.Response(429, json={"error": {"message": "quota"}}, headers={"retry-after": "1"})
        return httpx.Response(200, json={"candidates": [{"content": {"parts": [
            {"inlineData": {"mimeType": "image/png", "data": base64.b64encode(PNG).decode()}}]}}]})

    gen = imagegen.GeminiImages("K", client=httpx.Client(transport=httpx.MockTransport(handler)))
    assert imagegen.generate_retry(gen, "x", []) == PNG and len(tries) == 3
    tries.clear()

    always = httpx.Client(transport=httpx.MockTransport(lambda r: httpx.Response(429, json={"error": {}})))
    with pytest.raises(imagegen.ImageError, match="giảm số luồng"):
        imagegen.generate_retry(imagegen.GeminiImages("K", client=always), "x", [])


@pytest.mark.skipif(not shutil.which("ffmpeg"), reason="ffmpeg missing")
def test_gemini_tts_counts_toward_daily_cap(tmp_path, monkeypatch):
    """Giọng Gemini chung trần chi với ảnh: chặn TRƯỚC khi gọi, cộng tiền SAU khi đọc xong."""
    from ytstudio import tts

    store = Store(tmp_path)
    store.set_setting("gemini_api_key", "K")
    vid = _video_at_casting(store)
    calls = []

    def fake_speak(paras, key, out, *a, **k):
        calls.append(1)
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "lavfi", "-t", "120",
                        "-i", "anullsrc=r=24000:cl=mono", "-codec:a", "libmp3lame", str(out)], check=True)
        return out, [{"start": 0, "end": 120, "text": "x"}], 3840

    monkeypatch.setattr(tts, "gemini_speak", fake_speak)
    store.set_setting("image_daily_cap", "1")
    with pytest.raises(ValueError, match="trần chi"):
        pipeline.gemini_voice(store, vid)
    assert calls == [] and imagegen.spent_today(store) == 0     # chặn trước, không gọi API

    store.set_setting("image_daily_cap", "0")
    pipeline.gemini_voice(store, vid)
    v = store.get("videos", vid)
    assert v["voice"]["vnd"] == imagegen.spent_today(store)
    assert 890 <= v["voice"]["vnd"] <= 910                      # 2 phút × 450đ, theo audio thật
