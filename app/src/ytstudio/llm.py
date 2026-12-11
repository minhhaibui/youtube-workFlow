"""LLM layer. `ClaudeLLM` calls the Messages API with structured outputs;
`FakeLLM` returns deterministic data built from the task context so the whole
workflow can run and be tested without an API key ("demo mode")."""
from __future__ import annotations

import base64
import json
import os
import shutil
import subprocess
import tempfile
from pathlib import Path
from typing import Any, Callable, Protocol, TypeVar

from pydantic import BaseModel, ValidationError

T = TypeVar("T", bound=BaseModel)

DEFAULT_MODEL = "claude-opus-5"


class LLMError(RuntimeError):
    pass


class LLM(Protocol):
    name: str

    def run(self, task: str, schema: type[T], system: str, prompt: str, ctx: dict,
            images: list[tuple[bytes, str]] | None = None, effort: str = "medium") -> T: ...


class ClaudeLLM:
    name = "claude"

    def __init__(self, api_key: str, model: str = DEFAULT_MODEL, base_url: str | None = None):
        import anthropic

        self._anthropic = anthropic
        self.client = anthropic.Anthropic(api_key=api_key, base_url=base_url or None, max_retries=3)
        self.model = model
        self.official = not base_url or "anthropic.com" in base_url

    def run(self, task, schema, system, prompt, ctx, images=None, effort="medium"):
        content: list[dict[str, Any]] = []
        for data, media_type in images or []:
            content.append({"type": "image", "source": {
                "type": "base64", "media_type": media_type, "data": base64.standard_b64encode(data).decode()}})
        content.append({"type": "text", "text": prompt})
        kwargs: dict[str, Any] = dict(
            model=self.model,
            max_tokens=16000,
            system=system,
            messages=[{"role": "user", "content": content}],
            output_format=schema,
            output_config={"effort": effort},
        )
        if self.official:
            # Server-side refusal fallback: re-runs a declined request on Anthropic's
            # recommended fallback model inside the same call.
            kwargs.update(betas=["server-side-fallback-2026-07-01"], fallbacks="default")
        try:
            raw = self.client.beta.messages.with_raw_response.parse(**kwargs)
            # Check stop_reason on the raw body first: a refused or truncated reply is not
            # valid JSON, and parse() would raise a validation error that hides the reason.
            stop = raw.http_response.json().get("stop_reason")
            if stop == "refusal":
                raise LLMError("Claude từ chối yêu cầu này (refusal) — sửa chủ đề/mô tả rồi thử lại.")
            if stop == "max_tokens":
                raise LLMError("Kết quả quá dài, bị cắt (max_tokens) — rút ngắn thời lượng video.")
            resp = raw.parse()
        except ValidationError as e:
            raise LLMError(f"Claude trả JSON không khớp schema: {e.errors()[0].get('msg')}") from e
        except self._anthropic.AuthenticationError as e:
            raise LLMError("API key Claude không hợp lệ — kiểm tra ở Cài đặt.") from e
        except self._anthropic.RateLimitError as e:
            raise LLMError("Claude đang giới hạn tốc độ (429) — thử lại sau ít phút.") from e
        except self._anthropic.APIStatusError as e:
            raise LLMError(f"Lỗi Claude API {e.status_code}: {e.message}") from e
        except self._anthropic.APIConnectionError as e:
            raise LLMError("Không kết nối được tới Claude API.") from e
        if resp.parsed_output is None:
            raise LLMError("Claude không trả về JSON hợp lệ.")
        return resp.parsed_output

    def web_notes(self, question: str, max_continuations: int = 4) -> str:
        """Research có nguồn: Claude dùng web search (server tool) rồi ghi chép kèm URL.
        Kết quả là ghi chú thô cho bước structured research phía sau."""
        tools = [{"type": "web_search_20260209", "name": "web_search", "max_uses": 8}]
        messages: list[dict[str, Any]] = [{"role": "user", "content": question}]
        kwargs: dict[str, Any] = dict(model=self.model, max_tokens=16000, tools=tools, output_config={"effort": "medium"})
        if self.official:
            kwargs.update(betas=["server-side-fallback-2026-07-01"], fallbacks="default")
        texts, urls = [], []
        try:
            for _ in range(max_continuations + 1):
                resp = self.client.beta.messages.create(messages=messages, **kwargs)
                for block in resp.content:
                    if block.type == "text":
                        texts.append(block.text)
                        for c in getattr(block, "citations", None) or []:
                            if getattr(c, "url", None) and c.url not in urls:
                                urls.append(c.url)
                if resp.stop_reason != "pause_turn":
                    break
                # server tool loop hit its iteration limit: resend and the server resumes
                messages = [messages[0], {"role": "assistant", "content": resp.content}]
        except self._anthropic.APIError as e:
            raise LLMError(f"Research trên web lỗi: {getattr(e, 'message', e)}") from e
        notes = "".join(texts).strip()
        if urls:
            notes += "\n\nNGUỒN:\n" + "\n".join(f"- {u}" for u in urls)
        return notes


