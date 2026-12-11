"""FastAPI web UI."""
from __future__ import annotations

import json
import re
from pathlib import Path
from urllib.parse import quote

from fastapi import FastAPI, Request
from fastapi.concurrency import run_in_threadpool
from fastapi.responses import FileResponse, HTMLResponse, PlainTextResponse, RedirectResponse
from fastapi.templating import Jinja2Templates

from . import branding, channel_flow, hyperframes, niche, niche_flow, pipeline, policy, scan, tts
from .llm import CliLLM, LLMError, find_claude_cli, make_llm, provider
from .store import Store

HERE = Path(__file__).parent
templates = Jinja2Templates(directory=HERE / "templates")
templates.env.filters["num"] = lambda x: f"{int(x):,}".replace(",", ".") if isinstance(x, (int, float)) else x
templates.env.filters["mult"] = lambda x: f"×{x:.2f}".replace(".", ",") if isinstance(x, (int, float)) else "—"
def _k(x):
    """Số gọn: 33500 → 33,5K · 1200000 → 1,2M."""
    if not isinstance(x, (int, float)):
        return "?"
    for d, u in ((1e6, "M"), (1e3, "K")):
        if x >= d:
            return f"{x / d:.1f}".rstrip("0").rstrip(".").replace(".", ",") + u
    return str(int(x))


templates.env.filters["k"] = _k
templates.env.filters["tojson_vi"] = lambda x: json.dumps(x, ensure_ascii=False, indent=1)


