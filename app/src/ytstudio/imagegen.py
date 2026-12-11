"""Làn vẽ ảnh tự động qua Gemini API (Nano Banana / Imagen).

Cùng dòng model mà Google Flow dùng bên dưới, nhưng gọi được hàng loạt:
ảnh gốc vẽ trước, rồi mỗi cảnh đính ảnh gốc làm tham chiếu để giữ nhân vật.
"""
from __future__ import annotations

import base64
import os
import pathlib
from dataclasses import dataclass

import httpx

API = "https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent"

MODELS = {
    "gemini-3.1-flash-image": ("Nano Banana 2 — cân bằng, nhận ảnh tham chiếu", 0.04),
    "gemini-3.1-flash-lite-image": ("Nano Banana 2 Lite — rẻ & nhanh nhất", 0.02),
    "gemini-3-pro-image": ("Nano Banana Pro — giữ nhân vật chuẩn nhất, cho thumbnail", 0.13),
    "gemini-2.5-flash-image": ("Nano Banana (đời cũ)", 0.04),
}
# Ảnh càng to càng nhiều token ⇒ càng đắt. Hệ số đo từ lượt chạy thật.
SIZE_FACTOR = {"1K": 1.0, "2K": 3.0, "4K": 6.0}
DEFAULT_MODEL = "gemini-3.1-flash-image"
DEFAULT_SIZE = "1K"
USD_VND = 26_000


class ImageError(RuntimeError):
    pass


class RateLimited(ImageError):
    """429 — quá nhanh hoặc hết hạn mức. Gọi lại được sau khi chờ."""

    def __init__(self, retry_after: str = ""):
        self.retry_after = retry_after
        super().__init__("Gemini giới hạn tốc độ (429)" + (f", thử lại sau {retry_after}s" if retry_after else ""))


def key_from_env(dotenv: pathlib.Path | None = None) -> str:
    """Đọc KEYAI trong app/.env (hoặc biến môi trường KEYAI / GEMINI_API_KEY)."""
    for name in ("KEYAI", "GEMINI_API_KEY", "GOOGLE_API_KEY"):
        if os.environ.get(name):
            return os.environ[name].strip()
    p = dotenv or pathlib.Path(__file__).resolve().parents[2] / ".env"
    if p.exists():
        for line in p.read_text(encoding="utf-8").splitlines():
            if line.strip().startswith("#") or "=" not in line:
                continue
            k, v = line.split("=", 1)
            if k.strip() in ("KEYAI", "GEMINI_API_KEY", "GOOGLE_API_KEY"):
                return v.strip().strip('"').strip("'")
    return ""


