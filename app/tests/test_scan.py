"""Đo ngách: phân tích trang YouTube, cờ kênh, điểm ngách, tab /scan — bằng trang giả, không gọi mạng."""
import json

from fastapi.testclient import TestClient

from ytstudio import scan
from ytstudio.store import Store
from ytstudio.web import create_app


def page(data: dict) -> str:
    return f'<script>var ytInitialData = {json.dumps(data)};</script><script>x()</script>'


def search_page(hits):  # hits: [(handle, channel, title, views)]
    return page({"contents": [{"videoRenderer": {
        "title": {"runs": [{"text": t}]}, "viewCountText": {"simpleText": f"{v:,} views"},
        "ownerText": {"runs": [{"text": ch, "navigationEndpoint": {"browseEndpoint": {"canonicalBaseUrl": h}}}]}}}
        for h, ch, t, v in hits]})


def channel_page(name, subs, nvid, videos):  # videos: [(title, views_text)]
    return page({"metadata": {"channelMetadataRenderer": {"title": name}},
                 "header": {"a": f"{subs} subscribers", "b": f"{nvid} videos"},
                 "items": [{"lockupViewModel": {
                     "contentImage": {"thumbnailViewModel": {"overlays": [{"text": "12:34"}]}},
                     "metadata": {"lockupMetadataViewModel": {
                         "title": {"content": t},
                         "metadata": {"contentMetadataViewModel": {"metadataRows": [{"metadataParts": [
                             {"text": {"content": v}}, {"text": {"content": "3 weeks ago"}}]}]}}}}}}
                     for t, v in videos]})


CHANNELS = {
    # kênh nhỏ đang sống, có khuôn đuôi → P
    "/@small": channel_page("Small Win", "6.3K", "8", [(f"Every {x} Explained in 9 Minutes", "24K views")
                                                      for x in "ABCDEFGH"]),
    # kênh trẻ thắng lớn → Y
    "/@young": channel_page("Young Win", "51.9K", "7", [(f"Saturn {i}", "244K views") for i in range(7)]),
    # kênh nhỏ làm mà không ai xem → D
    "/@dead": channel_page("Dead", "120", "30", [(f"Video {i}", "40 views") for i in range(20)]),
    # kênh to
    "/@big": channel_page("Big", "3.1M", "882", [(f"Big {i}", "984K views") for i in range(20)]),
}


def fake_fetch(url: str) -> str:
    if "/results?" in url:
        return search_page([("/@small", "Small Win", "Every Star Explained", 30000),
                            ("/@young", "Young Win", "Saturn", 1_900_000),
                            ("/@dead", "Dead", "Space", 12), ("/@big", "Big", "Big", 5_000_000)])
    for h, html in CHANNELS.items():
        if f"youtube.com{h}/videos" in url:
            return html
    return ""


def test_parse_count():
    assert scan.parse_count("1,234 views") == 1234
    assert scan.parse_count("33.5K") == 33500
    assert scan.parse_count("1.9M views") == 1_900_000
    assert scan.parse_count("No views") == 0
    assert scan.parse_count("") is None
    assert scan.parse_count("•") is None and scan.parse_count(".") is None


def test_parse_channel_and_search():
    c = scan.parse_channel(scan.initial_data(CHANNELS["/@small"]))
    assert c["name"] == "Small Win" and c["subs"] == 6300 and c["videos"] == 8
    assert c["latest"][0] == {"title": "Every A Explained in 9 Minutes", "views": 24000, "age": "3 weeks ago",
                              "length": "12:34"}
    hits = scan.parse_search(scan.initial_data(fake_fetch("https://www.youtube.com/results?x")))
    assert [h["handle"] for h in hits] == ["/@small", "/@young", "/@dead", "/@big"]


def test_template_head_and_tail():
    assert scan.template_of(["The ENTIRE History of Japan", "The Entire History of Rome", "Vikings"]) \
        == "entire history of [X]  (2/3)"
    assert scan.template_of(["Every Star Explained in 9 Minutes", "Black Holes Explained in 14 Minutes",
                             "Saturn is big"]) == "[X] explained in minutes  (2/3)"
    assert scan.template_of(["a b", "c d", "e f"]) == ""


