"""Luật kiếm tiền YouTube — phần code đếm được (ytstudio.policy)."""
import datetime

from ytstudio import channel_flow, media, pipeline, policy
from ytstudio.store import Store


def test_signature_goes_right_after_hook_once():
    paras = ["Hook: what if the empire never fell?", "It began in a small town.", "Then war."]
    out = policy.ensure_signature(paras, "Let's rewind the whole thing.")
    assert out[0] == paras[0]                                   # giây đầu vẫn là HOOK
    assert out[1].startswith("Let's rewind the whole thing.")
    assert policy.ensure_signature(out, "Let's rewind the whole thing.") == out   # không chèn hai lần
    assert policy.ensure_signature(paras, "") == paras


def test_overlap_catches_reused_passages():
    a = "the founder made a choice and that choice shaped the next hundred years of the empire"
    assert policy.overlap(a, "intro. " + a + " outro.") == 1.0
    assert policy.overlap(a, "a completely different story about ships and storms at sea") == 0.0


def _channel(store, **profile):
    cid = channel_flow.create_channel(store, "K")
    ch = store.get("channels", cid)
    ch["profile"].update(profile)
    store.save("channels", ch)
    return cid


def test_similar_videos_ignores_signature_line(tmp_path):
    store = Store(tmp_path)
    sig = "Let's rewind the whole thing."
    cid = _channel(store, anti_clone={"signature_line": sig, "thumbnail_color_motif": "", "citation_style": ""})
    body = "The founder made a choice, and that choice shaped the next hundred years of the empire in ways few saw."
    v1 = pipeline.create_video(store, cid, "A")
    v2 = pipeline.create_video(store, cid, "B")
    v3 = pipeline.create_video(store, cid, "C")
    for vid, script in ((v1, ["Hook about Rome.", f"{sig} {body}"]),
                        (v2, ["A totally new opening about ships.", f"{sig} {body}"]),
                        (v3, ["Storms hit the northern coast in winter.", f"{sig} Sailors waited for spring."])):
        v = store.get("videos", vid)
        v["script"] = script
        store.save("videos", v)
    sim = policy.similar_videos(store, v2)
    assert [x["id"] for x in sim] == [v1] and sim[0]["body"] >= 50
    assert policy.similar_videos(store, v3) == []               # chỉ chung câu chữ ký thì không tính là lặp
    assert any(c["level"] == "g" and "Câu chữ ký" in c["text"] for c in policy.checklist(store, v3))
    v = store.get("videos", v3)
    v["script"] = ["Hook.", "No signature here."]
    store.save("videos", v)
    assert any("chưa có câu chữ ký" in c["text"] for c in policy.checklist(store, v3))


def test_ai_persona_on_sensitive_topic_is_flagged(tmp_path):
    store = Store(tmp_path)
    ch = store.get("channels", _channel(store, niche="personal finance tips"))
    assert policy.persona_risk(ch) is None                      # không có người dẫn AI → được
    ch["profile"]["narrator"]["enabled"] = True
    assert "tài chính" in policy.persona_risk(ch) or "finance" in policy.persona_risk(ch)
    assert any("persona" in m for _, m in channel_flow.missing(ch))
    ch["profile"]["niche"] = "ancient history"
    assert policy.persona_risk(ch) is None


def test_checklist_disclosure_and_pacing(tmp_path):
    store = Store(tmp_path)
    cid = _channel(store, mode="Điện ảnh")
    old = pipeline.create_video(store, cid, "old")
    v = store.get("videos", old)
    v["finished_at"] = (datetime.date.today() - datetime.timedelta(days=2)).isoformat()
    store.save("videos", v)
    vid = pipeline.create_video(store, cid, "new")
    checks = policy.checklist(store, vid)
    assert any(c["level"] == "r" and "Altered or synthetic" in c["text"] for c in checks)
    assert any("2 ngày" in c["text"] for c in checks)

    ch = store.get("channels", cid)
    ch["profile"]["mode"] = "Toon cổ điển"
    store.save("channels", ch)
    assert any(c["level"] == "g" and "không bắt buộc" in c["text"] for c in policy.checklist(store, vid))


def test_motion_plan_varies_and_never_repeats_back_to_back():
    shots = ["wide", "wide", "close", "close", "detail", "detail", "medium", "top-down"] * 5
    scenes = [{"n": i + 1, "shot": s} for i, s in enumerate(shots)]
    plan = media.motion_plan(scenes)
    assert all(a != b for a, b in zip(plan, plan[1:]))
    assert len(set(plan)) >= 4
    assert plan == media.motion_plan(scenes)                    # tất định: dựng lại ra y như cũ
