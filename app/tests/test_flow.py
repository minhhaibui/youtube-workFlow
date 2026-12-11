import csv
import io
import shutil
from datetime import date, timedelta

import pytest

from ytstudio import channel_flow, media, niche_flow, pipeline
from ytstudio.llm import FakeLLM
from ytstudio.store import Store

TODAY = date.today()


def to_csv(rows, channel):
    buf = io.StringIO()
    w = csv.DictWriter(buf, fieldnames=["title", "viewCount", "date", "duration", "channelName", "url"])
    w.writeheader()
    for i, (t, views, days) in enumerate(rows):
        w.writerow({"title": t, "viewCount": views, "date": (TODAY - timedelta(days=days)).isoformat() + "T00:00:00.000Z",
                    "duration": "11:00", "channelName": channel, "url": f"https://youtu.be/{channel}{i}"})
    return buf.getvalue()


SCOUT = to_csv([("How Drugs Shaped Human History", 1880, 78), ("The Genius Trap", 1814, 80),
                ("The ENTIRE History of Iran in 11 Minutes", 541790, 60),
                ("The ENTIRE History of Las Vegas in 13 Minutes", 105554, 50),
                ("The ENTIRE History of Rome in 12 Minutes", 54271, 20)], "Genius History")

EMPIRES = ["the Ottoman Empire", "the Mongol Empire", "the Roman Empire", "the Persian Empire", "the British Empire"]
CITIES = ["London", "Paris", "Tokyo", "Jerusalem", "Edinburgh"]
COUNTRIES = ["Japan", "Egypt", "Iran", "Israel", "Brazil"]


def ruler_csv(name, base):
    rows = []
    for i, t in enumerate(EMPIRES[:3] + CITIES[:2] + COUNTRIES[:2]):
        mult = 2.0 if t in EMPIRES else 1.0
        rows.append((f"The Entire History of {t} in 20 Minutes", int(base * mult) + i, 120 + i * 15))
    return to_csv(rows, name)


@pytest.fixture
def env(tmp_path):
    return Store(tmp_path), FakeLLM()