def test_flags():
    assert scan.flags({"subs": 6300, "median": 24000, "videos": 8}) == ["P"]
    assert scan.flags({"subs": 51900, "median": 244000, "videos": 7}) == ["Y"]
    assert scan.flags({"subs": 6300, "median": 244000, "videos": 7}) == ["P", "Y"]
    assert scan.flags({"subs": 120, "median": 40, "videos": 30}) == ["D"]
    assert scan.flags({"subs": None, "median": None, "videos": None}) == []
    assert scan.flags({"subs": 450_000, "median": 976_000, "videos": 33}) == []      # quá to, không còn là "trẻ"
    assert scan.flags({"subs": 4_170_000, "median": 112_000, "videos": 16_000}) == ["M"]   # CNBC
    assert scan.flags({"subs": 88_900, "median": 188_000, "videos": 22, "recent": 5_700}) == ["Y", "↓"]


def test_falling_channel_is_not_evidence():
    n = {"id": "x", "channels": [dict(subs=88_900, videos=22, latest=[{"title": f"t{i}", "views": 5_000}
                                   for i in range(5)] + [{"title": f"o{i}", "views": 300_000} for i in range(15)])]}
    scan.rescore(n)
    assert "↓" in n["channels"][0]["flags"] and n["young"] == 0 and n["verdict"] == "đỏ"


def test_measure_scores_niche():
    n = scan.measure(scan.NICHES[0], fake_fetch)
    by = {c["handle"]: c for c in n["channels"]}
    assert by["/@small"]["flags"] == ["P"] and by["/@small"]["template"] == "every [X] explained in minutes  (8/8)"
    assert by["/@young"]["flags"] == ["Y"] and by["/@dead"]["flags"] == ["D"] and by["/@big"]["flags"] == []
    assert (n["pass"], n["young"], n["small"], n["dead"]) == (1, 1, 2, 1)
    assert n["measured"] == 3 + 2 + 1          # P + Y + cầu lớn (trung vị 984K); chết 1/2 < 60% nên không trừ
    assert n["verdict"] == "xanh"
    assert [c["handle"] for c in scan.notable(n, 2)] == ["/@young", "/@small"]


def test_dead_niche_is_red():
    def dead_only(url):
        if "/results?" in url:
            return search_page([(f"/@d{i}", "D", "x", 1) for i in range(4)])
        return CHANNELS["/@dead"]
    n = scan.measure(scan.NICHES[0], dead_only)
    assert n["dead"] == 4 and n["measured"] == -2 and n["verdict"] == "đỏ"


def test_run_merges_and_ranks(tmp_path):
    store = Store(tmp_path)
    ids = [d["id"] for d in scan.NICHES[:2]]
    scan.run(store, ids[:1], fetch=fake_fetch, workers=1)
    r = scan.run(store, ids[1:], fetch=fake_fetch, workers=1)   # đo ngách khác → giữ ngách cũ
    assert {n["id"] for n in r["niches"]} == set(ids)
    assert scan.load(store)["updated"]
    ranked = scan.ranked(r)
    assert ranked[0]["score"] >= ranked[1]["score"]
    assert not scan.status()["running"]


def test_scan_tab(tmp_path):
    store = Store(tmp_path)
    c = TestClient(create_app(store))
    r = c.get("/scan")
    assert r.status_code == 200 and "Chưa có dữ liệu" in r.text
    scan.run(store, [scan.NICHES[0]["id"]], fetch=fake_fetch, workers=1)
    r = c.get("/scan")
    assert r.status_code == 200
    assert "Điểm cao nhất" in r.text and "Small Win" in r.text and "6,3K" in r.text
    assert 'href="/scan"' in c.get("/").text


# ---- lấy trọn tab Videos (thay CSV Apify ở ô ①) ---------------------------------
def lockup(vid, title, views, age, length="12:34"):
    return {"lockupViewModel": {"contentId": vid,
            "contentImage": {"thumbnailViewModel": {"overlays": [{"text": length}]}},
            "metadata": {"lockupMetadataViewModel": {"title": {"content": title},
                "metadata": {"contentMetadataViewModel": {"metadataRows": [{"metadataParts": [
                    {"text": {"content": views}}, {"text": {"content": age}}]}]}}}}}}


def test_age_to_days_and_channel_url():
    assert scan.age_to_days("3d ago") == 3 and scan.age_to_days("2 weeks ago") == 14
    assert scan.age_to_days("Streamed 1 month ago") == 30.4 and scan.age_to_days("1mo ago") == 30.4
    assert round(scan.age_to_days("2y ago")) == 730 and scan.age_to_days("12h ago") == 0
    assert scan.age_to_days("") is None
    for src in ("@Blunt", "Blunt", "https://www.youtube.com/@Blunt/featured", "https://www.youtube.com/@Blunt?si=x"):
        assert scan.channel_url(src) == "https://www.youtube.com/@Blunt/videos"