def find_claude_cli() -> str | None:
    """Đường dẫn thật tới lệnh `claude` (alias trong shell không đi theo subprocess)."""
    for p in (shutil.which("claude"), os.path.expanduser("~/.local/bin/claude"),
              os.path.expanduser("~/.claude/local/claude"), "/opt/homebrew/bin/claude", "/usr/local/bin/claude"):
        if p and os.path.exists(p):
            return p
    return None


class CliLLM:
    """Gọi Claude Code CLI (`claude -p`) — dùng tài khoản subscription đã đăng nhập trong CLI,
    không cần API key. Cắt system prompt mặc định + không nạp settings/MCP/CLAUDE.md để mỗi
    lượt gọi chỉ tốn ~1k token overhead thay vì ~60k."""

    name = "cli"

    def __init__(self, binary: str | None = None, model: str = "opus", timeout: int = 1800):
        self.bin = binary or find_claude_cli()
        if not self.bin:
            raise LLMError("Không tìm thấy lệnh `claude` — cài Claude Code rồi chạy `claude` một lần để đăng nhập.")
        self.model = model
        self.timeout = timeout
        self.workdir = Path(tempfile.gettempdir()) / "ytstudio-cli"  # thư mục trống: không có CLAUDE.md nào
        self.workdir.mkdir(exist_ok=True)

    def _call(self, prompt: str, system: str, tools: list[str], schema: dict | None, effort: str,
              add_dir: Path | None = None) -> dict:
        cmd = [self.bin, "-p", "--output-format", "json", "--model", self.model, "--effort", effort,
               "--system-prompt", system, "--tools", ",".join(tools), "--strict-mcp-config",
               "--disable-slash-commands", "--no-session-persistence", "--setting-sources", ""]
        if tools:
            cmd += ["--allowedTools", ",".join(tools)]
        if schema:
            cmd += ["--json-schema", json.dumps(schema)]
        if add_dir:
            cmd += ["--add-dir", str(add_dir)]
        try:
            proc = subprocess.run(cmd, input=prompt, capture_output=True, text=True, timeout=self.timeout,
                                  cwd=self.workdir)
        except subprocess.TimeoutExpired as e:
            raise LLMError(f"Claude CLI chạy quá {self.timeout // 60} phút — thử lại.") from e
        try:
            data = json.loads(proc.stdout)
        except json.JSONDecodeError:
            tail = (proc.stderr or proc.stdout or "").strip()[-400:]
            if "login" in tail.lower() or "auth" in tail.lower():
                raise LLMError("Claude CLI chưa đăng nhập — mở Terminal chạy `claude` rồi /login.") from None
            raise LLMError(f"Claude CLI lỗi (mã {proc.returncode}): {tail}") from None
        if data.get("is_error") or data.get("subtype") != "success":
            msg = str(data.get("result") or data.get("subtype") or "")
            if "limit" in msg.lower():
                raise LLMError(f"Hết hạn mức subscription: {msg[:300]}")
            raise LLMError(f"Claude CLI báo lỗi: {msg[:400]}")
        return data

    #: các bước quyết định chất lượng kênh — chạy effort cao vì gói CLI tính cố định
    HIGH_EFFORT_TASKS = {"read_angle", "group_topics", "list_topics", "voice_profile", "thumbnail_rules",
                         "anti_clone", "ideas", "packaging", "research", "script", "script_qc",
                         "scene_visuals", "delivery"}

    def run(self, task, schema, system, prompt, ctx, images=None, effort="medium"):
        if task in self.HIGH_EFFORT_TASKS and effort == "medium":
            effort = "high"
        img_dir = None
        if images:
            img_dir = Path(tempfile.mkdtemp(prefix="yt-img-", dir=self.workdir))
            paths = []
            for i, (data, media_type) in enumerate(images):
                p = img_dir / f"image-{i + 1}.{media_type.split('/')[-1].replace('jpeg', 'jpg')}"
                p.write_bytes(data)
                paths.append(str(p))
            prompt = ("Trước tiên dùng công cụ Read để xem các ảnh sau:\n" + "\n".join(paths) + "\n\n" + prompt)
        data = self._call(prompt, system, ["Read"] if images else [], schema.model_json_schema(), effort, img_dir)
        if img_dir:
            shutil.rmtree(img_dir, ignore_errors=True)
        out = data.get("structured_output")
        if out is None:
            raise LLMError("Claude CLI không trả structured_output — cập nhật Claude Code (`claude update`).")
        try:
            return schema.model_validate(out)
        except ValidationError as e:
            raise LLMError(f"Claude CLI trả JSON không khớp schema: {e.errors()[0].get('msg')}") from e

    def web_notes(self, question: str) -> str:
        data = self._call(question + "\n\nKết thúc bằng mục NGUỒN: liệt kê mọi URL đã dùng.", SYSTEM_RESEARCH,
                          ["WebSearch", "WebFetch"], None, "medium")
        return str(data.get("result") or "").strip()


