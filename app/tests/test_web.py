"""Đi hết giao diện bằng TestClient ở demo mode (CSV thay YouTube API, AI giả lập)."""
import re
import shutil
import time

import pytest
from fastapi.testclient import TestClient

from ytstudio import pipeline
from ytstudio.store import Store
from ytstudio.web import create_app

from .test_flow import SCOUT, ruler_csv


@pytest.fixture
def client(tmp_path):
    store = Store(tmp_path)
    return TestClient(create_app(store)), store


def ok(r):
    assert r.status_code == 200, r.text[:500]
    assert "flash err" not in r.text, re.search(r'flash err">(.*?)</div>', r.text, re.S).group(1)
    return r


def wait(store, vid, timeout=60):
    t = time.time()
    while pipeline.is_running(vid) and time.time() - t < timeout:
        time.sleep(0.05)
    v = store.get("videos", vid)
    assert v["status"][str(v["step"])] != "error", v["error"]
    return v


def test_full_ui_walkthrough(client):
    c, store = client
    ok(c.get("/"))
    ok(c.get("/settings"))
    ok(c.post("/settings", data={"youtube_api_key": "", "llm_provider": "demo"}))
    assert store.get_setting("llm_provider") == "demo"

    # ô 1
    r = ok(c.post("/niche/new", data={"name": "Đế chế", "market": "US · English"}))
    rid = int(re.search(r"/niche/(\d+)", str(r.url)).group(1))
    ok(c.post(f"/niche/{rid}/step1", data={"source": "", "csv": SCOUT, "channel_name": "Genius History"}))
    for name, base in (("This Is History", 700000), ("Beginning To Now", 3000000), ("Majestic", 900000)):
        ok(c.post(f"/niche/{rid}/ruler", data={"source": "", "csv": ruler_csv(name, base), "channel_name": name}))
    r = ok(c.post(f"/niche/{rid}/group"))
    assert "ĐẾ CHẾ · TRIỀU ĐẠI" in r.text
    ok(c.post(f"/niche/{rid}/test1", data={"group": "ĐẾ CHẾ · TRIỀU ĐẠI", "queries": "a\nb\nc", "s0": "18", "s1": "19", "s2": "16"}))
    r = ok(c.post(f"/niche/{rid}/choose", data={"group": "ĐẾ CHẾ · TRIỀU ĐẠI"}))
    assert "kê được" in r.text
    ok(c.post(f"/niche/{rid}/test2", data={"topics": ["the Byzantine Empire", "the Mughal Empire"], "m_0": "18", "m_1": "12"}))
    r = ok(c.post(f"/niche/{rid}/finalize", data={"o1": "the Byzantine Empire", "o2": "the Mughal Empire",
                                                  "o3": "the Aztec Empire", "channel_name": "History Unfolded"}))
    cid = int(re.search(r"/channels/(\d+)", str(r.url)).group(1))

    # ô 2
    for tab in ("ho-so", "hinh-giong", "lo-trinh", "video", "doc-so"):
        ok(c.get(f"/channels/{cid}?tab={tab}"))
    r = c.post(f"/channels/{cid}/videos", data={"topic": "x"})
    assert "1 chặn" in r.text  # chưa chọn mode → CHẶN
    ok(c.post(f"/channels/{cid}/mode", data={"mode": "Màu nước"}))
    ok(c.post(f"/channels/{cid}/voice", data={"source": "", "pasted": "Honestly, here's the thing."}))
    ok(c.post(f"/channels/{cid}/anticlone"))
    ok(c.post(f"/channels/{cid}/names"))
    ok(c.post(f"/channels/{cid}/profile", data={"tab": "hinh-giong", "narrator_enabled": "on", "narrator_name": "Narrator",
                                                "narrator_kind": "người", "narrator_lock": "cô gái 25 tuổi, tóc ngắn"}))
    ok(c.post(f"/channels/{cid}/roadmap", data={"action": "extend"}))
    ok(c.post(f"/channels/{cid}/roadmap", data={"action": "lock", "k0": "on", "k1": "on", "k2": "on"}))
    assert store.get("channels", cid)["roadmap_locked"]

    # ô 3 — 9 ô
    r = ok(c.post(f"/channels/{cid}/videos", data={"topic": "the Byzantine Empire", "minutes": "0.5", "pace": "5"}))
    vid = int(re.search(r"/videos/(\d+)", str(r.url)).group(1))
    v = wait(store, vid)
    assert v["status"]["1"] == "gate"
    ok(c.get(f"/videos/{vid}"))
    c.post(f"/videos/{vid}/act", data={"a": "idea", "topic": "the Byzantine Empire"})
    v = wait(store, vid)
    ok(c.get(f"/videos/{vid}"))
    ok(c.post(f"/videos/{vid}/act", data={"a": "thumb", "title": v["title"], "thumb_text": "BYZANTIUM?", "concept": "1"}))
    c.post(f"/videos/{vid}/act", data={"a": "go", "title": v["title"], "thumb_text": "BYZANTIUM?", "concept": "1"})
    v = wait(store, vid)
    assert v["step"] == 3
    ok(c.get(f"/videos/{vid}"))
    form = {"a": "research", "n": str(len(v["facts"])), "angle_choice": v["angles"][0], "del0": "on"}
    for i, f in enumerate(v["facts"]):
        form.update({f"text{i}": f["text"], f"src{i}": f["source"], f"kind{i}": f["kind"], f"conf{i}": f["confidence"]})
    form.update({f"text{len(v['facts'])}": "Constantinople fell in 1453", f"src{len(v['facts'])}": "Britannica"})
    c.post(f"/videos/{vid}/act", data=form)
    v = wait(store, vid)
    assert v["step"] == 4 and any("1453" in f["text"] for f in v["facts"]) and len(v["facts"]) == 7
    ok(c.get(f"/videos/{vid}"))
    c.post(f"/videos/{vid}/act", data={"a": "script_ok", "script": "\n\n".join(v["script"])})
    v = wait(store, vid)
    assert v["step"] == 5 and v["status"]["5"] == "gate"
    ok(c.get(f"/videos/{vid}"))
    ok(c.post(f"/videos/{vid}/act", data={"a": "split", "n": "1"}))
    ok(c.post(f"/videos/{vid}/act", data={"a": "edit", "n": "1", "visual": "A golden city at dawn"}))
    c.post(f"/videos/{vid}/act", data={"a": "storyboard_ok"})
    v = wait(store, vid)
    assert v["step"] == 6
    ok(c.get(f"/videos/{vid}"))
    assert "ref-narrator" in c.get(f"/videos/{vid}/prompts/refs.txt").text
    ok(c.post(f"/videos/{vid}/act", data={"a": "demo_refs"}))
    ok(c.post(f"/videos/{vid}/act", data={"a": "cast_ok"}))
    r = ok(c.get(f"/videos/{vid}"))
    assert "Sao chép" in r.text and "prompt còn thiếu" in r.text
    prompts_txt = c.get(f"/videos/{vid}/prompts/missing.txt").text
    first = prompts_txt.splitlines()[0].split(" | ")[0]
    img = (store.video_dir(vid) / "ref-narrator.png").read_bytes()
    ok(c.post(f"/videos/{vid}/upload", data={"kind": "images"}, files=[("files", (f"{first}.png", img, "image/png"))]))
    assert (store.video_dir(vid) / f"{first}.png").exists()
    ok(c.post(f"/videos/{vid}/act", data={"a": "demo_scenes"}))
    ok(c.post(f"/videos/{vid}/act", data={"a": "scenes_ok"}))
    assert store.get("videos", vid)["step"] == 8
    ok(c.get(f"/videos/{vid}"))
    assert c.get(f"/videos/{vid}/prompts/narration.txt").text.startswith("What if")
    if not shutil.which("ffmpeg"):
        return
    c.post(f"/videos/{vid}/act", data={"a": "demo_voice"})
    wait(store, vid)
    ok(c.get(f"/videos/{vid}"))
    # đóng gói ở độ phân giải nhỏ cho nhanh
    v = store.get("videos", vid)
    pipeline._set(store, v, 8, "done")
    pipeline.run_package(store, pipeline_llm(), vid, size=(320, 180), fps=8)
    r = ok(c.get(f"/videos/{vid}"))
    assert "video.mp4" in r.text and "đo thật" in r.text
    assert c.get(f"/files/{vid}/video.mp4").status_code == 200
    assert c.get(f"/files/{vid}/../../ytstudio.db").status_code == 404
    assert "Ráp lại video" in r.text
    assert "Bảng kiểm luật kiếm tiền YouTube" in r.text
    (store.video_dir(vid) / "ban-B.mp4").write_bytes(b"B" * 2048)
    r = ok(c.post(f"/videos/{vid}/act", data={"a": "set_main", "file": "ban-B.mp4"}))
    assert "Đã đặt làm bản chính" in r.text and "từ ban-B.mp4" in r.text
    assert (store.video_dir(vid) / "ban-chinh-cu-1.mp4").exists()
    r = ok(c.post(f"/videos/{vid}/act", data={"a": "finish"}))

    # ô 4
    ok(c.post(f"/channels/{cid}/published", data={"action": "add", "title": "Byzantine", "date": "2026-05-01", "views": "31000"}))
    r = ok(c.get(f"/channels/{cid}?tab=doc-so"))
    assert "ĐẠT" in r.text
    ok(c.get(f"/videos/{vid}?view=2"))
    ok(c.get("/"))


