"""Làn HyperFrames: chọn cảnh ảnh, chia đoạn, HTML gốc, và đi hết ô ⑨ bằng `claude`/`npx` giả (0 quota)."""
import json
import os
import shutil
import stat
import sys

import pytest

from ytstudio import channel_flow, hyperframes, pipeline
from ytstudio.llm import FakeLLM
from ytstudio.store import Store


def sc(n, start, end, para=0, chars=(), shot="detail"):
    return {"n": n, "start": start, "end": end, "para": para, "text": f"line {n}", "visual": f"idea {n}",
            "characters": list(chars), "shot": shot}


def test_pick_image_scenes_prefers_people_and_spreads_out():
    scenes = [sc(i, i * 8, i * 8 + 8, chars=("Basil",) if i in (2, 3, 4, 17) else (), shot="wide" if i == 11 else "detail")
              for i in range(1, 21)]
    picked = hyperframes.pick_image_scenes(scenes, 0.2)
    assert len(picked) == 4
    assert {2, 17} <= picked                     # cảnh có người được ưu tiên
    assert not {2, 3} <= picked and not {3, 4} <= picked   # không dồn các cảnh liền nhau
    assert hyperframes.pick_image_scenes(scenes, 0) == set()
    assert len(hyperframes.pick_image_scenes(scenes[:3], 0.1)) == 1   # tỷ lệ > 0 thì ít nhất 1 cảnh


def test_photo_scenes_only_where_claude_saw_something_real():
    scenes = [dict(sc(i, i * 8, i * 8 + 8, chars=("Basil",) if i % 2 else ()), photo_fit=3 if i in (3, 4, 15) else 0)
              for i in range(1, 21)]
    hyperframes.assign_kinds(scenes, 0.1, 0.1)
    kinds = {s["n"]: s["kind"] for s in scenes}
    photos = {n for n, k in kinds.items() if k == "photo"}
    assert len(photos) == 2 and 15 in photos and photos <= {3, 4, 15}        # rải ra, không lấy cả 3 và 4
    assert sum(1 for k in kinds.values() if k == "image") == 2 and not any(kinds[n] == "image" for n in photos)
    # không đủ cảnh hợp → ít ảnh thật hơn tỷ lệ, không nhét bừa
    few = [dict(sc(i, 0, 1), photo_fit=2 if i == 5 else 1) for i in range(1, 21)]
    hyperframes.assign_kinds(few, 0.1, 0.3)
    assert [s["n"] for s in few if s["kind"] == "photo"] == [5]