def test_niche_to_channel_to_video(env):
    store, llm = env
    rid = niche_flow.new_run(store)
    run = store.get("niche_runs", rid)
    run = niche_flow.step1(store, llm, run, "Genius History", SCOUT, "Genius History")
    assert run["scout"]["passed"] and run["phrase"] == "entire history of"
    for name, base in (("This Is History", 700000), ("Beginning To Now", 3000000), ("Majestic", 900000)):
        run = niche_flow.add_ruler(store, run, name, ruler_csv(name, base), name)
    run = niche_flow.add_ruler(store, run, "Origins", ruler_csv("Origins", 5000), "Origins")
    assert niche_flow.ruler_count(run) == 3
    assert not next(r for r in run["rulers"] if r["channel"] == "Origins")["in_kho"]
    run = niche_flow.group(store, llm, run)
    top = run["table"][0]
    assert top["group"] == "ĐẾ CHẾ · TRIỀU ĐẠI" and top["eligible"] and top["median_multiple"] > 1
    run = niche_flow.group_test(store, run, top["group"], scores={"a": 18, "b": 19, "c": 16})
    assert run["test1"][top["group"]]["median"] == 18
    run = niche_flow.choose_group(store, llm, run, top["group"])
    assert run["count_new"] >= 15
    run = niche_flow.finalize(store, run, ["the Byzantine Empire", "the Mughal Empire", "the Aztec Empire"])

    cid = channel_flow.create_channel(store, "History Unfolded", rid)
    ch = store.get("channels", cid)
    assert ch["profile"]["angle"] and len(ch["profile"]["rulers"]) == 3
    assert ch["roadmap"][0]["topic"] == "the Byzantine Empire"  # 3 chủ đề mở màn lên đầu
    assert ("CHẶN", "Chưa chọn mode hình ảnh.") in channel_flow.missing(ch)
    ch = channel_flow.set_mode(store, llm, ch, "Toon cổ điển")
    assert ch["profile"]["van"] == "toon" and ch["profile"]["aesthetic_lock"]
    ch = channel_flow.extract_voice(store, llm, ch, "", "Honestly, here's the thing about empires...")
    ch = channel_flow.suggest_anti_clone(store, llm, ch)
    assert not [m for m in channel_flow.missing(ch) if m[0] == "CHẶN"]
    ch = channel_flow.roadmap_extend(store, llm, ch)
    assert len(ch["roadmap"]) >= 10

    # ---- 9 ô ----
    vid = pipeline.create_video(store, cid, channel_flow.next_topics(ch)[0], minutes=0.5, pace=5)
    pipeline.run_ideas(store, llm, vid)
    v = store.get("videos", vid)
    assert v["status"]["1"] == "gate" and v["ideas"][0]["topic"] == "the Byzantine Empire"
    pipeline.approve_idea(store, llm, vid, v["ideas"][0]["topic"])
    v = store.get("videos", vid)
    assert v["step"] == 2 and v["status"]["2"] == "gate" and "Byzantine" in v["title"]
    pipeline.kill_packaging(store, llm, vid, "hook mạnh hơn")
    assert store.get("videos", vid)["kills"] == 1
    pipeline.approve_packaging(store, llm, vid, v["title"], "BYZANTIUM?", 0)
    assert (store.video_dir(vid) / "thumbnail.jpg").exists()
    v = store.get("videos", vid)
    assert v["step"] == 3 and v["facts"]
    facts = v["facts"][:-1]  # người duyệt xoá một dòng
    pipeline.approve_research(store, llm, vid, facts, v["angles"][1])
    v = store.get("videos", vid)
    assert v["step"] == 4 and v["status"]["4"] == "gate" and v["script"] and v["qc"]["score_40"]
    assert len(v["facts"]) == len(facts)
    pipeline.save_script(store, llm, vid, v["script"] + ["One more closing thought, honestly."], recheck=True)
    pipeline.approve_script(store, vid)
    pipeline.run_visuals(store, llm, vid)
    v = store.get("videos", vid)
    assert v["status"]["5"] == "gate" and all(s.get("visual") for s in v["scenes"])
    n0 = len(v["scenes"])
    pipeline.edit_scenes(store, vid, "merge", 1)
    assert len(store.get("videos", vid)["scenes"]) == n0 - 1
    pipeline.approve_storyboard(store, llm, vid)
    v = store.get("videos", vid)
    assert v["status"]["6"] == "gate"
    assert "Narrator" in [c["name"] for c in v["cast"]["characters"]]
    assert "ref-narrator" in pipeline.ref_prompts(store, vid)
    pipeline.demo_images(store, vid, "refs")
    assert pipeline.refs_status(store, vid)["missing"] == []
    pipeline.approve_casting(store, vid)
    assert "scene-001" in pipeline.scene_prompts(store, vid)
    with pytest.raises(ValueError):
        pipeline.approve_scenes(store, vid)
    pipeline.demo_images(store, vid, "scenes")
    assert pipeline.scene_prompts(store, vid) == ""
    pipeline.approve_scenes(store, vid)
    assert store.get("videos", vid)["status"]["8"] == "gate"

    if not shutil.which("ffmpeg"):
        return
    pipeline.demo_voice(store, vid)
    v = store.get("videos", vid)
    assert v["voice"]["srt"] == "voice.srt" and v["voice"]["duration"] > 1
    pipeline._set(store, v, 8, "done")
    pipeline.run_package(store, llm, vid, render=True, size=(320, 180), fps=10)
    v = store.get("videos", vid)
    assert v["status"]["9"] == "gate" and v["package"]["mode"] == "do" and v["package"]["mp4"] == "video.mp4"
    d = store.video_dir(vid)
    assert (d / "video.mp4").stat().st_size > 1000 and (d / "bo-roi.zip").exists()

    # Ráp lại giữ mô tả + tag: không được gọi AI lần nữa
    class NoLLM:
        def run(self, *a, **k):
            raise AssertionError("ráp lại không được gọi AI")

    meta = v["package"]["meta"]
    pipeline.run_package(store, NoLLM(), vid, render=False, keep_meta=True)
    assert store.get("videos", vid)["package"]["meta"]["tags"] == meta["tags"]

    # đặt một bản thử làm bản chính → bản chính cũ được giữ lại
    main_bytes = (d / "video.mp4").read_bytes()
    (d / "ban-A.mp4").write_bytes(b"A" * 2000)
    assert pipeline.set_main(store, vid, "ban-A.mp4") == "ban-chinh-cu-1.mp4"
    assert (d / "video.mp4").read_bytes() == b"A" * 2000 and not (d / "ban-A.mp4").exists()
    assert (d / "ban-chinh-cu-1.mp4").read_bytes() == main_bytes
    assert store.get("videos", vid)["package"]["main_from"] == "ban-A.mp4"
    with pytest.raises(ValueError):
        pipeline.set_main(store, vid, "../../ytstudio.db")
    pipeline.finish(store, vid)
    assert "the Byzantine Empire" in store.get("channels", cid)["done_topics"]
    assert channel_flow.next_topics(store.get("channels", cid))[0] != "the Byzantine Empire"


