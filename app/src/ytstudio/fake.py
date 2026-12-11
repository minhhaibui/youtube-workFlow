"""Demo-mode generators: deterministic, schema-valid outputs derived from ctx.
Good enough to walk the whole workflow and to test it; not real content."""
from __future__ import annotations

import re

GROUP_HINTS = [
    ("ĐẾ CHẾ · TRIỀU ĐẠI", r"empire|dynasty|kingdom|caliphate|ottoman|mongol|roman|byzantine|mughal|aztec|inca|khanate"),
    ("THÀNH PHỐ", r"london|paris|tokyo|york|jerusalem|edinburgh|vegas|berlin|rome|city|venice|istanbul"),
    ("CHIẾN TRANH · SỰ KIỆN", r"war|battle|revolution|crisis|collapse"),
    ("NGƯỜI CỤ THỂ", r"king|queen|napoleon|hitler|caesar|henry|alexander"),
    ("CÔNG TY · TỔ CHỨC", r"company|inc|corp|nokia|toshiba|apple|google"),
]


def _group(topic: str) -> str:
    for name, pat in GROUP_HINTS:
        if re.search(pat, topic, re.I):
            return name
    return "QUỐC GIA"


def read_angle(ctx):
    phrase = ctx["phrase"]
    return {"template": f"The {phrase.title()} [X]", "angle": f"Toàn bộ câu chuyện của [X] kể gọn từ đầu tới nay là gì?",
            "notes": "demo"}


def group_topics(ctx):
    groups = [_group(t) for t in ctx["topics"]]
    # luật: không nhóm nào chỉ 1 chủ đề
    for g in set(groups):
        if groups.count(g) == 1:
            groups = ["QUỐC GIA" if x == g else x for x in groups]
    return {"groups": groups}


_EXTRA = {
    "ĐẾ CHẾ · TRIỀU ĐẠI": ["the Byzantine Empire", "the Mughal Empire", "the Aztec Empire", "the Inca Empire",
                          "the Khmer Empire", "the Qing Dynasty", "the Holy Roman Empire", "the Mali Empire",
                          "the Songhai Empire", "the Sasanian Empire", "the Tang Dynasty", "the Achaemenid Empire",
                          "the Carolingian Empire", "the Timurid Empire", "the Seljuk Empire", "the Umayyad Caliphate",
                          "the Abbasid Caliphate", "the Majapahit Empire", "the Ming Dynasty", "the Austro-Hungarian Empire"],
}


def list_topics(ctx):
    done = " ".join(ctx["all_topics"]).lower()
    pool = _EXTRA.get(ctx["group"], [f"{ctx['group'].title()} #{i}" for i in range(1, 21)])
    new = [t for t in pool if t.lower().replace("the ", "") not in done][: ctx.get("n", 20)]
    return {"topics": [{"topic": t, "why": f"cùng loại {ctx['group']}"} for t in new], "count_new": len(new)}


def voice_profile(ctx):
    return {"opening_style": "Mở bằng một câu hỏi giật hoặc một con số lạ", "sentence_length": "câu ngắn 8-14 từ",
            "address_form": "you / we", "transitions": "So here's the thing…", "closing": "chốt bằng một câu hỏi mở",
            "rules": ["Nói như kể cho bạn nghe", "Mỗi đoạn một ý", "Dám nêu quan điểm", "Tránh từ học thuật"],
            "sample_lines": ["Here's the part nobody tells you.", "Honestly? This is where it gets weird.",
                             "So what actually happened next?"]}


def thumbnail_rules(ctx):
    return {"rules": ["Một chủ thể lớn chiếm 1/2 khung", "Nền tối, chủ thể sáng", "Chữ 3-4 từ góc trên"],
            "text_style": "chữ đậm vàng viền đen", "face_usage": "mặt cận biểu cảm mạnh", "contrast": "cao",
            "suggested_mode": "Toon cổ điển"}


def channel_names(ctx):
    base = re.sub(r"[^A-Za-z ]", "", ctx.get("niche", "History")).split() or ["History"]
    return {"names": [f"{base[0].title()} {s}" for s in ("Unfolded", "Decoded", "In Minutes", "Rewind", "Atlas",
                                                         "Uncut", "Compass", "Ledger")]}


def anti_clone(ctx):
    return {"signature_line": "Let's rewind the whole thing.", "thumbnail_color_motif": "teal + amber, bản đồ xé góc",
            "citation_style": "According to the record…"}


def aesthetic_lock(ctx):
    return {"aesthetic_lock": f"{ctx['mode']} style, clean medium outlines, warm muted palette, flat shading with soft "
                              "shadows, gentle rim light, uncluttered composition, consistent color grading in every scene"}


def ideas(ctx):
    seed = ctx.get("seed") or ""
    road = ctx.get("roadmap") or []
    topics = ([seed] if seed else []) + [t for t in road if t != seed]
    topics = (topics + ["the Byzantine Empire", "the Mughal Empire", "the Aztec Empire", "the Inca Empire",
                        "the Khmer Empire"])[:5]
    return {"ideas": [{"topic": t, "angle_fit": "khớp ANGLE", "score": 44 - 3 * i, "why": "đông người biết"}
                      for i, t in enumerate(topics)]}


def _fill(ch, topic):
    tpl = ch.get("profile", {}).get("template") or "The Entire History of [X]"
    return tpl.replace("[X]", topic)


