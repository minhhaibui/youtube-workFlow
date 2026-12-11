from datetime import date, timedelta

from ytstudio import niche

TODAY = date(2026, 9, 22)


def v(title, views, days_ago, channel="C", dur=600):
    return {"title": title, "views": views, "date": (TODAY - timedelta(days=days_ago)).isoformat(),
            "channel": channel, "duration_s": dur, "live": False}


GENIUS = [
    v("The Genius Trap That Changed Warfare Forever", 1814, 80),
    v("How Drugs Shaped Human History", 1880, 78),
    v("How Did Ancient Humans Manage Relationships?", 1280, 75),
    v("How 5,000 Spartans BRUTALLY Avenged the 300", 5422, 70),
    v("The ENTIRE History of Iran in 11 Minutes", 541790, 60),
    v("The ENTIRE History of Las Vegas in 13 Minutes", 105554, 50),
    v("The ENTIRE History of British Empire Explained", 104544, 40),
    v("The ENTIRE History of Cape Verde in 7 Minutes", 87786, 30),
    v("The ENTIRE History of ROME in 12 Minutes", 54271, 20),
]


def test_template_genius_history_5_of_9():
    t = niche.find_template([x["title"] for x in niche.latest(GENIUS)])
    assert t == {"phrase": "entire history of", "count": 5, "total": 9}


def test_template_none_when_no_majority():
    t = niche.find_template(["Why cats purr", "How dogs bark", "Is milk good", "What is rain"])
    assert t["phrase"] is None


def test_template_short_phrase_is_still_template():
    titles = ["Every Shark Explained", "Every OS Explained", "Every Phobia Explained", "Why X"]
    assert niche.find_template(titles)["phrase"] == "every"


def test_topic_strips_tails():
    p = "entire history of"
    assert niche.topic_of("The ENTIRE History of Iran in 11 Minutes", p) == "Iran"
    assert niche.topic_of("The ENTIRE History of British Empire Explained", p) == "British Empire"
    assert niche.topic_of("The Entire History of the Mongols | Documentary", p) == "the Mongols"


def test_step1_three_gates():
    r = niche.step1_scout(GENIUS, TODAY)
    assert r["gates"] == {"khuon": True, "an_that": True, "moi": True}
    assert r["passed"]


def test_step1_truncated_scrape_fails_age_gate():
    many = [v(f"The Entire History of X{i}", 30000, 30 + i) for i in range(100)]
    r = niche.step1_scout(many, TODAY)
    assert r["truncated"] and not r["gates"]["moi"]


def test_shorts_excluded_from_template_count():
    vids = GENIUS + [v("Short clip", 10, 1, dur=40) for _ in range(20)]
    assert niche.step1_scout(vids, TODAY)["template"]["count"] == 5


def ruler(name, views, n_aged=6, n_new=3, other_prefix=None):
    vids = [v(f"The Entire History of {name}{i}", views + i * 1000, 120 + i * 10, name) for i in range(n_aged)]
    vids += [v(f"The Entire History of New{i}", 999999, 10 + i, name) for i in range(n_new)]
    if other_prefix:
        vids = [v(f"{other_prefix} song {i}", 1_000_000, 200, name) for i in range(20)]
    return vids


def test_ruler_rules():
    p = "entire history of"
    ok = niche.ruler_check("A", ruler("A", 50000), p, TODAY)
    assert ok["in_kho"] and ok["aged"] == 6
    assert all(r["multiple"] for r in ok["rows"])
    low = niche.ruler_check("B", ruler("B", 7000), p, TODAY)
    assert not low["in_kho"] and "trung vị" in low["reason"]
    young = niche.ruler_check("G", ruler("G", 50000, n_aged=2), p, TODAY)
    assert not young["in_kho"] and "chưa đủ tuổi" in young["reason"]
    music = niche.ruler_check("M", ruler("M", 0, other_prefix="Three Days Grace"), p, TODAY)
    assert not music["in_kho"] and music["reason"].startswith("khuôn KHÁC")


def test_new_videos_never_enter_kho():
    res = niche.ruler_check("A", ruler("A", 50000), "entire history of", TODAY)
    assert not any(r["topic"].startswith("New") for r in res["rows"])


def test_group_table_requires_5_videos_and_3_channels():
    kho = [{"channel": c, "topic": f"t{c}{i}", "multiple": m} for c, m in (("A", 1.5), ("B", 1.2), ("C", 1.1)) for i in range(2)]
    kho.append({"channel": "A", "topic": "war", "multiple": 5.26})
    groups = ["ĐẾ CHẾ"] * 6 + ["chiến tranh"]
    t = niche.group_table(kho, groups)
    assert t[0]["group"] == "ĐẾ CHẾ" and t[0]["eligible"] and t[0]["channels"] == 3
    war = next(x for x in t if x["group"] == "CHIẾN TRANH")
    assert not war["eligible"]  # ×5,26 nhưng 1 video 1 kênh


def test_land_and_tie():
    assert niche.land_verdict(20) == "rong" and niche.land_verdict(16) == "sat" and niche.land_verdict(9) == "can"
    assert niche.is_tie(1.26, 1.13) is False
    assert niche.is_tie(1.20, 1.13) is True


def test_gate_10():
    base = [{"title": f"v{i}", "views": 5000, "date": (TODAY - timedelta(days=200 - 8 * i)).isoformat()} for i in range(10)]
    assert niche.gate_10(base, TODAY)["state"] == "chua_dat"
    assert niche.gate_10(base[:4], TODAY)["state"] == "chua_du"
    hit = base[:3] + [{"title": "hit", "views": 25000, "date": base[3]["date"]}]
    assert niche.gate_10(hit, TODAY)["state"] == "dat"
    fresh = [{**x, "date": (TODAY - timedelta(days=80 - 7 * i)).isoformat()} for i, x in enumerate(base)]
    assert niche.gate_10(fresh, TODAY)["state"] == "cho_chin"


def test_multiples_use_median_not_mean():
    vids = [{"title": str(i), "views": x, "date": f"2026-01-{i + 1:02d}"} for i, x in enumerate([4000, 4192, 5000, 2362895, 3000])]
    moc, rows = niche.multiples_of(vids)
    assert moc == 4192