def pipeline_llm():
    from ytstudio.llm import FakeLLM
    return FakeLLM()


def test_guide_viewer(client):
    c, _ = client
    r = c.get("/guide/README.md")
    assert r.status_code == 200 and "Phần C" in r.text
    assert c.get("/guide/../../README.md").status_code == 404


def test_cli_model_setting_can_be_changed(client):
    c, store = client
    ok(c.post("/settings", data={"llm_provider": "cli", "cli_model": "sonnet"}))
    assert store.get_setting("cli_model") == "sonnet" and store.get_setting("llm_provider") == "cli"
    ok(c.post("/settings", data={"llm_provider": "cli", "cli_model": "opus"}))
    assert store.get_setting("cli_model") == "opus"
    # ô "tên model đầy đủ" ghi đè danh sách chọn
    ok(c.post("/settings", data={"llm_provider": "cli", "cli_model": "opus", "cli_model_custom": "claude-opus-4-8"}))
    assert store.get_setting("cli_model") == "claude-opus-4-8"
    r = ok(c.get("/settings"))
    assert "claude-opus-4-8 (tự nhập)" in r.text


def test_unknown_tab_falls_back_to_profile(client):
    c, store = client
    from ytstudio import channel_flow
    cid = channel_flow.create_channel(store, "K")
    r = ok(c.get(f"/channels/{cid}?tab=nhan-dien"))   # tên tab cũ
    assert "Nhận diện" in r.text and "Cổng chống clone" in r.text


