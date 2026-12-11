"""ClaudeLLM against a mocked HTTP transport: checks the request we build is what the
Messages API expects and that structured output is parsed back."""
import json

import httpx2 as httpx
import pytest
from anthropic import DefaultHttpxClient

from ytstudio import schemas
from ytstudio.llm import ClaudeLLM, LLMError


def make(handler, base_url=None):
    llm = ClaudeLLM("sk-ant-test", base_url=base_url)
    llm.client = llm.client.with_options(http_client=DefaultHttpxClient(transport=httpx.MockTransport(handler)))
    return llm


def reply(obj, stop="end_turn"):
    return {"id": "msg_1", "type": "message", "role": "assistant", "model": "claude-opus-5",
            "content": [{"type": "text", "text": json.dumps(obj)}], "stop_reason": stop, "stop_sequence": None,
            "usage": {"input_tokens": 10, "output_tokens": 10}}


def test_structured_request_and_parse():
    seen = {}

    def handler(req: httpx.Request):
        seen["body"] = json.loads(req.content)
        seen["beta"] = req.headers.get("anthropic-beta", "")
        return httpx.Response(200, json=reply({"template": "The Entire History of [X]", "angle": "?", "notes": ""}))

    out = make(handler).run("read_angle", schemas.AngleRead, "sys", "prompt", {},
                            images=[(b"\xff\xd8jpeg", "image/jpeg")], effort="low")
    assert out.template == "The Entire History of [X]"
    b = seen["body"]
    assert b["model"] == "claude-opus-5"
    assert b["output_config"]["format"]["type"] == "json_schema"
    assert b["output_config"]["effort"] == "low"
    assert b["fallbacks"] == "default" and "server-side-fallback-2026-07-01" in seen["beta"]
    assert b["messages"][0]["content"][0]["type"] == "image"


def test_retail_gateway_skips_fallbacks():
    seen = {}

    def handler(req):
        seen["body"] = json.loads(req.content)
        return httpx.Response(200, json=reply({"names": ["A"]}))

    make(handler, base_url="https://api.shopaikey.com").run("n", schemas.NameIdeas, "s", "p", {})
    assert "fallbacks" not in seen["body"]


def test_refusal_and_auth_errors():
    with pytest.raises(LLMError, match="từ chối"):
        make(lambda r: httpx.Response(200, json=reply({}, stop="refusal"))).run("n", schemas.NameIdeas, "s", "p", {})
    err = {"type": "error", "error": {"type": "authentication_error", "message": "bad key"}}
    with pytest.raises(LLMError, match="không hợp lệ"):
        make(lambda r: httpx.Response(401, json=err)).run("n", schemas.NameIdeas, "s", "p", {})


def test_web_notes_resumes_pause_turn_and_collects_sources():
    calls = []

    def handler(req):
        body = json.loads(req.content)
        calls.append(body)
        assert body["tools"][0]["type"] == "web_search_20260209"
        if len(calls) == 1:
            return httpx.Response(200, json={**reply({}), "stop_reason": "pause_turn",
                "content": [{"type": "text", "text": "Constantinople fell in 1453.", "citations": [
                    {"type": "web_search_result_location", "url": "https://britannica.com/x", "title": "B",
                     "encrypted_index": "e", "cited_text": "1453"}]}]})
        assert body["messages"][1]["role"] == "assistant"  # resend paused turn, no extra "continue"
        return httpx.Response(200, json={**reply({}), "content": [{"type": "text", "text": " Founded 330 AD."}]})

    notes = make(handler).web_notes("Byzantine")
    assert len(calls) == 2 and "1453" in notes and "330" in notes and "https://britannica.com/x" in notes


# ---- Claude CLI (subscription) ---------------------------------------------------
import stat
import textwrap

from ytstudio.llm import CliLLM, provider
from ytstudio.store import Store


def fake_cli(tmp_path, payload: dict, rc: int = 0):
    """Một lệnh `claude` giả: ghi lại argv + stdin, in ra JSON như `claude -p --output-format json`."""
    script = tmp_path / "claude"
    script.write_text(textwrap.dedent(f"""\
        #!/usr/bin/env python3
        import json, sys
        open({str(tmp_path / 'argv.json')!r}, 'w').write(json.dumps({{"argv": sys.argv[1:], "stdin": sys.stdin.read()}}))
        print({json.dumps(payload)!r})
        sys.exit({rc})
    """))
    script.chmod(script.stat().st_mode | stat.S_IEXEC)
    return str(script)


def test_cli_structured_call(tmp_path):
    bin_ = fake_cli(tmp_path, {"type": "result", "subtype": "success", "is_error": False,
                               "structured_output": {"names": ["A", "B"]}})
    out = CliLLM(bin_, "sonnet").run("n", schemas.NameIdeas, "SYS", "gợi tên", {},
                                      images=[(b"\xff\xd8x", "image/jpeg")], effort="low")
    assert out.names == ["A", "B"]
    rec = json.loads((tmp_path / "argv.json").read_text())
    argv = rec["argv"]
    assert argv[:1] == ["-p"] and "--json-schema" in argv and argv[argv.index("--model") + 1] == "sonnet"
    assert argv[argv.index("--system-prompt") + 1] == "SYS"  # thay system prompt mặc định → ít token
    assert argv[argv.index("--setting-sources") + 1] == "" and "--strict-mcp-config" in argv
    assert argv[argv.index("--tools") + 1] == "Read"  # có ảnh thì chỉ cho công cụ Read
    assert "image-1.jpg" in rec["stdin"] and rec["stdin"].endswith("gợi tên")


def test_cli_errors(tmp_path):
    bin_ = fake_cli(tmp_path, {"type": "result", "subtype": "success", "is_error": True,
                               "result": "Claude usage limit reached"})
    with pytest.raises(LLMError, match="hạn mức"):
        CliLLM(bin_).run("n", schemas.NameIdeas, "s", "p", {})
    bad = tmp_path / "bad"
    bad.write_text("#!/bin/sh\necho 'Invalid API key · Please run /login' >&2\nexit 1\n")
    bad.chmod(0o755)
    with pytest.raises(LLMError, match="đăng nhập"):
        CliLLM(str(bad)).run("n", schemas.NameIdeas, "s", "p", {})


def test_provider_selection(tmp_path):
    s = Store(tmp_path)
    assert provider(s) == "demo"
    s.set_setting("anthropic_api_key", "sk")
    assert provider(s) == "api"
    s.set_setting("llm_provider", "cli")
    assert provider(s) == "cli"


def test_cli_raises_effort_for_quality_tasks(tmp_path):
    """Gói CLI tính cố định → các bước quyết định chất lượng chạy effort cao."""
    def effort_of(task):
        bin_ = fake_cli(tmp_path, {"type": "result", "subtype": "success", "is_error": False,
                                   "structured_output": {"names": ["A"]}})
        CliLLM(bin_).run(task, schemas.NameIdeas, "s", "p", {})
        argv = json.loads((tmp_path / "argv.json").read_text())["argv"]
        return argv[argv.index("--effort") + 1]

    assert effort_of("script") == "high" and effort_of("packaging") == "high"
    assert effort_of("metadata") == "medium"        # bước phụ giữ nguyên