def test_split_segments_cuts_at_scene_and_paragraph_boundaries():
    scenes = [sc(i, i * 10.0, i * 10.0 + 10, para=i // 7) for i in range(0, 25)]   # 250 giây
    segs = hyperframes.split_segments(scenes, 90)
    assert all(s["end"] - s["start"] <= 90 + 1e-6 for s in segs)
    assert segs[0]["start"] == 0 and segs[-1]["end"] == 250
    assert [n for s in segs for n in s["scenes"]] == list(range(25))           # đủ, không trùng
    for a, b in zip(segs, segs[1:]):
        assert a["end"] == b["start"]                                           # liền mạch, không hở
    assert segs[0]["id"] == "seg-01"


def test_host_html_has_voice_slots_and_captions(monkeypatch):
    segs = [{"id": "seg-01", "start": 0, "end": 50}, {"id": "seg-02", "start": 50, "end": 92.1}]
    cues = [{"start": 0, "end": 2, "text": "Here's <odd>"}, {"start": 49, "end": 52, "text": "Across"}]
    # mặc định (video 2+): không in phụ đề vào hình
    assert 'class="clip cap"' not in hyperframes.host_html(92.1, segs, cues, "assets/voice.mp3", None)
    monkeypatch.setattr(hyperframes, "BURN_CAPTIONS", True)
    page = hyperframes.host_html(92.1, segs, cues, "assets/voice.mp3", "assets/music.mp3")
    assert 'data-composition-src="compositions/seg-02.html" data-start="50.000" data-duration="42.100"' in page
    assert 'src="assets/voice.mp3"' in page and 'data-volume="0.063"' in page
    assert "Here&#x27;s &lt;odd&gt;" in page and 'window.__timelines["main"]' in page
    # host của riêng một đoạn: phụ đề cắt theo đoạn, mốc tính từ 0 của đoạn
    one = hyperframes.host_html(42.1, [segs[1]], cues, None, None, t0=50)
    assert 'data-start="0.000" data-duration="42.100"' in one and "Here" not in one
    assert 'data-start="0.000" data-duration="2.000"' in one and "<audio" not in one


def fake_bins(tmp_path):
    """`claude` giả viết đúng file đoạn được giao; `npx` giả in tiến độ và tạo MP4."""
    bin_ = tmp_path / "bin"
    bin_.mkdir()
    claude = bin_ / "claude"
    claude.write_text(f"""#!{sys.executable}
import json, re, sys, os
prompt = sys.argv[sys.argv.index("-p") + 1]
sid = re.search(r"compositions/(seg-\\d+)\\.html", prompt).group(1)
brief = open("BRIEF.md").read()
assert "SEGMENT_ID=" + sid in brief
open("calls.log", "a").write(sid + "\\n")
open(os.path.join({str(tmp_path)!r}, "calls.log"), "a").write(sid + "\\n")
open(f"compositions/{{sid}}.html", "w").write(f'<template><div id="root" data-composition-id="{{sid}}"></div></template>')
print(json.dumps({{"type": "result", "subtype": "success", "is_error": False, "num_turns": 3,
                  "duration_ms": 60000, "total_cost_usd": 0.5, "result": "ok"}}))
""")
    npx = bin_ / "npx"
    npx.write_text(f"""#!{sys.executable}
import sys
out = sys.argv[sys.argv.index("--output") + 1]
print("Streaming frame 150/300"); print("Streaming frame 300/300")
open(out, "wb").write(b"MP4" * 1000)
""")
    for f in (claude, npx):
        f.chmod(f.stat().st_mode | stat.S_IEXEC)
    return bin_


def to_voice_gate(store, llm):
    cid = channel_flow.create_channel(store, "K")
    ch = store.get("channels", cid)
    channel_flow.set_mode(store, llm, ch, "Toon cổ điển")
    vid = pipeline.create_video(store, cid, "x", minutes=0.5, pace=5)
    pipeline.run_ideas(store, llm, vid)
    pipeline.approve_idea(store, llm, vid, "x")
    v = store.get("videos", vid)
    pipeline.approve_packaging(store, llm, vid, v["title"], "T", 0)
    v = store.get("videos", vid)
    pipeline.approve_research(store, llm, vid, v["facts"], v["angles"][0])
    pipeline.approve_script(store, vid)
    pipeline.run_visuals(store, llm, vid)
    return vid


@pytest.mark.skipif(not shutil.which("ffmpeg"), reason="cần ffmpeg cho giọng demo")
def test_hyperframes_package_end_to_end(tmp_path, monkeypatch):
    store, llm = Store(tmp_path / "data"), FakeLLM()
    store.set_setting("render_engine", "hyperframes")
    store.set_setting("hf_image_ratio", "0.25")
    store.set_setting("hf_photo_ratio", "0.1")
    bin_ = fake_bins(tmp_path)
    store.set_setting("cli_path", str(bin_ / "claude"))
    env = dict(os.environ, PATH=f"{bin_}{os.pathsep}{os.environ['PATH']}")
    monkeypatch.setattr(hyperframes, "node_env", lambda store=None: env)
    monkeypatch.setattr(hyperframes, "SEGMENT_S", 90.0)

    vid = to_voice_gate(store, llm)
    pipeline.approve_storyboard(store, llm, vid)
    v = store.get("videos", vid)
    assert v["engine"] == "hyperframes"
    kinds = [s["kind"] for s in v["scenes"]]
    assert 0 < kinds.count("image") < len(kinds)
    photos = [s for s in v["scenes"] if s["kind"] == "photo"]
    assert photos and all(s["photo_fit"] >= 2 and s["photo_query"] for s in photos)   # chỉ cảnh Claude chấm hợp
    # ô ⑦ chỉ đòi ảnh cho cảnh kind=image
    st = pipeline.scenes_status(store, vid)
    assert st["total"] == kinds.count("image") and st["code"] == kinds.count("code")
    assert pipeline.scene_prompts(store, vid).count("scene-") == kinds.count("image")
    pipeline.demo_images(store, vid, "refs")
    pipeline.approve_casting(store, vid)
    # thiếu ảnh thật thì chưa được sang Giọng
    pipeline.demo_images(store, vid, "scenes")
    with pytest.raises(ValueError, match="ảnh thật"):
        pipeline.approve_scenes(store, vid)
    for f in store.video_dir(vid).glob("scene-*.png"):
        f.unlink()
    # đổi tay 1 cảnh ảnh → code, rồi cảnh thiếu ảnh còn lại được chuyển sang code chứ không bị bỏ
    first_img = next(s["n"] for s in v["scenes"] if s["kind"] == "image")
    pipeline.toggle_kind(store, vid, first_img, "code")
    n_scenes = len(store.get("videos", vid)["scenes"])
    pipeline.drop_missing_scenes(store, vid)
    v = store.get("videos", vid)
    assert len(v["scenes"]) == n_scenes and all(s["kind"] == "code" for s in v["scenes"])
    pipeline.toggle_kind(store, vid, first_img)                     # code → ảnh AI (vòng đổi loại)
    assert next(s for s in store.get("videos", vid)["scenes"] if s["n"] == first_img)["kind"] == "image"
    pipeline.demo_images(store, vid, "scenes")
    d = store.video_dir(vid)
    assert (d / pipeline.scene_file(first_img)).exists()
    assert sum(1 for f in d.glob("scene-*.png")) == 1              # chỉ vẽ đúng cảnh ảnh
    # nạp 1 ảnh thật (PNG bất kỳ → JPEG) + nguồn; bảng kiểm đòi nguồn trước khi có
    from io import BytesIO
    from PIL import Image
    buf = BytesIO()
    Image.new("RGB", (900, 1200), "#c9a14a").save(buf, "PNG")
    photo_n = photos[0]["n"]
    pipeline.save_photo(store, vid, photo_n, buf.getvalue())
    assert pipeline.photos_status(store, vid)["no_credit"] == [photo_n]
    pipeline.save_photo(store, vid, photo_n, None, "Solidus of Constantine I — CNG, Wikimedia Commons, CC BY-SA 3.0")
    assert Image.open(d / ("photo-%03d.jpg" % photo_n)).size == (900, 1200)     # giữ tỷ lệ gốc
    pipeline.approve_scenes(store, vid)
    pipeline.demo_voice(store, vid)
    v = store.get("videos", vid)
    pipeline._set(store, v, 8, "done")

    pipeline.run_package(store, llm, vid)
    v = store.get("videos", vid)
    assert v["status"]["9"] == "gate", v.get("error")
    assert v["package"]["mp4"] == "video.mp4" and v["package"]["engine"] == "hyperframes"
    assert (d / "video.mp4").stat().st_size > 1000
    segs = v["hf"]["segments"]
    assert segs and all(s["status"] == "done" and s["minutes"] == 1.0 for s in segs)
    hf = d / "hf"
    page = (hf / "index.html").read_text()
    for s in segs:
        assert (hf / "compositions" / f"{s['id']}.html").exists()
        assert f'data-composition-src="compositions/{s["id"]}.html"' in page
    assert (hf / "assets" / pipeline.scene_file(first_img)).exists()
    assert (hf / "assets" / ("photo-%03d.jpg" % photo_n)).exists()
    assert "Image credits:\n- Solidus of Constantine I" in v["package"]["description"]
    seg_of_photo = next(s["id"] for s in segs if photo_n in s["scenes"])
    photo_brief = (hf / "work" / seg_of_photo / "BRIEF.md").read_text()
    assert "REAL PHOTO BEAT" in photo_brief and "CC BY-SA 3.0" in photo_brief
    from ytstudio import policy
    assert any("ảnh thật đều đã ghi nguồn" in c["text"] for c in policy.checklist(store, vid))
    assert (hf / "assets" / "voice.mp3").exists()
    brief = (hf / "work" / segs[0]["id"] / "BRIEF.md").read_text()
    assert "Toon cổ điển style" in brief                             # giữ chất vẽ của kênh
    timeline = json.loads((d / "timeline.json").read_text())
    assert sorted(t["image"] for t in timeline if t["image"]) == sorted([pipeline.scene_file(first_img),
                                                                         "photo-%03d.jpg" % photo_n])
    calls = (tmp_path / "calls.log").read_text().split()
    assert sorted(calls) == sorted(s["id"] for s in segs)

    # Ráp lại không đổi gì → không gọi Claude lần nào nữa
    pipeline.run_package(store, llm, vid, keep_meta=True)
    assert (tmp_path / "calls.log").read_text().split() == calls
    # sửa lời một cảnh → chỉ đoạn chứa cảnh đó được vẽ lại
    v = store.get("videos", vid)
    v["scenes"][0]["visual"] = "a different idea"
    store.save("videos", v)
    pipeline.run_package(store, llm, vid, keep_meta=True)
    assert (tmp_path / "calls.log").read_text().split() == calls + [segs[0]["id"]]
    # vẽ lại tất cả
    pipeline.run_package(store, llm, vid, keep_meta=True, rewrite=True)
    assert len((tmp_path / "calls.log").read_text().split()) == len(calls) + 1 + len(segs)


def test_missing_image_for_image_scene_is_a_clear_error(tmp_path, monkeypatch):
    store = Store(tmp_path)
    monkeypatch.setattr(hyperframes, "node_env", lambda store=None: dict(os.environ))
    cid = channel_flow.create_channel(store, "K")
    vid = pipeline.create_video(store, cid, "x")
    v = store.get("videos", vid)
    v["title"] = "T"
    store.save("videos", v)
    scenes = [dict(sc(1, 0, 5), kind="image")]
    audio = tmp_path / "voice.mp3"
    audio.write_bytes(b"x")
    with pytest.raises(hyperframes.HFError, match="scene-001.png"):
        hyperframes.build(store, vid, scenes, audio, [], None, tmp_path / "out.mp4")


def test_images_engine_is_default_and_unchanged(tmp_path):
    store = Store(tmp_path)
    assert hyperframes.engine(store, {}) == "images"
    store.set_setting("render_engine", "hyperframes")
    assert hyperframes.engine(store, {}) == "hyperframes"
    assert hyperframes.engine(store, {"engine": "images"}) == "images"   # đã chốt theo video thì giữ


def test_hyperframes_pages_render(tmp_path):
    """Cài đặt + ô ⑤ ⑦ ⑨ ở chế độ HyperFrames: đổi cách dựng, đổi loại cảnh, bảng tiến độ đoạn."""
    from fastapi.testclient import TestClient

    from ytstudio.web import create_app

    store, llm = Store(tmp_path), FakeLLM()
    c = TestClient(create_app(store))
    r = c.post("/settings", data={"render_engine": "hyperframes", "hf_image_pct": "30", "hf_photo_pct": "15", "hf_workers": "3",
                                  "hf_model": "sonnet", "node_bin": ""})
    assert r.status_code == 200
    assert store.get_setting("render_engine") == "hyperframes" and store.get_setting("hf_image_ratio") == "0.3"
    assert store.get_setting("hf_photo_ratio") == "0.15"
    assert store.get_setting("hf_workers") == "3" and store.get_setting("hf_model") == "sonnet"
    assert "HyperFrames" in c.get("/settings").text

    vid = to_voice_gate(store, llm)
    page = c.get(f"/videos/{vid}?view=5").text
    assert 'name="engine" value="hyperframes" checked' in page
    c.post(f"/videos/{vid}/act", data={"a": "set_engine", "engine": "images"})
    assert store.get("videos", vid)["engine"] == "images"
    c.post(f"/videos/{vid}/act", data={"a": "set_engine", "engine": "hyperframes"})
    v = store.get("videos", vid)
    assert v["engine"] == "hyperframes" and all("kind" in s for s in v["scenes"])
    pipeline.approve_storyboard(store, llm, vid)
    pipeline.demo_images(store, vid, "refs")
    pipeline.approve_casting(store, vid)
    page = c.get(f"/videos/{vid}?view=7").text
    assert "Claude vẽ bằng code" in page and "toggle_kind" in page
    assert "Ảnh thật cần tìm" in page and "commons.wikimedia.org" in page and "solidus%20Constantine" in page
    pn = next(s["n"] for s in store.get("videos", vid)["scenes"] if s["kind"] == "photo")
    import io
    from PIL import Image
    buf = io.BytesIO()
    Image.new("RGB", (40, 30)).save(buf, "PNG")
    r = c.post(f"/videos/{vid}/upload", data={"kind": "photo", "n": str(pn), "credit": "X — Y, CC0"},
               files={"file": ("coin.png", buf.getvalue(), "image/png")})
    assert r.status_code == 200 and (store.video_dir(vid) / ("photo-%03d.jpg" % pn)).exists()
    assert next(s for s in store.get("videos", vid)["scenes"] if s["n"] == pn)["photo_credit"] == "X — Y, CC0"
    n = store.get("videos", vid)["scenes"][0]["n"]
    before = store.get("videos", vid)["scenes"][0]["kind"]
    c.post(f"/videos/{vid}/act", data={"a": "toggle_kind", "n": str(n)})
    assert store.get("videos", vid)["scenes"][0]["kind"] != before

    v = store.get("videos", vid)
    v["package"] = {"mode": "do", "duration": 92.0, "scenes": 3, "meta": {"tags": [], "chapters": []}, "kit": "bo-roi.zip",
                    "mp4": None, "render": "150/300 khung", "description": "", "engine": "hyperframes"}
    v["hf"] = {"segments": [{"id": "seg-01", "start": 0, "end": 60.5, "scenes": [1, 2], "status": "done", "minutes": 38.2},
                            {"id": "seg-02", "start": 60.5, "end": 92, "scenes": [3], "status": "error", "error": "hết giờ"}],
               "skills": True, "workers": 2}
    pipeline._set(store, v, 9, "gate")
    page = c.get(f"/videos/{vid}?view=9").text
    assert "1/2 đoạn đã vẽ" in page and "hết giờ" in page and "1:00–1:32" in page and "hf_rewrite" in page


def test_segments_crossfade_instead_of_hard_cut():
    scenes = [sc(i, i * 30.0, i * 30.0 + 30, para=i) for i in range(4)]            # 120 giây → 2 đoạn
    segs = hyperframes.split_segments(scenes, 90)
    assert [s["tail"] for s in segs] == [hyperframes.XFADE, 0.0]                  # chỉ đoạn chưa phải cuối có đuôi
    page = hyperframes.host_html(120, segs, [], "assets/voice.mp3", None)
    first, second = segs
    assert f'data-duration="{first["end"] - first["start"] + hyperframes.XFADE:.3f}" data-track-index="10"' in page
    assert 'data-track-index="11"' in page                                        # đoạn sau nằm lớp trên
    assert f'tl.fromTo("#{second["id"]}", {{ opacity: 0 }}, {{ opacity: 1, duration: {hyperframes.XFADE}' in page
    by_n = {s["n"]: s for s in scenes}
    b1 = hyperframes.seg_brief({}, "T", first, by_n, "")
    b2 = hyperframes.seg_brief({}, "T", second, by_n, "")
    assert "cross-fade tail" in b1 and "FULLY DRAWN at t=0" not in b1
    assert "FULLY DRAWN at t=0" in b2 and "cross-fade tail" not in b2
    assert f"exactly **{first['end'] - first['start'] + hyperframes.XFADE:.2f} s**" in b1
    for rule in ("0.5–0.9 s", "Never: hard cuts", "continuous"):
        assert rule in b1


def test_split_long_cues_max_two_lines():
    long = ("In 1865, the Czech leader František Palacký warned against a two-nation deal that left out peoples "
            "like his own, and he wrote: 'We existed before Austria; we shall still exist when it is gone.'")
    out = hyperframes.split_long_cues([{"start": 10.0, "end": 22.0, "text": long}, {"start": 22.0, "end": 24.0, "text": "Short."}])
    assert all(len(c["text"]) <= hyperframes.CAP_MAX_CHARS for c in out)
    assert " ".join(c["text"] for c in out[:-1]) == long
    assert out[0]["start"] == 10.0 and out[-2]["end"] == 22.0 and out[-1]["text"] == "Short."
    assert all(a["end"] == b["start"] for a, b in zip(out[:-2], out[1:-1]))


def test_split_long_cues_no_orphan_tail():
    txt = ("On the day of Hungary's revolution, former prime minister István Tisza is killed at his home "
           "by a group of soldiers.")
    out = hyperframes.split_long_cues([{"start": 0.0, "end": 8.0, "text": txt}])
    assert len(out) == 2 and min(len(c["text"]) for c in out) >= 35
    assert " ".join(c["text"] for c in out) == txt


def test_captions_one_sentence_each_even_after_closing_quote():
    txt = ("He said the empire had no wish to rearrange the Austro-Hungarian Empire.' In January 1918, "
           "Point Ten of the Fourteen Points says its peoples should get autonomy.")
    out = hyperframes.split_long_cues([{"start": 0.0, "end": 10.0, "text": txt}])
    assert any(c["text"].startswith("In January 1918") for c in out)
    assert " ".join(c["text"] for c in out) == txt


def test_glue_short_words_prevents_phrase_breaks():
    out = hyperframes.glue_short_words("published in the newspaper on an equal footing")
    assert "in\u00a0the\u00a0newspaper" in out and "on\u00a0an\u00a0equal" in out
    assert out.replace("\u00a0", " ") == "published in the newspaper on an equal footing"


def test_split_never_ends_part_on_function_word():
    txt = ("On April 16th, 1865, Ferenc Deák publishes his 'Easter Article' in the newspaper Pesti Napló, "
           "signalling that Hungary is ready to compromise with Vienna after years of stubborn resistance")
    out = hyperframes.split_long_cues([{"start": 0.0, "end": 10.0, "text": txt}])
    assert len(out) >= 2
    for c in out[:-1]:
        assert not hyperframes._FUNC_END.search(c["text"]), c["text"]
