"""Nhận diện kênh: ảnh đại diện + ảnh bìa + handle, lưu trong data/channel-brand/<id>/.

Ảnh do người/agent vẽ (không AI) rồi nạp vào đây; app kiểm kích thước theo chuẩn YouTube,
cho chọn một ảnh làm bản chính, và giữ checklist việc phải tự làm trên YouTube."""
from __future__ import annotations

import re
from io import BytesIO
from pathlib import Path

KINDS = ("avatar", "banner", "preview")
# chuẩn YouTube (2026): ảnh đại diện 800×800 (hiện tròn, nhỏ tới ~40 px); ảnh bìa 2560×1440, ≤ 6 MB,
# vùng an toàn luôn hiện trên mọi thiết bị 1546×423 ở giữa
SPEC = {
    "avatar": {"size": (800, 800), "min": (98, 98), "max_mb": 4},
    "banner": {"size": (2560, 1440), "min": (2048, 1152), "max_mb": 6, "safe": (1546, 423)},
}
YT_TASKS = [
    ("channel", "Tạo kênh bằng Gmail riêng của kênh"),
    ("handle", "Đặt handle @ đúng như ở trên"),
    ("avatar", "Tải ảnh đại diện (ảnh chính)"),
    ("banner", "Tải ảnh bìa (ảnh chính)"),
    ("about", "Viết mô tả kênh (tab Hồ sơ)"),
    ("verify", "Xác minh số điện thoại (mở video > 15 phút, thumbnail tuỳ chỉnh)"),
]


def brand_dir(store, cid: int) -> Path:
    p = store.dir / "channel-brand" / str(cid)
    p.mkdir(parents=True, exist_ok=True)
    return p


def data(ch: dict) -> dict:
    b = ch.setdefault("branding", {})
    b.setdefault("handle", "")
    b.setdefault("avatar", "")
    b.setdefault("banner", "")
    b.setdefault("yt_done", {})
    return b


def kind_of(name: str) -> str:
    n = name.lower()
    return "preview" if "preview" in n else "banner" if n.startswith("banner") else "avatar"


def _info(p: Path) -> dict:
    from PIL import Image

    with Image.open(p) as im:
        w, h = im.size
    k = kind_of(p.name)
    return {"name": p.name, "kind": k, "w": w, "h": h, "mb": round(p.stat().st_size / 1_048_576, 2),
            "issues": check(k, w, h, p.stat().st_size)}


def check(kind: str, w: int, h: int, nbytes: int) -> list[str]:
    """Lệch chuẩn YouTube → danh sách cảnh báo (rỗng = đạt)."""
    s = SPEC.get(kind)
    if not s:
        return []
    out = []
    if w < s["min"][0] or h < s["min"][1]:
        out.append(f"nhỏ hơn mức tối thiểu {s['min'][0]}×{s['min'][1]}")
    if kind == "avatar" and w != h:
        out.append("không vuông — YouTube sẽ cắt thành hình tròn")
    if kind == "banner" and abs(w / h - 16 / 9) > 0.01:
        out.append("không đúng tỷ lệ 16:9")
    if nbytes > s["max_mb"] * 1_048_576:
        out.append(f"nặng hơn {s['max_mb']} MB")
    return out


def assets(store, ch: dict) -> dict:
    d = brand_dir(store, ch["id"])
    files = sorted(p for p in d.iterdir() if p.suffix.lower() in (".png", ".jpg", ".jpeg"))
    out = {k: [] for k in KINDS}
    for p in files:
        i = _info(p)
        out[i["kind"]].append(i)
    return out


def _safe_name(filename: str, kind: str) -> str:
    stem = re.sub(r"[^a-z0-9-]+", "-", Path(filename).stem.lower()).strip("-") or kind
    if kind != "preview" and not stem.startswith(kind):
        stem = f"{kind}-{stem}"
    if kind == "preview" and "preview" not in stem:
        stem = f"{stem}-preview"
    return stem + ".png"


def save(store, ch: dict, kind: str, filename: str, raw: bytes) -> str:
    """Nạp một ảnh (PNG/JPG) → lưu PNG trong thư mục nhận diện của kênh. Trả tên file."""
    from PIL import Image

    if kind not in KINDS:
        raise ValueError("Loại ảnh không hợp lệ.")
    try:
        im = Image.open(BytesIO(raw))
        im.load()
    except Exception as e:  # noqa: BLE001
        raise ValueError(f"Không đọc được ảnh: {e}") from e
    name = _safe_name(filename, kind)
    d = brand_dir(store, ch["id"])
    im.save(d / name, "PNG", optimize=True)
    b = data(ch)
    if kind in ("avatar", "banner") and not b[kind]:
        b[kind] = name
    store.save("channels", ch)
    return name


def set_main(store, ch: dict, kind: str, name: str) -> None:
    if kind not in ("avatar", "banner"):
        raise ValueError("Chỉ chọn ảnh chính cho ảnh đại diện hoặc ảnh bìa.")
    if not (brand_dir(store, ch["id"]) / name).exists() or kind_of(name) != kind:
        raise ValueError(f"Không thấy {name}.")
    data(ch)[kind] = name
    store.save("channels", ch)


def delete(store, ch: dict, name: str) -> None:
    p = (brand_dir(store, ch["id"]) / name).resolve()
    if p.parent != brand_dir(store, ch["id"]).resolve() or not p.exists():
        raise ValueError(f"Không thấy {name}.")
    p.unlink()
    b = data(ch)
    for k in ("avatar", "banner"):
        if b[k] == name:
            b[k] = ""
    store.save("channels", ch)


def update(store, ch: dict, handle: str | None = None, done: dict | None = None) -> None:
    b = data(ch)
    if handle is not None:
        h = handle.strip()
        b["handle"] = ("@" + h.lstrip("@")) if h else ""
    if done is not None:
        b["yt_done"] = {k: bool(done.get(k)) for k, _ in YT_TASKS}
    store.save("channels", ch)