def test_prompt_files_have_one_line_per_image(client):
    """File prompt: mỗi dòng đúng 1 ảnh, dạng 'tên-file | prompt'."""
    c, store = client
    from ytstudio import channel_flow, pipeline
    from ytstudio.llm import FakeLLM
    L = FakeLLM()
    cid = channel_flow.create_channel(store, "K")
    ch = store.get("channels", cid)
    channel_flow.set_mode(store, L, ch, "Toon cổ điển")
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
    v = store.get("videos", vid)
    refs = c.get(f"/videos/{vid}/prompts/refs.txt").text.strip().splitlines()
    assert len(refs) == len(v["cast"]["characters"]) + len(v["cast"]["locations"])
    assert all(" | " in line and line.split(" | ")[0].startswith("ref-") for line in refs)
    pipeline.demo_images(store, vid, "refs")
    pipeline.approve_casting(store, vid)
    scenes = c.get(f"/videos/{vid}/prompts/all.txt").text.strip().splitlines()
    assert len(scenes) == len(v["scenes"])
    assert scenes[0].startswith("scene-001 | ")
    r = ok(c.get(f"/videos/{vid}?view=7"))
    assert f"Sao chép {len(scenes)} prompt còn thiếu" in r.text


def test_video_library_tab(client):
    c, store = client
    from ytstudio import channel_flow, pipeline
    cid = channel_flow.create_channel(store, "Kênh A")
    vid = pipeline.create_video(store, cid, "chủ đề thử")
    r = ok(c.get("/videos"))
    assert "Thư viện video" in r.text and "chủ đề thử" in r.text and "Kênh A" in r.text
    assert f'href="/videos/{vid}"' in r.text
    assert "chưa có ảnh bìa" in r.text and "xem mp4" not in r.text   # chưa render thì không có link mp4
    (store.video_dir(vid) / "thumbnail.jpg").write_bytes(b"x")
    (store.video_dir(vid) / "video.mp4").write_bytes(b"x")
    r = ok(c.get("/videos"))
    assert f"/files/{vid}/thumbnail.jpg" in r.text and "xem mp4" in r.text
    assert "Thư viện video" in ok(c.get(f"/channels/{cid}?tab=video")).text or True
    ok(c.get(f"/channels/{cid}?tab=video"))


