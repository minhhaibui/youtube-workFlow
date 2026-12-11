"""Ô 1 · Tìm ngách (Phần C) as a persisted, step-by-step run."""
from __future__ import annotations

from datetime import date

from . import niche, prompts, schemas
from .youtube import YouTubeAPI, parse_apify_csv, search_score


def new_run(store, market: str = "US · English", name: str = "") -> int:
    return store.insert("niche_runs", {
        "name": name or "Lượt tìm ngách", "market": market, "started": date.today().isoformat(),
        "scout": None, "template": "", "phrase": "", "angle": "",
        "rulers": [], "kho": [], "groups": [], "table": [],
        "test1": {}, "chosen_group": "", "new_topics": [], "count_new": 0, "test2": {},
        "openers": [], "done": False, "log": [],
    })


def _log(run, msg):
    run.setdefault("log", []).append(msg)


def _yt(store) -> YouTubeAPI:
    return YouTubeAPI(store.get_setting("youtube_api_key"))


def load_videos(store, source: str, csv_text: str = "", channel_name: str = "") -> tuple[dict, list[dict], list[str]]:
    """Lấy video một kênh: CSV Apify, hoặc URL (YouTube Data API nếu có key, không thì đọc thẳng trang YouTube)."""
    if csv_text.strip():
        vids, warns = parse_apify_csv(csv_text, channel_name or None)
        name = channel_name or (vids[0]["channel"] if vids else "?")
        for v in vids:
            v["channel"] = name
        return {"title": name, "url": source, "subs": None, "total_views": None}, vids, warns
    if not store.get_setting("youtube_api_key"):
        from .scan import channel_videos          # không key → đọc thẳng tab Videos (không cookie)
        return channel_videos(source, limit=100)
    ch, vids = _yt(store).channel_videos(source, limit=100)
    warns = []
    if sum(v["views"] for v in vids) > (ch["total_views"] or 10**18):
        warns.append("Kiểm 2: tổng view các dòng > tổng view kênh — có dòng rác.")
    return ch, vids, warns


# ---- Bước 1 -----------------------------------------------------------------
def step1(store, llm, run: dict, source: str, csv_text: str = "", channel_name: str = "", today=None) -> dict:
    ch, vids, warns = load_videos(store, source, csv_text, channel_name)
    res = niche.step1_scout(vids, today)
    scout = {"channel": ch["title"], "url": ch.get("url") or source, "subs": ch.get("subs"), "videos": len(vids),
             "warnings": warns, **res}
    run["scout"] = scout
    if res["template"]["phrase"]:
        titles = [v["title"] for v in niche.latest(niche.content_only(vids), 40)]
        system, prompt = prompts.read_angle({"channel": ch["title"], "phrase": res["template"]["phrase"],
                                             "count": res["template"]["count"], "total": res["template"]["total"],
                                             "titles": titles})
        out = llm.run("read_angle", schemas.AngleRead, system, prompt,
                      {"phrase": res["template"]["phrase"], "titles": titles})
        run["phrase"] = res["template"]["phrase"]
        run["template"] = out.template
        run["angle"] = out.angle
    _log(run, f"Bước 1: {ch['title']} — {'QUA' if res['passed'] else 'RỚT'} 3 cửa")
    store.save("niche_runs", run)
    return run


# ---- Bước 2 -----------------------------------------------------------------
def suggest_rulers(store, run: dict) -> list[dict]:
    if not run.get("phrase"):
        return []
    yt = _yt(store)
    found = yt.search_channels_by_template(run["phrase"], this_year=True)
    if len(found) < 3:  # luật guide: ra dưới 3 kênh thì TẮT lọc, gõ lại
        found = yt.search_channels_by_template(run["phrase"], this_year=False)
    return found


def add_ruler(store, run: dict, source: str, csv_text: str = "", channel_name: str = "", today=None) -> dict:
    ch, vids, warns = load_videos(store, source, csv_text, channel_name)
    res = niche.ruler_check(ch["title"], vids, run["phrase"], today)
    res.update({"url": ch.get("url") or source, "subs": ch.get("subs"), "warnings": warns,
                "thumbs": [v.get("thumb") for v in sorted(vids, key=lambda v: -v["views"])[:2] if v.get("thumb")]})
    run["rulers"] = [r for r in run["rulers"] if r["channel"] != res["channel"]] + [res]
    run["kho"] = niche.build_kho(run["rulers"])
    run["groups"], run["table"] = [], []
    _log(run, f"Bước 2: {ch['title']} — {'VÀO KHO' if res['in_kho'] else 'loại: ' + res['reason']}")
    store.save("niche_runs", run)
    return run