@dataclass
class GeminiImages:
    api_key: str
    model: str = DEFAULT_MODEL
    size: str = DEFAULT_SIZE
    client: httpx.Client | None = None

    def cost_per_image(self) -> float:
        """Ước tính $/ảnh theo model + kích thước (ảnh tham chiếu gửi kèm làm tăng thêm chút)."""
        return round(MODELS.get(self.model, (None, 0.04))[1] * SIZE_FACTOR.get(self.size, 1.0), 3)

    last_usage: dict | None = None

    def generate(self, prompt: str, refs: list[bytes] | None = None, aspect: str = "16:9") -> bytes:
        if not self.api_key:
            raise ImageError("Chưa có key Gemini — thêm ở Cài đặt, hoặc đặt KEYAI trong app/.env.")
        parts: list[dict] = [{"text": prompt}]
        for data in (refs or [])[:3]:  # API nhận tối đa 3 ảnh tham chiếu
            parts.append({"inlineData": {"mimeType": "image/png", "data": base64.b64encode(data).decode()}})
        body = {"contents": [{"parts": parts}],
                "generationConfig": {"responseModalities": ["IMAGE"],
                                     "imageConfig": {"aspectRatio": aspect, "imageSize": self.size}}}
        http = self.client or httpx.Client(timeout=300)
        r = http.post(API.format(model=self.model), headers={"x-goog-api-key": self.api_key,
                                                             "Content-Type": "application/json"}, json=body)
        if r.status_code == 403:
            raise ImageError(
                "Google từ chối key (403): project chưa được phép sinh nội dung. Kiểm tra theo thứ tự — "
                "① tài khoản Workspace có thể bị admin chặn AI Studio (thử Gmail cá nhân) · "
                "② bật thanh toán cho project của key · ③ tạo key mới bằng 'Create API key in new project'.")
        if r.status_code == 429:
            raise RateLimited(r.headers.get("retry-after") or "")
        if r.status_code >= 400:
            raise ImageError(f"Gemini lỗi {r.status_code}: {r.text[:300]}")
        data = r.json()
        self.last_usage = data.get("usageMetadata") or {}
        cands = data.get("candidates") or []
        if not cands:
            raise ImageError(f"Gemini không trả ảnh: {str(data.get('promptFeedback') or data)[:300]}")
        for p in cands[0].get("content", {}).get("parts", []):
            blob = p.get("inlineData") or p.get("inline_data")
            if blob and blob.get("data"):
                return base64.b64decode(blob["data"])
        reason = cands[0].get("finishReason", "")
        raise ImageError(f"Gemini không trả ảnh (finishReason={reason}) — sửa mô tả cảnh rồi vẽ lại."
                         if reason else "Gemini không trả ảnh.")

    def check(self) -> str:
        """Gọi thử 1 ảnh nhỏ để kiểm tra key."""
        self.generate("A simple flat vector icon of a green check mark on white background. No text.", aspect="1:1")
        tok = (self.last_usage or {}).get("totalTokenCount")
        return (f"{self.model} vẽ được ({MODELS.get(self.model, ('?', 0))[0]})"
                + (f" · {tok} token cho ảnh thử" if tok else ""))


def spent_today(store) -> int:
    """Tiền Gemini đã tiêu hôm nay (đồng) — ảnh + giọng chung một trần."""
    import datetime

    return int(store.get_setting("spend_" + datetime.date.today().isoformat(), "0") or 0)


def add_spend(store, vnd: int) -> None:
    import datetime

    k = "spend_" + datetime.date.today().isoformat()
    store.set_setting(k, str(spent_today(store) + int(vnd)))


def daily_cap(store) -> int:
    return int(store.get_setting("image_daily_cap", "100000") or 0)


def check_cap(store, vnd_next: int, what: str = "vẽ ảnh") -> None:
    cap = daily_cap(store)
    if cap and spent_today(store) + vnd_next > cap:
        vnd = lambda n: f"{n:,}".replace(",", ".")  # noqa: E731
        raise ImageError(f"Chạm trần chi Gemini hôm nay ({what} cần ~{vnd(vnd_next)}đ): đã tiêu ~{vnd(spent_today(store))}đ / trần {vnd(cap)}đ. "
                         "Đổi trần ở Cài đặt, hoặc để mai chạy tiếp.")


def generate_retry(gen: "GeminiImages", prompt: str, refs, tries: int = 3) -> bytes:
    """429 thì chờ rồi thử lại — chạy nhiều luồng dễ chạm giới hạn tốc độ."""
    import time

    for i in range(tries):
        try:
            return gen.generate(prompt, refs)
        except RateLimited as e:
            if i == tries - 1:
                raise ImageError("Hết hạn mức hoặc bị giới hạn tốc độ liên tục (429) — "
                                 "giảm số luồng ở Cài đặt, hoặc chờ rồi bấm vẽ tiếp.") from e
            wait = float(e.retry_after or 0) or 5 * (i + 1)
            time.sleep(min(wait, 60))
    raise ImageError("Không vẽ được.")


def workers(store) -> int:
    return max(1, min(8, int(store.get_setting("image_workers", "3") or 3)))


def make(store) -> GeminiImages | None:
    key = store.get_setting("gemini_api_key") or key_from_env()
    if not key or store.get_setting("image_provider", "gemini") == "none":
        return None
    return GeminiImages(key, store.get_setting("image_model") or DEFAULT_MODEL,
                        store.get_setting("image_size") or DEFAULT_SIZE)