def test_channel_videos_pages_rss_and_estimated_dates():
    from datetime import date

    first = page({"metadata": {"channelMetadataRenderer": {"title": "Blunt", "externalId": "UC1"}},
                  "header": {"a": "33.8K subscribers", "b": "3 videos"},
                  "items": [lockup("aaaaaaaaaaa", "Every Galaxy Explained in 10 Minutes", "305K", "2mo ago", "10:06"),
                            {"continuationItemRenderer": {"x": {"continuationCommand": {"token": "SORT"}}}},
                            {"continuationItemRenderer": {"y": {"continuationCommand": {"token": "GRID"}}}}]})
    first += '"INNERTUBE_API_KEY":"K","INNERTUBE_CLIENT_VERSION":"2.1"'
    rss = "<entry><yt:videoId>aaaaaaaaaaa</yt:videoId><title>x</title><published>2026-07-20T10:00:00+00:00</published></entry>"
    posts = []

    def fetch(url):
        return rss if "feeds/videos.xml?channel_id=UC1" in url else first if url.endswith("@Blunt/videos") else ""

    def post(url, body):
        posts.append(body["continuation"])
        if body["continuation"] == "GRID":        # chỉ mã của lưới video mới ra video
            return {"items": [lockup("bbbbbbbbbbb", "Every Moon Explained in 10 Minutes", "81K", "3 weeks ago"),
                              lockup("ccccccccccc", "Old one", "1.2M", "1 year ago", "1:07:40")]}
        return {}

    ch, vids, warns = scan.channel_videos("@Blunt", fetch=fetch, post=post, today=date(2026, 9, 25))
    assert ch == {"title": "Blunt", "url": "https://www.youtube.com/@Blunt", "subs": 33800.0, "total_views": None}
    assert posts == ["SORT", "GRID"]
    assert [v["views"] for v in vids] == [305000, 81000, 1200000]
    assert vids[0]["date"] == "2026-07-20"                        # ngày chính xác từ RSS
    assert vids[1]["date"] == "2026-09-04" and vids[2]["date"] == "2025-09-25"   # ước từ '… ago'
    assert vids[2]["duration_s"] == 4060 and vids[0]["url"].endswith("aaaaaaaaaaa")
    assert "2 video lấy ngày ƯỚC" in warns[0]


def test_niche_step1_without_api_key_reads_youtube(tmp_path, monkeypatch):
    from ytstudio import niche_flow
    from ytstudio.llm import FakeLLM

    store = Store(tmp_path)
    seen = {}

    def fake(src, limit=100):
        seen["src"] = src
        vids = [{"id": str(i), "channel": "Blunt", "channel_id": "", "title": f"Every {i} Explained in 9 Minutes",
                 "views": 100000 + i, "date": f"2026-0{1 + i % 8}-10", "duration_s": 600, "live": False, "url": "",
                 "thumb": None} for i in range(12)]
        return {"title": "Blunt", "url": src, "subs": 33800, "total_views": None}, vids, []

    monkeypatch.setattr(scan, "channel_videos", fake)
    run = store.get("niche_runs", niche_flow.new_run(store))
    run = niche_flow.step1(store, FakeLLM(), run, "https://www.youtube.com/@Blunt")
    assert seen["src"] == "https://www.youtube.com/@Blunt" and run["scout"]["channel"] == "Blunt"
    assert run["scout"]["gates"]["khuon"]


def test_search_test_without_key_counts_over_20k(tmp_path, monkeypatch):
    from ytstudio import niche_flow

    def fetch(url):
        assert "gl=US" in url and "sp=EgIQAQ" in url
        return search_page([("/@a", "A", "x", 25000), ("/@b", "B", "y", 19000), ("/@c", "C", "z", 1_700_000)])

    vids = scan.search_videos("q", fetch=fetch)
    assert [v["views"] for v in vids] == [25000, 19000, 1700000]
    monkeypatch.setattr(scan, "search_videos", lambda q, n=20: vids)
    assert niche_flow.test_queries(Store(tmp_path), {}, ["Every Star Explained", " "]) == {"Every Star Explained": 2}