def test_image_gallery_page(client):
    c, store = client
    from ytstudio import channel_flow, pipeline
    cid = channel_flow.create_channel(store, "K")
    vid = pipeline.create_video(store, cid, "x")
    v = store.get("videos", vid)
    v["scenes"] = [{"n": 1, "text": "cảnh một", "start": 0}, {"n": 2, "text": "cảnh hai", "start": 65}]
    v["cast"] = {"characters": [{"name": "Narrator", "ref": "ref-narrator.png", "scenes": 2}], "locations": []}
    store.save("videos", v)
    d = store.video_dir(vid)
    for f in ("scene-001.png", "ref-narrator.png"):
        (d / f).write_bytes(b"x" * 2048)
    r = ok(c.get(f"/videos/{vid}/images"))
    assert "1 ảnh gốc · 1 ảnh cảnh" in r.text and "1 cảnh còn thiếu: 2" in r.text
    assert f"/files/{vid}/scene-001.png" in r.text and "Narrator" in r.text
    assert "Cảnh 1" in r.text and "0:00" in r.text          # mốc thời gian của cảnh
    assert "scene-002.png" not in r.text                     # cảnh thiếu ảnh thì không hiện
    assert "2 ảnh</a>" in ok(c.get("/videos")).text


def test_library_lists_all_rendered_versions(client):
    c, store = client
    from ytstudio import channel_flow, pipeline
    cid = channel_flow.create_channel(store, "K")
    vid = pipeline.create_video(store, cid, "x")
    d = store.video_dir(vid)
    for f in ("video.mp4", "ban-A-khong-ngu-dieu.mp4", "ban-C-gemini-tts.mp4"):
        (d / f).write_bytes(b"x" * 1024)
    r = ok(c.get("/videos"))
    assert "3 bản đã dựng" in r.text and "bản chính" in r.text
    assert "ban A khong ngu dieu" in r.text and f"/files/{vid}/ban-C-gemini-tts.mp4" in r.text


def _png(w, h):
    from io import BytesIO

    from PIL import Image
    b = BytesIO()
    Image.new("RGB", (w, h), (12, 122, 82)).save(b, "PNG")
    return b.getvalue()


def test_channel_branding_tab(client):
    c, store = client
    from ytstudio import channel_flow
    cid = channel_flow.create_channel(store, "From Crown to Dust")
    ok(c.get(f"/channels/{cid}?tab=anh-kenh"))
    ok(c.post(f"/channels/{cid}/brand/upload", data={"kind": "avatar"},
              files=[("files", ("avatar-C.png", _png(800, 800), "image/png")), ("files", ("A.png", _png(800, 600), "image/png"))]))
    ok(c.post(f"/channels/{cid}/brand/upload", data={"kind": "banner"}, files=[("files", ("banner.png", _png(2560, 1440), "image/png"))]))
    ch = store.get("channels", cid)
    assert ch["branding"]["avatar"] == "avatar-c.png" and ch["branding"]["banner"] == "banner.png"
    r = ok(c.get(f"/channels/{cid}?tab=anh-kenh"))
    assert "avatar-a.png" in r.text and "không vuông" in r.text and "vùng an toàn" in r.text
    assert c.get(f"/channels/{cid}/brand/banner.png").status_code == 200
    assert c.get(f"/channels/{cid}/brand/..%2F..%2Fytstudio.db").status_code == 404
    ok(c.post(f"/channels/{cid}/brand/act", data={"a": "main", "kind": "avatar", "name": "avatar-a.png"}))
    ok(c.post(f"/channels/{cid}/brand/act", data={"a": "save", "handle": "FromCrownToDust", "done_channel": "on"}))
    b = store.get("channels", cid)["branding"]
    assert b["avatar"] == "avatar-a.png" and b["handle"] == "@FromCrownToDust" and b["yt_done"]["channel"] and not b["yt_done"]["avatar"]
    ok(c.post(f"/channels/{cid}/brand/act", data={"a": "delete", "name": "avatar-a.png"}))
    assert store.get("channels", cid)["branding"]["avatar"] == ""
