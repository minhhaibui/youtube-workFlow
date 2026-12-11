"""Điều khiển app ytstudio (http://127.0.0.1:8765) từ dòng lệnh — dùng trong workflow làm video.

  python3 ytapp.py status VID                 # bước hiện tại, trạng thái, lỗi
  python3 ytapp.py wait VID [giây]            # chờ tới khi bước hiện tại hết 'running'
  python3 ytapp.py wait-step VID STEP [giây]  # chờ tới khi video tới bước STEP (hoặc lỗi)
  python3 ytapp.py act VID a=... k=v ...      # POST /videos/VID/act ; k=@file đọc giá trị từ file
  python3 ytapp.py new CID "topic" MINUTES    # tạo video mới trong kênh CID
  python3 ytapp.py photo VID N FILE "credit"  # nạp ảnh thật cho cảnh N
  python3 ytapp.py dump VID [key]             # in JSON bản ghi video (hoặc một khoá)
"""
import json, sqlite3, subprocess, sys, time, urllib.error, urllib.parse, urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
DB = ROOT / "app/data/ytstudio.db"
URL = "http://127.0.0.1:8765"


def get(vid):
    row = sqlite3.connect(DB).execute("select data from videos where id=?", (int(vid),)).fetchone()
    if not row:
        sys.exit(f"không có video {vid}")
    return json.loads(row[0])


class _NoRedir(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *a, **k):
        return None


def post(path, fields):
    req = urllib.request.Request(URL + path, data=urllib.parse.urlencode(fields).encode(), method="POST")
    try:
        urllib.request.build_opener(_NoRedir).open(req)
        return ""
    except urllib.error.HTTPError as e:
        loc = urllib.parse.unquote(e.headers.get("location", ""))
        if "err=" in loc:
            sys.exit("LỖI app: " + loc.split("err=", 1)[1][:800])
        return loc


def status(vid):
    v = get(vid)
    st = v["status"][str(v["step"])]
    return v, st


def main():
    cmd, *a = sys.argv[1:] or ["-h"]
    if cmd == "status":
        v, st = status(a[0])
        print(json.dumps({"step": v["step"], "status": st, "error": (v.get("error") or "")[:800],
                          "title": v.get("title"), "topic": v.get("topic")}, ensure_ascii=False))
    elif cmd == "wait":
        end = time.time() + float(a[1] if len(a) > 1 else 3000)
        while True:
            v, st = status(a[0])
            if st != "running" or time.time() > end:
                break
            time.sleep(10)
        print(json.dumps({"step": v["step"], "status": st, "error": (v.get("error") or "")[:800]}, ensure_ascii=False))
    elif cmd == "wait-step":
        want = int(a[1]); end = time.time() + float(a[2] if len(a) > 2 else 3000)
        while True:
            v, st = status(a[0])
            if v["step"] >= want and st != "running" or v.get("error") or time.time() > end:
                break
            time.sleep(10)
        print(json.dumps({"step": v["step"], "status": st, "error": (v.get("error") or "")[:800]}, ensure_ascii=False))
    elif cmd == "act":
        fields = {}
        for kv in a[1:]:
            k, val = kv.split("=", 1)
            fields[k] = Path(val[1:]).read_text(encoding="utf-8") if val.startswith("@") else val
        post(f"/videos/{a[0]}/act", fields)
        print("ok", fields.get("a"))
    elif cmd == "new":
        loc = post(f"/channels/{a[0]}/videos", {"topic": a[1], "minutes": a[2]})
        print(loc)
    elif cmd == "photo":
        r = subprocess.run(["curl", "-s", "-o", "/dev/null", "-w", "%{redirect_url}", "-F", "kind=photo", "-F", f"n={a[1]}",
                            "-F", f"file=@{a[2]}", "-F", f"credit={a[3]}", f"{URL}/videos/{a[0]}/upload"],
                           capture_output=True, text=True)
        if "err=" in r.stdout:
            sys.exit("LỖI app: " + urllib.parse.unquote(r.stdout.split("err=", 1)[1]))
        print("ok photo", a[1])
    elif cmd == "dump":
        v = get(a[0])
        print(json.dumps(v.get(a[1]) if len(a) > 1 else v, ensure_ascii=False, indent=1))
    else:
        print(__doc__)


if __name__ == "__main__":
    main()