def test_match_upload():
    v = {"cast": {"characters": [{"name": "Old King", "ref": "ref-old-king.png"}], "locations": []}}
    assert pipeline.match_upload("scene-012.png", v) == "scene-012.png"
    assert pipeline.match_upload("Scene_7 (1).jpg", v) == "scene-007.png"
    assert pipeline.match_upload("12.png", v) == "scene-012.png"
    assert pipeline.match_upload("ref-old-king_1.png", v) == "ref-old-king.png"
    assert pipeline.match_upload("random.png", v) is None


def test_errors_are_recorded_for_retry(env):
    store, _ = env
    cid = channel_flow.create_channel(store, "X")
    vid = pipeline.create_video(store, cid, "t")

    class Boom:
        def run(self, *a, **k):
            from ytstudio.llm import LLMError
            raise LLMError("hết quota")

    pipeline.run_async(store, vid, pipeline.run_ideas, store, Boom(), vid, background=False)
    v = store.get("videos", vid)
    assert v["status"]["1"] == "error" and "hết quota" in v["error"]


def test_clean_topic_strips_full_title():
    ch = {"profile": {"phrase": "entire history of"}}
    assert pipeline.clean_topic(ch, "The ENTIRE History of the British Empire") == "the British Empire"
    assert pipeline.clean_topic(ch, "the Byzantine Empire") == "the Byzantine Empire"


def test_scene_prompt_forbids_text_in_image(env):
    """Chữ do AI vẽ hay bị méo — prompt phải cấm mọi dạng chữ trong ảnh."""
    store, llm = env
    cid = channel_flow.create_channel(store, "K")
    ch = store.get("channels", cid)
    channel_flow.set_mode(store, llm, ch, "Toon cổ điển")
    vid = pipeline.create_video(store, cid, "x", minutes=0.5)
    pipeline.run_ideas(store, llm, vid)
    pipeline.approve_idea(store, llm, vid, "x")
    v = store.get("videos", vid)
    pipeline.approve_packaging(store, llm, vid, v["title"], "T", 0)
    v = store.get("videos", vid)
    pipeline.approve_research(store, llm, vid, v["facts"], v["angles"][0])
    pipeline.approve_script(store, vid)
    pipeline.run_visuals(store, llm, vid)
    pipeline.approve_storyboard(store, llm, vid)
    pipeline.demo_images(store, vid, "refs")
    pipeline.approve_casting(store, vid)
    line = pipeline.scene_prompts(store, vid).splitlines()[0].lower()
    for cam in ("no letters", "labels", "map names", "book titles"):
        assert cam in line


def test_delivery_text_is_what_gets_spoken(env):
    store, llm = env
    cid = channel_flow.create_channel(store, "K")
    vid = pipeline.create_video(store, cid, "x", minutes=0.5)
    v = store.get("videos", vid)
    v["title"] = "T"
    v["script"] = ["Câu một dài dòng. Câu hai.", "Câu ba."]
    store.save("videos", v)
    assert pipeline.spoken_paragraphs(store.get("videos", vid)) == v["script"]   # chưa soạn → dùng kịch bản
    pipeline.write_delivery(store, llm, vid)
    v = store.get("videos", vid)
    assert len(v["delivery"]) == 3 and all(l["style"] for l in v["delivery"])
    assert pipeline.spoken_paragraphs(v) == [l["text"] for l in v["delivery"]]


def test_default_pace_is_10s(env):
    """Nhịp 10s ⇒ một nửa số ảnh so với 5s — chỗ quyết định một nửa chi phí video."""
    store, _ = env
    cid = channel_flow.create_channel(store, "K")
    vid = pipeline.create_video(store, cid, "x")
    assert store.get("videos", vid)["pace"] == 10
    paras = ["Câu một. " * 30]
    assert len(media.split_scenes(paras, 10)) < len(media.split_scenes(paras, 5))