SYSTEM_RESEARCH = ("Bạn là researcher cho video YouTube. Tìm trên web, ghi chép ngắn gọn, mỗi fact kèm URL nguồn. "
                   "Không bịa; nguồn mâu thuẫn hoặc chưa kiểm chứng thì nói rõ.")


class FakeLLM:
    """Deterministic stand-in. Each task has a generator in ytstudio.fake."""

    name = "demo"

    def __init__(self):
        from . import fake

        self.generators: dict[str, Callable[[dict], dict]] = fake.GENERATORS
        self.calls: list[str] = []

    def run(self, task, schema, system, prompt, ctx, images=None, effort="medium"):
        self.calls.append(task)
        gen = self.generators.get(task)
        if gen is None:
            raise LLMError(f"Demo mode chưa có dữ liệu mẫu cho bước '{task}'.")
        return schema.model_validate(gen(ctx))


def provider(store) -> str:
    """cli | api | demo. Chưa chọn: có API key → api, không thì demo."""
    p = store.get_setting("llm_provider")
    if p in ("cli", "api", "demo"):
        return p
    if store.get_setting("demo_mode") == "1" or not store.get_setting("anthropic_api_key"):
        return "demo"
    return "api"


def make_llm(store) -> LLM:
    p = provider(store)
    if p == "cli":
        return CliLLM(store.get_setting("cli_path") or None, store.get_setting("cli_model") or "opus")
    if p == "api" and store.get_setting("anthropic_api_key"):
        return ClaudeLLM(store.get_setting("anthropic_api_key"), store.get_setting("claude_model") or DEFAULT_MODEL,
                         store.get_setting("anthropic_base_url") or None)
    return FakeLLM()