def create_app(store: Store | None = None) -> FastAPI:
    app = FastAPI(title="YT Faceless Studio")
    app.state.store = store or Store()

    def st() -> Store:
        return app.state.store

    def llm():
        return make_llm(st())

    def render(request, name, **ctx):
        s = st()
        ctx.update(request=request, demo=provider(s) == "demo", ai=provider(s), err=request.query_params.get("err"),
                   msg=request.query_params.get("msg"), channels=s.list("channels"), STEPS=pipeline.STEPS,
                   has_yt=bool(s.get_setting("youtube_api_key")))
        return templates.TemplateResponse(request, name, ctx)

    def back(url, err=None, msg=None):
        q = []
        if err:
            q.append("err=" + quote(str(err)[:500]))
        if msg:
            q.append("msg=" + quote(msg))
        path, _, frag = url.partition("#")
        sep = "&" if "?" in path else "?"
        return RedirectResponse(path + (sep + "&".join(q) if q else "") + (("#" + frag) if frag else ""), status_code=303)

    async def form(request) -> dict:
        f = await request.form()
        return {k: f.getlist(k) if len(f.getlist(k)) > 1 else f.get(k) for k in f.keys()}

    # ---- home & settings --------------------------------------------------
    @app.get("/", response_class=HTMLResponse)
    def home(request: Request):
        s = st()
        runs = s.list("niche_runs")
        vids = s.list("videos")
        return render(request, "home.html", runs=runs, videos=vids)

    @app.get("/settings", response_class=HTMLResponse)
    def settings_page(request: Request):
        s = st()
        keys = {k: s.get_setting(k) for k in ("anthropic_api_key", "anthropic_base_url", "claude_model",
                                              "youtube_api_key", "demo_mode", "research_web", "elevenlabs_api_key",
                                              "elevenlabs_voice_id", "cli_model", "cli_path", "gemini_api_key",
                                              "image_model", "image_size", "image_provider", "image_workers", "tts_voice",
                                              "tts_model", "tts_style", "edge_voice", "edge_rate", "render_engine",
                                              "hf_image_ratio", "hf_photo_ratio", "hf_workers", "hf_model", "node_bin")}
        from . import imagegen

        prices = {m: v[1] for m, v in imagegen.MODELS.items()}
        return render(request, "settings.html", keys=keys, cli_found=find_claude_cli(), prov=provider(s), prices=prices,
                      cap=imagegen.daily_cap(s), spent=imagegen.spent_today(s), voices=tts.VOICES,
                      edge_voices=tts.EDGE_VOICES)

    @app.post("/settings")
    async def settings_save(request: Request):
        f = await form(request)
        s = st()
        for k in ("anthropic_api_key", "anthropic_base_url", "claude_model", "youtube_api_key",
                  "elevenlabs_api_key", "elevenlabs_voice_id", "gemini_api_key"):
            v = (f.get(k) or "").strip()
            if v and not v.startswith("•"):
                s.set_setting(k, v)
            if f.get(f"clear_{k}"):
                s.set_setting(k, "")
        if f.get("llm_provider") in ("cli", "api", "demo"):
            s.set_setting("llm_provider", f["llm_provider"])
        s.set_setting("cli_model", (f.get("cli_model_custom") or f.get("cli_model") or "").strip())
        s.set_setting("cli_path", (f.get("cli_path") or "").strip())
        s.set_setting("research_web", "1" if f.get("research_web") else "0")
        if f.get("image_daily_cap") is not None:
            s.set_setting("image_daily_cap", re.sub(r"[^\d]", "", f.get("image_daily_cap") or "0") or "0")
        if f.get("image_workers"):
            s.set_setting("image_workers", re.sub(r"[^\d]", "", f["image_workers"]) or "3")
        for k in ("image_provider", "image_model", "image_size", "tts_voice", "tts_model", "tts_style",
                  "edge_voice", "edge_rate", "render_engine", "hf_model"):
            if f.get(k):
                s.set_setting(k, f[k].strip())
        for key, name in (("hf_image_pct", "hf_image_ratio"), ("hf_photo_pct", "hf_photo_ratio")):
            if f.get(key) is not None:
                pct = re.sub(r"[^\d]", "", f.get(key) or "") or "10"
                s.set_setting(name, str(min(100, int(pct)) / 100))
        if f.get("hf_workers"):
            s.set_setting("hf_workers", re.sub(r"[^\d]", "", f["hf_workers"]) or "2")
        if f.get("node_bin") is not None:
            s.set_setting("node_bin", f["node_bin"].strip())
        return back("/settings", msg="Đã lưu.")

    @app.post("/settings/test-image")
    async def settings_test_image(request: Request):
        from . import imagegen

        gen = imagegen.make(st())
        if gen is None:
            return back("/settings", err="Chưa có key Gemini (Cài đặt hoặc KEYAI trong app/.env).")
        try:
            out = await run_in_threadpool(gen.check)
        except imagegen.ImageError as e:
            return back("/settings", err=e)
        return back("/settings", msg="Vẽ ảnh chạy được: " + out)

    @app.post("/settings/test-cli")
    async def settings_test_cli(request: Request):
        from . import schemas

        s = st()
        try:
            cli = CliLLM(s.get_setting("cli_path") or None, s.get_setting("cli_model") or "opus", timeout=180)
            out = await run_in_threadpool(cli.run, "test", schemas.NameIdeas, "Trả lời ngắn.",
                                          "Gợi 2 tên kênh YouTube về lịch sử.", {}, None, "low")
        except LLMError as e:
            return back("/settings", err=e)
        return back("/settings", msg="Claude CLI chạy được: " + ", ".join(out.names))

    # ---- niche (ô 1) --------------------------------------------------------
    @app.post("/niche/new")
    async def niche_new(request: Request):
        f = await form(request)
        rid = niche_flow.new_run(st(), f.get("market") or "US · English", f.get("name") or "")
        return back(f"/niche/{rid}")

    @app.get("/niche/{rid}", response_class=HTMLResponse)
    def niche_page(request: Request, rid: int):
        run = st().get("niche_runs", rid)
        return render(request, "niche.html", run=run, rulers_ok=niche_flow.ruler_count(run),
                      candidates=niche_flow.roadmap_candidates(run) if run.get("chosen_group") else [],
                      suggestions=request.query_params.get("sugg"))

    async def _niche_action(rid, fn):
        s = st()
        run = s.get("niche_runs", rid)
        try:
            await run_in_threadpool(fn, s, run)
        except Exception as e:  # noqa: BLE001
            return back(f"/niche/{rid}", err=e)
        return back(f"/niche/{rid}")

    @app.post("/niche/{rid}/step1")
    async def niche_step1(request: Request, rid: int):
        f = await form(request)
        return await _niche_action(rid, lambda s, run: niche_flow.step1(
            s, llm(), run, f.get("source", ""), f.get("csv", ""), f.get("channel_name", "")))

    @app.post("/niche/{rid}/manual")
    async def niche_manual(request: Request, rid: int):
        f = await form(request)
        s = st()
        run = s.get("niche_runs", rid)
        run["template"] = f.get("template", run["template"]).strip()
        run["angle"] = f.get("angle", run["angle"]).strip()
        phrase = f.get("phrase", "").strip().lower()
        if phrase:
            run["phrase"] = " ".join(niche.words(phrase))
        s.save("niche_runs", run)
        return back(f"/niche/{rid}", msg="Đã lưu KHUÔN/ANGLE.")

    @app.post("/niche/{rid}/suggest")
    async def niche_suggest(request: Request, rid: int):
        s = st()
        run = s.get("niche_runs", rid)
        try:
            found = await run_in_threadpool(niche_flow.suggest_rulers, s, run)
        except Exception as e:  # noqa: BLE001
            return back(f"/niche/{rid}", err=e)
        run["suggested"] = found
        s.save("niche_runs", run)
        return back(f"/niche/{rid}", msg=f"Tìm thấy {len(found)} kênh mang khuôn.")

    @app.post("/niche/{rid}/ruler")
    async def niche_ruler(request: Request, rid: int):
        f = await form(request)
        return await _niche_action(rid, lambda s, run: niche_flow.add_ruler(
            s, run, f.get("source", ""), f.get("csv", ""), f.get("channel_name", "")))

    @app.post("/niche/{rid}/ruler/remove")
    async def niche_ruler_remove(request: Request, rid: int):
        f = await form(request)
        return await _niche_action(rid, lambda s, run: niche_flow.remove_ruler(s, run, f["channel"]))

    @app.post("/niche/{rid}/group")
    async def niche_group(request: Request, rid: int):
        return await _niche_action(rid, lambda s, run: niche_flow.group(s, llm(), run))

    @app.post("/niche/{rid}/groups/edit")
    async def niche_groups_edit(request: Request, rid: int):
        f = await form(request)
        s = st()
        run = s.get("niche_runs", rid)
        groups = [f.get(f"g{i}", g) for i, g in enumerate(run["groups"])]
        niche_flow.set_groups(s, run, groups)
        return back(f"/niche/{rid}", msg="Đã chấm lại bảng nhóm.")

    @app.post("/niche/{rid}/test1")
    async def niche_test1(request: Request, rid: int):
        f = await form(request)
        manual = {q: int(f[f"s{i}"]) for i, q in enumerate(_lines(f.get("queries", ""))) if (f.get(f"s{i}") or "").isdigit()}
        return await _niche_action(rid, lambda s, run: niche_flow.group_test(
            s, run, f["group"], _lines(f.get("queries", "")) or None, manual or None))

    @app.post("/niche/{rid}/choose")
    async def niche_choose(request: Request, rid: int):
        f = await form(request)
        return await _niche_action(rid, lambda s, run: niche_flow.choose_group(s, llm(), run, f["group"]))

    @app.post("/niche/{rid}/test2")
    async def niche_test2(request: Request, rid: int):
        f = await form(request)
        topics = f.get("topics") or []
        topics = [topics] if isinstance(topics, str) else topics
        manual = {t: int(f.get(f"m_{i}")) for i, t in enumerate(topics) if (f.get(f"m_{i}") or "").isdigit()}
        return await _niche_action(rid, lambda s, run: niche_flow.topic_test(s, run, topics, manual or None))

    @app.post("/niche/{rid}/finalize")
    async def niche_finalize(request: Request, rid: int):
        f = await form(request)
        s = st()
        run = s.get("niche_runs", rid)
        niche_flow.finalize(s, run, [f.get("o1", ""), f.get("o2", ""), f.get("o3", "")])
        if f.get("channel_name"):
            cid = channel_flow.create_channel(s, f["channel_name"], rid)
            return back(f"/channels/{cid}", msg="Đã dựng kênh từ kết quả Tìm ngách.")
        return back(f"/niche/{rid}", msg="Đã chốt.")

    # ---- channels (ô 2, lộ trình, ô 4) ----------------------------------------
    @app.post("/channels/new")
    async def channel_new(request: Request):
        f = await form(request)
        cid = channel_flow.create_channel(st(), f.get("name") or "Kênh mới", int(f["run_id"]) if f.get("run_id") else None)
        return back(f"/channels/{cid}")

    @app.get("/channels/{cid}", response_class=HTMLResponse)
    def channel_page(request: Request, cid: int):
        s = st()
        ch = s.get("channels", cid)
        tab = request.query_params.get("tab", "ho-so")
        if tab not in ("ho-so", "anh-kenh", "hinh-giong", "lo-trinh", "video", "doc-so"):
            tab = "ho-so"
        brand = branding.assets(s, ch) if tab == "anh-kenh" else None
        ana = channel_flow.analytics(s, ch) if tab == "doc-so" else None
        names = request.query_params.get("names")
        return render(request, "channel.html", ch=ch, tab=tab, checks=channel_flow.missing(ch), modes=channel_flow.MODES,
                      formats=channel_flow.FORMATS, videos=s.list("videos", cid),
                      cards=_cards(s.list("videos", cid)), ana=ana,
                      names=names.split("|") if names else [], next_topics=channel_flow.next_topics(ch),
                      brand=brand, bdata=branding.data(ch), yt_tasks=branding.YT_TASKS, spec=branding.SPEC)

    # ---- nhận diện kênh (ảnh đại diện, ảnh bìa, handle) --------------------------
    @app.get("/channels/{cid}/brand/{name}")
    def brand_file(cid: int, name: str):
        d = branding.brand_dir(st(), cid).resolve()
        p = (d / name).resolve()
        if p.parent != d or not p.exists():
            return PlainTextResponse("not found", status_code=404)
        return FileResponse(p)

    @app.post("/channels/{cid}/brand/upload")
    async def brand_upload(request: Request, cid: int):
        f = await request.form()
        s = st()
        ch = s.get("channels", cid)
        try:
            names = []
            for up in f.getlist("files"):
                if getattr(up, "filename", ""):
                    names.append(await run_in_threadpool(branding.save, s, ch, f.get("kind", "avatar"), up.filename,
                                                         await up.read()))
            if not names:
                raise ValueError("Chưa chọn file.")
        except Exception as e:  # noqa: BLE001
            return back(f"/channels/{cid}?tab=anh-kenh", err=e)
        return back(f"/channels/{cid}?tab=anh-kenh", msg="Đã nạp " + ", ".join(names))

    @app.post("/channels/{cid}/brand/act")
    async def brand_act(request: Request, cid: int):
        f = await form(request)
        s = st()
        ch = s.get("channels", cid)
        try:
            a = f.get("a")
            if a == "main":
                branding.set_main(s, ch, f["kind"], f["name"])
            elif a == "delete":
                branding.delete(s, ch, f["name"])
            elif a == "save":
                branding.update(s, ch, f.get("handle"), {k: f.get(f"done_{k}") for k, _ in branding.YT_TASKS})
        except Exception as e:  # noqa: BLE001
            return back(f"/channels/{cid}?tab=anh-kenh", err=e)
        return back(f"/channels/{cid}?tab=anh-kenh", msg="Đã lưu.")

    @app.post("/channels/{cid}/profile")
    async def channel_profile(request: Request, cid: int):
        f = await form(request)
        s = st()
        ch = s.get("channels", cid)
        p = ch["profile"]
        if f.get("name"):
            ch["name"] = f["name"].strip()
        for k in ("market", "language", "niche", "format", "template", "angle", "title_tail", "format_channel",
                  "own_channel_url", "funnel", "aesthetic_lock", "van"):
            if k in f:
                p[k] = f[k].strip()
        for k in ("text_color", "stroke_color", "font_path"):
            if k in f:
                p["brand"][k] = f[k].strip()
        for k in ("signature_line", "thumbnail_color_motif", "citation_style"):
            if k in f:
                p["anti_clone"][k] = f[k].strip()
        if "narrator_name" in f:
            p["narrator"].update(enabled=bool(f.get("narrator_enabled")), name=f["narrator_name"].strip() or "Narrator",
                                 kind=f.get("narrator_kind", "người"), lock=f.get("narrator_lock", "").strip())
        if "safety_form" in f:
            for k in p["safety"]:
                p["safety"][k] = bool(f.get(f"safety_{k}"))
        s.save("channels", ch)
        return back(f"/channels/{cid}?tab={f.get('tab', 'ho-so')}", msg="Đã lưu.")

    async def _ch_action(cid, tab, fn, msg=None):
        s = st()
        ch = s.get("channels", cid)
        try:
            await run_in_threadpool(fn, s, ch)
        except Exception as e:  # noqa: BLE001
            return back(f"/channels/{cid}?tab={tab}", err=e)
        return back(f"/channels/{cid}?tab={tab}", msg=msg)

    @app.post("/channels/{cid}/voice")
    async def channel_voice(request: Request, cid: int):
        f = await form(request)
        return await _ch_action(cid, "hinh-giong", lambda s, ch: channel_flow.extract_voice(
            s, llm(), ch, f.get("source", ""), f.get("pasted", "")), "Đã rút giọng kể.")

    @app.post("/channels/{cid}/thumbrules")
    async def channel_thumbrules(request: Request, cid: int):
        return await _ch_action(cid, "hinh-giong", lambda s, ch: channel_flow.learn_thumbnails(s, llm(), ch),
                                "Đã học luật thumbnail.")

    @app.post("/channels/{cid}/mode")
    async def channel_mode(request: Request, cid: int):
        f = await form(request)
        return await _ch_action(cid, "hinh-giong", lambda s, ch: channel_flow.set_mode(s, llm(), ch, f["mode"]),
                                "Đã chọn mode + sinh câu khoá phong cách.")

    @app.post("/channels/{cid}/anticlone")
    async def channel_anticlone(request: Request, cid: int):
        return await _ch_action(cid, "ho-so", lambda s, ch: channel_flow.suggest_anti_clone(s, llm(), ch),
                                "Máy đã gợi ý 3 quyết định chống clone — cuộn xuống mục Cổng chống clone, sửa rồi bấm Lưu hồ sơ.")

    @app.post("/channels/{cid}/names")
    async def channel_names(request: Request, cid: int):
        ch = st().get("channels", cid)
        try:
            names = await run_in_threadpool(channel_flow.suggest_names, llm(), ch)
        except Exception as e:  # noqa: BLE001
            return back(f"/channels/{cid}?tab=ho-so", err=e)
        return RedirectResponse(f"/channels/{cid}?tab=ho-so&names={quote('|'.join(names))}"
                                f"&msg={quote('Gợi tên: ' + ', '.join(names[:6]))}", status_code=303)

    @app.post("/channels/{cid}/roadmap")
    async def channel_roadmap(request: Request, cid: int):
        f = await form(request)
        s = st()
        ch = s.get("channels", cid)
        if f.get("action") == "extend":
            return await _ch_action(cid, "lo-trinh", lambda s, ch: channel_flow.roadmap_extend(s, llm(), ch),
                                    "Máy đã kê thêm cùng nhóm.")
        rows = []
        for i, r in enumerate(ch["roadmap"]):
            t = (f.get(f"t{i}") or r["topic"]).strip()
            if t:
                rows.append({**r, "topic": t, "keep": bool(f.get(f"k{i}"))})
        if (f.get("new_topic") or "").strip():
            rows.append({"topic": f["new_topic"].strip(), "source": "tay", "keep": True})
        ch["roadmap"] = rows
        if f.get("action") == "lock":
            ch["roadmap_locked"] = True
        s.save("channels", ch)
        return back(f"/channels/{cid}?tab=lo-trinh", msg="Đã chốt lộ trình." if f.get("action") == "lock" else "Đã lưu.")

    @app.post("/channels/{cid}/published")
    async def channel_published(request: Request, cid: int):
        f = await form(request)
        s = st()
        if f.get("action") == "sync":
            ch = s.get("channels", cid)
            return await _ch_action(cid, "doc-so", lambda s, ch: channel_flow.sync_published(s, ch), "Đã cập nhật view.")
        if f.get("action") == "delete":
            s.delete("published", int(f["pid"]))
        elif f.get("title") and f.get("date") and (f.get("views") or "").replace(".", "").isdigit():
            s.insert("published", {"title": f["title"], "date": f["date"], "views": int(f["views"].replace(".", "")),
                                   "ctr": f.get("ctr") or None, "avd": f.get("avd") or None}, parent=cid)
        return back(f"/channels/{cid}?tab=doc-so")

    def _renders(d: Path) -> list[dict]:
        """Mọi bản MP4 đã dựng trong thư mục video (bản chính + các bản thử giọng/ảnh)."""
        out = []
        for p in sorted(d.glob("*.mp4"), key=lambda x: (x.name != "video.mp4", x.name)):
            out.append({"file": p.name, "mb": round(p.stat().st_size / 1048576),
                        "label": "bản chính" if p.name == "video.mp4" else p.stem.replace("-", " ")})
        return out

    def _cards(videos: list[dict], chans: dict | None = None) -> list[dict]:
        s = st()
        out = []
        for v in sorted(videos, key=lambda x: -x["id"]):
            d = s.video_dir(v["id"])
            pk = v.get("package") or {}
            out.append({"v": v, "channel": (chans or {}).get(v["parent"], ""),
                        "thumb": (d / "thumbnail.jpg").exists(), "mp4": (d / "video.mp4").exists(),
                        "kit": (d / "bo-roi.zip").exists(), "duration": pk.get("duration"),
                        "renders": _renders(d),
                        "images": len([p for p in d.glob("*.png") if p.name.startswith(("scene-", "ref-"))]),
                        "draw": v.get("draw") if (v.get("draw") or {}).get("total") else None,
                        "done": v["status"].get("9") == "done"})
        return out

    @app.get("/videos", response_class=HTMLResponse)
    def videos_page(request: Request):
        s = st()
        chans = {c["id"]: c["name"] for c in s.list("channels")}
        return render(request, "videos.html", items=_cards(s.list("videos"), chans))

    # ---- videos (ô 3) ------------------------------------------------------
    @app.post("/channels/{cid}/videos")
    async def video_new(request: Request, cid: int):
        f = await form(request)
        s = st()
        ch = s.get("channels", cid)
        blocks = [m for lvl, m in channel_flow.missing(ch) if lvl == "CHẶN"]
        if blocks:
            return back(f"/channels/{cid}?tab=video", err="1 chặn — sửa rồi mới chạy: " + blocks[0])
        vid = pipeline.create_video(s, cid, f.get("topic", ""), float(f.get("minutes") or 8), float(f.get("pace") or 10), float(f.get("pace_min") or 8))
        pipeline.run_async(s, vid, pipeline.run_ideas, s, llm(), vid)
        return back(f"/videos/{vid}")

    @app.get("/videos/{vid}", response_class=HTMLResponse)
    def video_page(request: Request, vid: int):
        s = st()
        v = s.get("videos", vid)
        ch = s.get("channels", v["parent"])
        view = int(request.query_params.get("view", v["step"]))
        extra = {}
        if v.get("scenes"):
            extra["sb"] = pipeline.storyboard_summary(v)
        if v.get("cast"):
            extra["refs"] = pipeline.refs_status(s, vid)
        if v["step"] >= 7 and v.get("scenes"):
            extra["sst"] = pipeline.scenes_status(s, vid)
            extra["pst"] = pipeline.photos_status(s, vid)
        if view == 9 and v.get("package"):
            extra["checks"] = policy.checklist(s, vid)
        d = s.video_dir(vid)
        return render(request, "video.html", v=v, ch=ch, view=view, running=pipeline.is_running(vid),
                      engine=hyperframes.engine(s, v),
                      renders=_renders(d),
                      files={p.name for p in d.iterdir()}, has_el=bool(s.get_setting("elevenlabs_api_key")),
                      tts_quote=tts.gemini_quote(pipeline.spoken_paragraphs(v)) if v.get("script") else 0,
                      draw=_imagegen_info(s), has_gtts=bool(s.get_setting("gemini_api_key") or
                                                            __import__("ytstudio.imagegen", fromlist=["x"]).key_from_env()),
                      **extra)

    @app.post("/videos/{vid}/act")
    async def video_act(request: Request, vid: int):
        f = await form(request)
        s = st()
        a = f.get("a")
        L = llm()
        v = s.get("videos", vid)
        bg = lambda fn, *args: pipeline.run_async(s, vid, fn, *args)  # noqa: E731
        try:
            if a == "retry":
                step = v["step"]
                retry = {1: (pipeline.run_ideas, s, L, vid), 2: (pipeline.run_packaging, s, L, vid),
                         3: (pipeline.run_research, s, L, vid, v.get("notes", "")), 4: (pipeline.run_script, s, L, vid),
                         5: (pipeline.run_visuals, s, L, vid), 6: (pipeline.run_casting, s, L, vid),
                         9: (pipeline.run_package, s, L, vid)}.get(step)
                if retry:
                    bg(*retry)
                else:
                    pipeline._set(s, v, step, "gate")
            elif a == "idea":
                bg(pipeline.approve_idea, s, L, vid, f.get("topic") or v["topic"])
            elif a == "go":
                bg(pipeline.approve_packaging, s, L, vid, f["title"], f["thumb_text"], int(f.get("concept") or 0),
                   f.get("notes", ""))
            elif a == "kill":
                bg(pipeline.kill_packaging, s, L, vid, f.get("feedback", ""))
            elif a == "thumb":
                v["title"], v["thumb_text"], v["concept"] = f["title"], f["thumb_text"], int(f.get("concept") or 0)
                s.save("videos", v)
                pipeline.compose_thumb(s, vid)
            elif a == "research":
                facts = []
                for i in range(int(f.get("n", 0)) + 3):
                    if f.get(f"del{i}"):
                        continue
                    text = (f.get(f"text{i}") or "").strip()
                    if text:
                        facts.append({"kind": f.get(f"kind{i}") or "number", "text": text,
                                      "source": f.get(f"src{i}") or "chưa rõ", "confidence": f.get(f"conf{i}") or "medium"})
                if f.get("rerun"):
                    bg(pipeline.run_research, s, L, vid, f.get("notes", ""))
                else:
                    bg(pipeline.approve_research, s, L, vid, facts, f.get("angle_choice", ""))
            elif a == "script_save":
                paras = f.get("script", "").split("\n\n")
                bg(pipeline.save_script, s, L, vid, paras, True)
            elif a == "script_revise":
                bg(pipeline.run_script, s, L, vid, f.get("feedback", ""))
            elif a == "script_ok":
                pipeline.save_script(s, L, vid, f.get("script", "").split("\n\n"))
                pipeline.approve_script(s, vid)
                bg(pipeline.run_visuals, s, L, vid)
            elif a in ("split", "merge", "edit"):
                pipeline.edit_scenes(s, vid, a, int(f["n"]), f.get("visual"), f.get("text"))
                return back(f"/videos/{vid}#sc{f['n']}")
            elif a == "set_engine":
                pipeline.set_engine(s, vid, f.get("engine", "images"))
            elif a == "toggle_kind":
                pipeline.toggle_kind(s, vid, int(f["n"]), f.get("kind"))
                return back(f"/videos/{vid}?view={v['step']}#sc{f['n']}")
            elif a == "hf_rewrite":
                bg(pipeline.run_package, s, L, vid, True, (1920, 1080), 30, True, True)
            elif a == "storyboard_ok":
                bg(pipeline.approve_storyboard, s, L, vid)
            elif a == "cast_merge":
                pipeline.merge_cast(s, vid, f["keep"], f["drop"])
            elif a == "cast_keep":
                for c in v["cast"]["characters"] + v["cast"]["locations"]:
                    c["keep"] = bool(f.get(f"keep_{c['ref']}"))
                s.save("videos", v)
            elif a == "draw_refs":
                bg(pipeline.auto_draw, s, vid, "refs")
            elif a == "draw_scenes":
                bg(pipeline.auto_draw, s, vid, "scenes")
            elif a == "demo_refs":
                pipeline.demo_images(s, vid, "refs")
            elif a == "cast_ok":
                pipeline.approve_casting(s, vid)
            elif a == "demo_scenes":
                pipeline.demo_images(s, vid, "scenes")
            elif a == "drop_missing":
                pipeline.drop_missing_scenes(s, vid)
                pipeline.approve_scenes(s, vid)
            elif a == "scenes_ok":
                pipeline.approve_scenes(s, vid)
            elif a == "demo_voice":
                bg(pipeline.demo_voice, s, vid)
            elif a == "delivery":
                bg(pipeline.write_delivery, s, L, vid)
            elif a == "edge_tts":
                bg(pipeline.edge_voice, s, vid)
            elif a == "gemini_tts":
                bg(pipeline.gemini_voice, s, vid)
            elif a == "elevenlabs":
                bg(pipeline.elevenlabs_voice, s, vid)
            elif a == "voice_ok":
                bg(pipeline.approve_voice, s, L, vid)
            elif a == "repack":
                bg(pipeline.run_package, s, L, vid, True, (1920, 1080), 30, True)
            elif a == "set_main":
                kept = pipeline.set_main(s, vid, f.get("file", ""))
                return back(f"/videos/{vid}?view=9", msg="Đã đặt làm bản chính." +
                            (f" Bản chính cũ giữ ở {kept}." if kept else ""))
            elif a == "finish":
                pipeline.finish(s, vid)
                return back(f"/channels/{v['parent']}?tab=video", msg="Xong video. Đăng xong nhớ ghi view ở tab Đọc số.")
            elif a == "reopen":
                pipeline.reopen(s, vid, int(f["step"]))
        except Exception as e:  # noqa: BLE001
            return back(f"/videos/{vid}", err=e)
        return back(f"/videos/{vid}")

    @app.post("/videos/{vid}/upload")
    async def video_upload(request: Request, vid: int):
        f = await request.form()
        s = st()
        kind = f.get("kind")
        try:
            if kind == "images":
                ok, bad = [], []
                for up in f.getlist("files"):
                    name = await run_in_threadpool(pipeline.save_upload, s, vid, up.filename, await up.read())
                    (ok if name else bad).append(up.filename)
                msg = f"Nạp {len(ok)} ảnh." + (f" Không khớp tên: {', '.join(bad[:5])}" if bad else "")
                return back(f"/videos/{vid}", msg=msg)
            if kind == "photo":
                up = f.get("file")
                data = await up.read() if up and getattr(up, "filename", "") else None
                n = int(f["n"])
                await run_in_threadpool(pipeline.save_photo, s, vid, n, data, f.get("credit"))
                return back(f"/videos/{vid}?view=7#ph{n}", msg=f"Đã lưu ảnh thật cảnh {n}." if data else "Đã lưu nguồn ảnh.")
            if kind == "voice":
                mp3, srt = f.get("mp3"), f.get("srt")
                mp3b = await mp3.read() if mp3 and mp3.filename else None
                srtb = await srt.read() if srt and srt.filename else None
                await run_in_threadpool(pipeline.save_voice, s, vid, mp3b, srtb, mp3.filename if mp3 else "voice.mp3")
            if kind == "thumb_bg":
                up = f.get("file")
                d = s.video_dir(vid)
                (d / "thumb-bg.png").write_bytes(await up.read())
                pipeline.compose_thumb(s, vid)
            if kind == "music":
                up = f.get("file")
                (s.video_dir(vid) / "music.mp3").write_bytes(await up.read())
        except Exception as e:  # noqa: BLE001
            return back(f"/videos/{vid}", err=e)
        return back(f"/videos/{vid}")

    @app.get("/videos/{vid}/images", response_class=HTMLResponse)
    def video_images(request: Request, vid: int):
        s = st()
        v = s.get("videos", vid)
        d = s.video_dir(vid)
        by_n = {sc["n"]: sc for sc in (v.get("scenes") or [])}
        refs = [{"file": c["ref"], "name": c["name"], "scenes": c["scenes"]}
                for c in (v.get("cast", {}).get("characters", []) + v.get("cast", {}).get("locations", []))
                if (d / c["ref"]).exists()]
        scenes = []
        for p in sorted(d.glob("scene-*.png")):
            n = int(p.stem.split("-")[1])
            sc = by_n.get(n, {})
            scenes.append({"file": p.name, "n": n, "text": sc.get("text", ""), "visual": sc.get("visual", ""),
                           "start": sc.get("start"), "kb": p.stat().st_size // 1024})
        missing = [sc["n"] for sc in (v.get("scenes") or []) if not (d / f"scene-{sc['n']:03d}.png").exists()]
        return render(request, "images.html", v=v, refs=refs, scenes=scenes, missing=missing,
                      thumb=(d / "thumbnail.jpg").exists())

    @app.get("/videos/{vid}/prompts/{which}.txt", response_class=PlainTextResponse)
    def video_prompts(vid: int, which: str):
        s = st()
        if which == "refs":
            return pipeline.ref_prompts(s, vid)
        if which == "narration":
            return pipeline.narration_text(s.get("videos", vid))
        return pipeline.scene_prompts(s, vid, only_missing=which == "missing")

    # ---- đo ngách ------------------------------------------------------------
    @app.get("/scan", response_class=HTMLResponse)
    def scan_page(request: Request):
        res = scan.load(st())
        niches = scan.ranked(res)
        top = [n for n in niches if n["verdict"] != "đỏ"][:5]
        import markdown

        md = scan.summary_path()
        summary = markdown.markdown(md.read_text(encoding="utf-8"), extensions=["tables"]) if md.exists() else ""
        return render(request, "scan.html", niches=niches, top=top, updated=res.get("updated"), st=scan.status(),
                      summary=summary,
                      catalog=scan.NICHES, max_ch=scan.MAX_CHANNELS, notable=scan.notable)

    @app.post("/scan/run")
    async def scan_run(request: Request):
        f = await form(request)
        ids = [f["id"]] if f.get("id") else None
        if not scan.run_background(st(), ids):
            return back("/scan", err="Đang đo rồi, chờ xong đã.")
        return back("/scan", msg="Đã bắt đầu đo — tải lại trang sau vài phút.")

    guide_dir = Path(__file__).resolve().parents[3] / "docs" / "guide"

    @app.get("/guide", response_class=HTMLResponse)
    @app.get("/guide/{path:path}", response_class=HTMLResponse)
    def guide(request: Request, path: str = "README.md"):
        import markdown

        p = (guide_dir / path).resolve()
        if not str(p).startswith(str(guide_dir.resolve())) or not p.exists():
            return PlainTextResponse("Chưa có bản sao guide — chạy scripts/sync_guide.py", status_code=404)
        if p.suffix != ".md":
            return FileResponse(p)
        html = markdown.markdown(p.read_text(encoding="utf-8"), extensions=["tables", "fenced_code"])
        return render(request, "doc.html", body=html)

    @app.get("/files/{vid}/{name}")
    def video_file(vid: int, name: str):
        p = (st().video_dir(vid) / name).resolve()
        if not str(p).startswith(str(st().video_dir(vid).resolve())) or not p.exists():
            return PlainTextResponse("not found", status_code=404)
        return FileResponse(p)

    return app


def _imagegen_info(store):
    from . import imagegen

    gen = imagegen.make(store)
    return {"on": gen is not None, "model": gen.model if gen else "", "cost": gen.cost_per_image() if gen else 0}


def _lines(s: str) -> list[str]:
    return [x.strip() for x in (s or "").splitlines() if x.strip()]


def main():
    import uvicorn

    print("YT Faceless Studio → http://127.0.0.1:8765")
    import os

    reload = os.environ.get("YTSTUDIO_RELOAD") == "1"
    if reload:  # dev: tự nạp lại khi sửa code
        uvicorn.run("ytstudio.web:dev_app", host="127.0.0.1", port=8765, reload=True,
                    reload_dirs=[str(HERE)])
    else:
        uvicorn.run(create_app(), host="127.0.0.1", port=8765)


def dev_app():
    return create_app()