def remove_ruler(store, run: dict, channel: str) -> dict:
    run["rulers"] = [r for r in run["rulers"] if r["channel"] != channel]
    run["kho"] = niche.build_kho(run["rulers"])
    run["groups"], run["table"] = [], []
    store.save("niche_runs", run)
    return run


def ruler_count(run) -> int:
    return sum(1 for r in run["rulers"] if r["in_kho"])


# ---- Bước 3 -----------------------------------------------------------------
def group(store, llm, run: dict) -> dict:
    topics = [r["topic"] for r in run["kho"]]  # CHỈ tên, không view, không bội số
    system, prompt = prompts.group_topics({"topics": topics, "template": run["template"]})
    out = llm.run("group_topics", schemas.Grouping, system, prompt, {"topics": topics, "template": run["template"]})
    if len(out.groups) != len(topics):
        raise ValueError(f"AI trả {len(out.groups)} dòng nhóm cho {len(topics)} chủ đề — lệch dòng, chạy lại.")
    set_groups(store, run, out.groups)
    return run


def set_groups(store, run: dict, groups: list[str]) -> dict:
    run["groups"] = [g.strip().upper() for g in groups]
    run["table"] = niche.group_table(run["kho"], run["groups"])
    _log(run, f"Bước 3: chia {len(set(run['groups']))} nhóm")
    store.save("niche_runs", run)
    return run


def test_queries(store, run: dict, queries: list[str]) -> dict[str, int]:
    """Gõ thử: YouTube Data API nếu có key, không thì đọc thẳng trang kết quả tìm kiếm (vùng Mỹ, không cookie)."""
    if store.get_setting("youtube_api_key"):
        yt = _yt(store)
        return {q: search_score(yt.search_videos(q, n=20)) for q in queries if q.strip()}
    from .scan import search_videos
    return {q: search_score(search_videos(q, n=20)) for q in queries if q.strip()}


def group_test(store, run: dict, group_name: str, queries: list[str] | None = None, scores: dict | None = None) -> dict:
    """Gõ thử lần 1 cho một nhóm — 3 chủ đề CÓ SẴN trong kho, lấy điểm ở giữa."""
    row = next(t for t in run["table"] if t["group"] == group_name)
    queries = queries or [f"history of {t}" if "history" in run["phrase"] else t for t in row["topics"][:3]]
    scores = scores or test_queries(store, run, queries)
    vals = sorted(scores.values())
    run["test1"][group_name] = {"scores": scores, "median": vals[len(vals) // 2] if vals else 0}
    store.save("niche_runs", run)
    return run


def choose_group(store, llm, run: dict, group_name: str, n: int = 20) -> dict:
    run["chosen_group"] = group_name
    all_topics = [r["topic"] for r in run["kho"]]
    ctx = {"template": run["template"], "group": group_name, "all_topics": all_topics, "n": n}
    system, prompt = prompts.list_topics(ctx)
    out = llm.run("list_topics", schemas.TopicList, system, prompt, ctx)
    run["new_topics"] = [t.model_dump() for t in out.topics]
    run["count_new"] = min(out.count_new, len(out.topics))
    run["land"] = niche.land_verdict(run["count_new"])
    _log(run, f"Bước 3: chọn {group_name}, kê được {run['count_new']} chủ đề mới ({run['land']})")
    store.save("niche_runs", run)
    return run


def topic_test(store, run: dict, topics: list[str], scores: dict | None = None) -> dict:
    scores = scores or test_queries(store, run, topics)
    run["test2"].update(scores)
    store.save("niche_runs", run)
    return run


def finalize(store, run: dict, openers: list[str]) -> dict:
    run["openers"] = [o for o in openers if o.strip()][:3]
    run["done"] = True
    store.save("niche_runs", run)
    return run


def roadmap_candidates(run: dict) -> list[dict]:
    """Kho nhóm thắng (xếp theo bội số thật) + chủ đề máy kê."""
    g = run.get("chosen_group")
    rows = [r for r, grp in zip(run["kho"], run.get("groups", [])) if grp == g]
    seen, out = set(), []
    for r in sorted(rows, key=lambda r: -(r["multiple"] or 0)):
        k = r["topic"].lower()
        if k not in seen:
            seen.add(k)
            out.append({"topic": r["topic"], "source": f"kho ×{r['multiple']} · {r['channel']}", "keep": True})
    for t in run.get("new_topics", []):
        if t["topic"].lower() not in seen:
            seen.add(t["topic"].lower())
            out.append({"topic": t["topic"], "source": "máy kê", "keep": True})
    return out
