import shutil

import pytest

from ytstudio import media

SCRIPT = [
    "What if the empire never fell? Stick around. The ending is honestly strange.",
    "It started with one small city. Nobody expected much from it. Then came the roads, the taxes, and the army.",
]


def test_split_scenes_keeps_all_text_and_numbers_scenes():
    sc = media.split_scenes(SCRIPT, pace_s=5, min_s=4)
    assert [s["n"] for s in sc] == list(range(1, len(sc) + 1))
    assert " ".join(s["text"] for s in sc) == " ".join(SCRIPT)   # không mất chữ nào
    assert all(s["est_s"] <= 5 * 1.6 or len(media.sentences(s["text"])) == 1 for s in sc)


def test_split_scene_text_halves():
    a, b = media.split_scene_text("One two three. Four five six. Seven eight nine. Ten.")
    assert a and b and a.endswith(".")


def test_srt_roundtrip():
    cues = [{"start": 0, "end": 1.5, "text": "Hello"}, {"start": 1.5, "end": 3.25, "text": "World"}]
    parsed = media.parse_srt(media.write_srt(cues))
    assert parsed == cues


def test_align_with_srt_is_measured_and_without_is_estimated():
    scenes = media.split_scenes(SCRIPT, pace_s=5)
    text = " ".join(s["text"] for s in scenes)
    cues = media.estimate_srt(media.sentences(text), 20.0)
    got, mode = media.align_scenes([dict(s) for s in scenes], cues, 20.0)
    assert mode == "do" and got[0]["start"] == 0 and got[-1]["end"] == 20.0
    assert all(a["end"] == b["start"] for a, b in zip(got, got[1:]))
    got2, mode2 = media.align_scenes([dict(s) for s in scenes], None, 20.0)
    assert mode2 == "nham"
    bad_cues = [{"start": 0, "end": 20, "text": "totally different short text"}]
    assert media.align_scenes([dict(s) for s in scenes], bad_cues, 20.0)[1] == "nham"


def test_ai_voice_stats():
    s = media.ai_voice_stats("Honestly this is it — and actually it works. " * 5, minutes=1)
    assert s["dash_per_min"] == 5 and not s["dash_ok"]


def test_thumbnail_and_placeholder(tmp_path):
    bg = media.placeholder_image(tmp_path / "bg.png", "Scene 1", "a map", size=(640, 360))
    th = media.compose_thumbnail(tmp_path / "t.jpg", "Đế chế sụp đổ?", bg, {"text_color": "#ffcc00"})
    assert th.exists() and th.stat().st_size > 1000


@pytest.mark.skipif(not shutil.which("ffmpeg"), reason="ffmpeg missing")
def test_demo_tts_and_render(tmp_path):
    scenes = media.split_scenes(SCRIPT, pace_s=5)
    mp3 = media.demo_tts(" ".join(SCRIPT), tmp_path / "v.mp3")
    dur = media.audio_duration(mp3)
    assert dur > 1
    scenes, mode = media.align_scenes(scenes, None, dur)
    imgs = {s["n"]: media.placeholder_image(tmp_path / f"s{s['n']}.png", f"Scene {s['n']}", s["text"], size=(320, 180))
            for s in scenes}
    srt = tmp_path / "v.srt"
    srt.write_text(media.write_srt([{"start": s["start"], "end": s["end"], "text": s["text"]} for s in scenes]))
    out = media.render_video(scenes, imgs, mp3, srt, tmp_path / "out.mp4", size=(320, 180), fps=12)
    assert abs(media.audio_duration(out) - dur) < 1.0


def test_scene_lengths_land_in_range_and_vary():
    """Nhịp 8-10s: phần lớn cảnh nằm trong khoảng, và độ dài phải LỆCH nhau (không đều tăm tắp)."""
    para = ("The empire held for centuries. Nobody expected that. Then came the roads and the taxes. "
            "A single coin carried the whole system. It worked for a surprisingly long time. "
            "Then the silver ran thin, and everything that followed came from that one crack. ") * 4
    sc = media.split_scenes([para], pace_s=10, min_s=8)
    lens = [s["est_s"] for s in sc]
    assert all(6 <= x <= 12 for x in lens)      # bám quanh khoảng 8-10
    assert sum(8 <= x <= 10 for x in lens) >= len(lens) * 0.5
    assert len(set(lens)) >= 2 and max(lens) - min(lens) >= 0.4   # lệch nhau, không đều tăm tắp


def test_short_tail_scene_is_merged_not_left_alone():
    sc = media.split_scenes(["Một câu dài vừa đủ cho một cảnh tám giây ở đây. Ngắn."], pace_s=10, min_s=8)
    assert len(sc) == 1 and "Ngắn." in sc[0]["text"]


def test_long_scene_kept_instead_of_fragmenting():
    """Nhịp 8-10s nhưng CO GIÃN: đoạn 12s để nguyên một cảnh, không cắt thành 6+6."""
    doan = ("The empire had already survived three sieges and a plague that emptied half the capital. "
            "What finally broke it was not an army but a crack in its own currency, spreading quietly.")
    sc = media.split_scenes([doan], pace_s=10, min_s=8)
    assert len(sc) == 1 and 11 <= sc[0]["est_s"] <= 13
    assert not sc[0]["too_long"]                       # trong mức co giãn → không tô vàng
    dai = media.split_scenes([doan + " " + doan], pace_s=10, min_s=8)
    assert len(dai) == 2 and all(x["est_s"] <= 13 for x in dai)   # dài gấp đôi thì mới cắt


def test_no_long_scene_next_to_tiny_scene():
    """Không được để cảnh dài đứng cạnh cảnh vụn — lỗi của cách cắt tham lam."""
    paras = ["Câu đầu tiên khá dài để chiếm gần hết ngân sách của một cảnh tám giây ở đây. Câu ngắn.",
             "Một đoạn khác cũng dài tương tự như đoạn phía trên để kiểm tra việc chia cảnh. Ngắn nữa."]
    lens = [s["est_s"] for s in media.split_scenes(paras, pace_s=10, min_s=8)]
    for a, b in zip(lens, lens[1:]):
        assert not (a > 11 and b < 3), f"cảnh {a}s đứng cạnh cảnh {b}s"