def packaging(ctx):
    base = _fill(ctx["channel"], ctx["topic"])
    tails = ["", " in 12 Minutes", " — What Really Happened", " (Explained Simply)", " Nobody Talks About"]
    return {"titles": [{"title": base + t, "why": "theo khuôn"} for t in tails], "recommended": 0,
            "concepts": [{"concept": "Bản đồ nứt đôi, nhân vật hoảng hốt ở tiền cảnh", "emotion": "sốc",
                          "image_prompt": f"dramatic map of {ctx['topic']} cracking apart, shocked figure in foreground"},
                         {"concept": "Vương miện rơi trên nền đỏ", "emotion": "bất an",
                          "image_prompt": f"falling crown over dark red background, {ctx['topic']}"},
                         {"concept": "Trước/sau: cực thịnh vs tàn tích", "emotion": "tò mò",
                          "image_prompt": f"split image glory vs ruins, {ctx['topic']}"}],
            "thumb_text": f"{ctx['topic'].replace('the ', '').upper()[:18]}?"}


def research(ctx):
    t = ctx["topic"]
    facts = [
        {"kind": "timeline", "text": f"Khởi đầu của {t}", "source": "chưa rõ", "confidence": "low"},
        {"kind": "timeline", "text": f"Đỉnh cao của {t}", "source": "chưa rõ", "confidence": "low"},
        {"kind": "timeline", "text": f"Sụp đổ / biến đổi của {t}", "source": "chưa rõ", "confidence": "low"},
        {"kind": "number", "text": "Diện tích/dân số lúc cực thịnh (cần kiểm)", "source": "chưa rõ", "confidence": "low"},
        {"kind": "sensory", "text": "Âm thanh chợ, mùi gia vị ở kinh đô", "source": "chưa rõ", "confidence": "low"},
        {"kind": "character", "text": "Người sáng lập", "source": "chưa rõ", "confidence": "low"},
        {"kind": "character", "text": "Vị vua cuối cùng", "source": "chưa rõ", "confidence": "low"},
    ]
    return {"facts": facts, "angles": ["Từ số không tới đỉnh cao", "Một sai lầm dẫn tới sụp đổ", "Di sản còn lại hôm nay"],
            "open_questions": ["Vì sao nó sụp nhanh vậy?"]}


def script(ctx):
    t = ctx["title"]
    n = max(4, int(ctx["minutes"] * 2))
    paras = [f"What if everything you know about {t.split(' of ')[-1]} is only half the story? Stick around, because the "
             "ending is honestly not what you'd expect."]
    sig = ctx["channel"].get("profile", {}).get("anti_clone", {}).get("signature_line", "")
    for i in range(1, n):
        paras.append(("" if i > 1 or not sig else sig + " ") + f"Part {i}. So here's the thing: this chapter matters more than people think. Honestly, I find it "
                     f"the most underrated moment. The founder made a choice, and that choice kind of shaped the next "
                     f"hundred years. Let's look at what actually happened, step by step, without the myths.")
    return {"paragraphs": paras, "frame": "chronicle"}


def script_qc(ctx):
    return {"parallel_count": 0, "maxim_count": 0, "opinion_count": 3, "hook_ok": True, "facts_outside_table": [],
            "promise_kept": True, "score_40": 34, "fixes": [], "notes": "demo",
            "narrative_arc_ok": True, "insight_lines": ["Honestly, I find it the most underrated moment."] * 3,
            "reads_like_reference": False, "shock_without_story": False, "advice_on_sensitive": False,
            "policy_notes": "demo"}


def scene_visuals(ctx):
    shots = ["wide", "close", "medium", "over-shoulder", "detail", "top-down"]
    out = []
    for i, s in enumerate(ctx["scenes"]):
        chars = ["Narrator"] if i % 3 == 0 else (["Founder"] if i % 3 == 1 else [])
        loc = "Capital city" if i % 2 == 0 else "Throne room"
        fit = 3 if i % 4 == 2 else 0
        out.append({"visual": f"{loc}, {shots[i % len(shots)]} shot: " + s["text"][:80], "characters": chars,
                    "location": loc, "shot": shots[i % len(shots)], "photo_fit": fit,
                    "photo_subject": "Gold solidus of Constantine I, obverse, museum photo" if fit else "",
                    "photo_query": "solidus Constantine" if fit else ""})
    return {"scenes": out}


def casting(ctx):
    return {"characters": [{"name": c, "look": f"{c}: middle-aged, short dark hair, simple robe"} for c in ctx["characters"]],
            "locations": [{"name": l, "look": f"{l}: stone architecture, warm evening light"} for l in ctx["locations"]]}


def delivery(ctx):
    import re as _re
    sents = [x.strip() for x in _re.split(r"(?<=[.!?])\s+", ctx["script"]) if x.strip()]
    styles = ["lean in, slower, let the odd fact land", "steady narrator pace", "pick up speed, building",
              "pause before the number, then hit it", "drop to a quieter, reflective close"]
    return {"lines": [{"text": s, "style": styles[i % len(styles)]} for i, s in enumerate(sents)], "notes": "demo"}


def metadata(ctx):
    return {"description": f"{ctx['title']} — the whole story, told simply.\n\nSubscribe for more.",
            "tags": [w for w in re.findall(r"[A-Za-z]+", ctx["title"]) if len(w) > 3][:10] or ["history"],
            "chapter_titles": [f"Chapter {i + 1}" for i in range(len(ctx["section_starts"]))]}


GENERATORS = {f.__name__: f for f in (
    read_angle, group_topics, list_topics, voice_profile, thumbnail_rules, channel_names, anti_clone, aesthetic_lock,
    ideas, packaging, research, script, script_qc, scene_visuals, casting, metadata, delivery)}
