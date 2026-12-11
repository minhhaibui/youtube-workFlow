"""Dựng data/videos/N/captions.srt ĐÚNG NGAY TỪ ĐẦU (bài học video 1: mất 4 vòng render mới khớp):
mỗi câu 1 phụ đề, câu dài tách sẵn bằng đúng thuật toán app (split_long_cues) để MỖI PHẦN có mốc thật
từ Whisper, rồi dời mốc bắt đầu tới lúc giọng vang lên (hết khoảng lặng, silencedetect −40 dB / 80 ms).
KHÔNG đụng voice.srt (mốc cảnh — đổi là Claude vẽ lại hết).

  cd app && uv run python ../tools/video/captions.py VID WHISPER.json [OUT.srt]   (mặc định ghi data/videos/VID/captions.srt)
"""
import difflib, json, re, subprocess, sys

from ytstudio import hyperframes as H, media, pipeline
from ytstudio.store import Store

norm = lambda t: re.findall(r"[a-z0-9]+", t.lower().replace("’", "'").replace("'", ""))


def silences(mp3):
    out = subprocess.run(["ffmpeg", "-hide_banner", "-i", str(mp3), "-af", "silencedetect=noise=-40dB:d=0.08", "-f", "null", "-"],
                         capture_output=True, text=True).stderr
    sil, cur = [], None
    for k, v in re.findall(r"silence_(start|end): ([0-9.]+)", out):
        if k == "start":
            cur = float(v)
        elif cur is not None:
            sil.append((cur, float(v))); cur = None
    return sil


def main():
    vid, wjson = int(sys.argv[1]), sys.argv[2]
    s = Store(); v = s.get("videos", vid); d = s.video_dir(vid)
    W = json.load(open(wjson))
    hyp, hs = [], []
    for sg in W["segments"]:
        for w in sg.get("words", []):
            for x in norm(w["word"]):
                hyp.append(x); hs.append(w["start"])
    text = " ".join(pipeline.spoken_paragraphs(v)).replace("\n\n", " ")
    sents = []
    for snt in media.sentences(text):
        pos = 0
        for m in H._SENT_END.finditer(snt):
            sents.append(snt[pos:m.end()].strip()); pos = m.end()
        sents.append(snt[pos:].strip())
    parts = [c["text"] for snt in sents if snt for c in H.split_long_cues([{"start": 0.0, "end": 1.0, "text": snt}])]
    # tách lặp tới khi ổn định: phần tách lần 1 có thể vẫn > 2 dòng (video 3: câu trích có "... " → phần sau 116 ký tự)
    for _ in range(5):
        again = [c["text"] for p in parts for c in H.split_long_cues([{"start": 0.0, "end": 1.0, "text": p}])]
        if again == parts:
            break
        parts = again
    ref, owner = [], []
    for i, p in enumerate(parts):
        for x in norm(p):
            ref.append(x); owner.append(i)
    rt = [None] * len(ref)
    for a, b, n in difflib.SequenceMatcher(None, ref, hyp, autojunk=False).get_matching_blocks():
        for k in range(n):
            rt[a + k] = hs[b + k]
    dur = media.audio_duration(d / "voice.mp3")
    starts = []
    for i in range(len(parts)):
        ks = [k for k, o in enumerate(owner) if o == i]
        starts.append(next((rt[k] - 0.3 * j for j, k in enumerate(ks) if rt[k] is not None), None))
    for i in range(len(parts)):
        if starts[i] is None:
            p = max([k for k in range(i) if starts[k] is not None], default=None)
            q = min([k for k in range(i + 1, len(parts)) if starts[k] is not None], default=None)
            starts[i] = ((starts[p] if p is not None else 0.0) + (starts[q] if q is not None else dur)) / 2
    # dời tới lúc giọng vang lên
    sil = silences(d / "voice.mp3"); moved = 0
    for i in range(1, len(starts)):
        t = starts[i]
        for s0, e0 in sil:
            if s0 - 0.15 <= t < e0 and e0 - t < 2.5:
                if e0 - 0.05 - t > 0.05:
                    starts[i] = e0 - 0.05; moved += 1
                break
        starts[i] = max(starts[i], starts[i - 1] + 0.4)
    cues = [{"start": round(0.0 if i == 0 else starts[i], 3), "end": round(starts[i + 1] if i + 1 < len(parts) else dur, 3),
             "text": t} for i, t in enumerate(parts)]
    out_path = sys.argv[3] if len(sys.argv) > 3 else d / "captions.srt"
    open(out_path, "w", encoding="utf-8").write(media.write_srt(cues))
    out = H.split_long_cues(cues)
    print(json.dumps({"captions": len(cues), "after_app_split": len(out), "moved_to_onset": moved,
                      "untimed_words": sum(1 for x in rt if x is None),
                      "mid_sentence_ending_on_function_word": [x["text"] for x in out if not re.search(r"[.?!]['’”\"]?$", x["text"].strip())
                                                          and H._FUNC_END.search(x["text"].rstrip(",;:"))],
                      "shortest": sorted((round(c["end"] - c["start"], 2), c["text"][:30]) for c in out)[:4]},
                     ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
