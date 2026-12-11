"""Kiểm giọng TTS bằng Whisper: chép lời (có mốc từng từ) → so từng từ với bản đọc.
In chỗ lệch ≥2 từ và chỗ nghe thấy chữ của LỜI CHỈ ĐẠO (Gemini đọc to chỉ đạo = LEAK).

  python3 stt_check.py VOICE.mp3 DELIVERY.json OUTDIR
    DELIVERY.json = list [{text, style}] (lấy bằng: ytapp.py dump VID delivery > delivery.json)
    OUTDIR/<tên mp3>.json = kết quả Whisper (dùng lại cho captions.py)
"""
import difflib, json, os, re, subprocess, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
WHISPER = HERE / ".stt/bin/mlx_whisper"
norm = lambda t: re.findall(r"[a-z0-9]+", t.lower().replace("’", "'").replace("'", ""))


def transcribe(mp3, out):
    js = Path(out) / (Path(mp3).stem + ".json")
    if not js.exists() or js.stat().st_mtime < Path(mp3).stat().st_mtime:
        subprocess.run([str(WHISPER), mp3, "--model", "mlx-community/whisper-small.en-mlx", "--language", "en",
                        "--output-format", "json", "--output-dir", str(out), "--word-timestamps", "True"],
                       check=True, capture_output=True)
    return json.loads(js.read_text())


def main():
    mp3, deliv, out = sys.argv[1:4]
    os.makedirs(out, exist_ok=True)
    d = transcribe(mp3, out)
    hyp, ht = [], []
    for s in d["segments"]:
        for w in s.get("words", []):
            for x in norm(w["word"]):
                hyp.append(x); ht.append(w["start"])
    dl = json.load(open(deliv))
    ref = norm(" ".join(l["text"] for l in dl))
    leak = set(w for l in dl for w in norm(l.get("style", ""))) - set(ref)
    sm = difflib.SequenceMatcher(None, ref, hyp, autojunk=False)
    print("ref", len(ref), "hyp", len(hyp), "ratio", round(sm.ratio(), 4))
    n_issue = 0
    for op, i1, i2, j1, j2 in sm.get_opcodes():
        if op == "equal":
            continue
        n = max(i2 - i1, j2 - j1); lk = [w for w in hyp[j1:j2] if w in leak]
        if n >= 2 or lk:
            n_issue += 1
            t = ht[min(j1, len(ht) - 1)]
            print(f"{int(t // 60)}:{t % 60:04.1f}", op, "| ref:", " ".join(ref[i1:i2]), "| heard:", " ".join(hyp[j1:j2]),
                  "| LEAK" if lk else "")
    print("issues", n_issue, "(tên riêng nước ngoài Whisper viết khác chính tả là bình thường — nghe lại đoạn đó)")


if __name__ == "__main__":
    main()
