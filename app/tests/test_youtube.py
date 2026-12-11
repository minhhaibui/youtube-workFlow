import httpx
import pytest

from ytstudio.youtube import YouTubeAPI, YouTubeError, parse_apify_csv, parse_duration, search_score


def fake_api():
    def handler(req: httpx.Request):
        p, q = req.url.path, dict(req.url.params)
        assert q["key"] == "K"
        if p.endswith("/channels"):
            assert q.get("forHandle") == "@genius"
            return httpx.Response(200, json={"items": [{"id": "UC" + "x" * 22, "snippet": {"title": "Genius History"},
                "statistics": {"subscriberCount": "9640", "viewCount": "800000", "videoCount": "3"},
                "contentDetails": {"relatedPlaylists": {"uploads": "UU1"}}}]})
        if p.endswith("/playlistItems"):
            return httpx.Response(200, json={"items": [{"contentDetails": {"videoId": f"v{i}"}} for i in range(3)]})
        if p.endswith("/videos"):
            ids = q["id"].split(",")
            return httpx.Response(200, json={"items": [{"id": i, "snippet": {"title": f"The Entire History of {i}",
                "channelTitle": "Genius History", "channelId": "UCx", "publishedAt": "2026-05-01T10:00:00Z",
                "liveBroadcastContent": "none", "thumbnails": {"high": {"url": "http://t/x.jpg"}}},
                "statistics": {"viewCount": str(10000 * (n + 1))}, "contentDetails": {"duration": "PT11M2S"}}
                for n, i in enumerate(ids)]})
        if p.endswith("/search"):
            return httpx.Response(200, json={"items": [{"id": {"videoId": f"s{i}"}} for i in range(3)]})
        return httpx.Response(404)
    return YouTubeAPI("K", httpx.Client(transport=httpx.MockTransport(handler)))


def test_channel_videos_and_search():
    yt = fake_api()
    ch, vids = yt.channel_videos("https://www.youtube.com/@genius")
    assert ch["title"] == "Genius History" and len(vids) == 3
    assert vids[0]["duration_s"] == 662 and vids[0]["date"] == "2026-05-01"
    found = yt.search_channels_by_template("entire history of")
    assert found[0]["title"] == "Genius History" and found[0]["hits"] == 3
    assert search_score(yt.search_videos("x")) == 1  # chỉ 30.000 VƯỢT 20.000


def test_errors():
    with pytest.raises(YouTubeError):
        YouTubeAPI("")
    yt = YouTubeAPI("K", httpx.Client(transport=httpx.MockTransport(lambda r: httpx.Response(403))))
    with pytest.raises(YouTubeError, match="403"):
        yt.resolve_channel("@abc")


def test_parse_duration_and_csv():
    assert parse_duration("PT1H2M3S") == 3723 and parse_duration("P1DT1S") == 86401
    text = "title,viewCount,date,type\nA,\"1,234\",2026-01-02T00:00:00.000Z,video\nB,5,2026-01-03,shorts\n,9,2026-01-01,video\n"
    vids, warns = parse_apify_csv(text, "Kênh X")
    assert [v["views"] for v in vids] == [1234]
    assert any("Kiểm 1" in w for w in warns) and any("Shorts" in w for w in warns)
