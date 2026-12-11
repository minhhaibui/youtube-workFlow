"""Prompts for each AI step. Rules come from docs/guide (Phần B/C). Each builder
returns (system, prompt)."""
from __future__ import annotations

import json

SYSTEM_BASE = (
    "Bạn là nhân viên của một xưởng làm video YouTube faceless. Người dùng là đạo diễn: "
    "máy đề xuất, người duyệt. Chỉ dựa vào dữ liệu được đưa; không bịa số, không bịa nguồn. "
    "Nếu không làm được đủ, nói thẳng số lượng làm được."
)


def _channel_block(ch: dict) -> str:
    p = ch.get("profile", {})
    return (
        f"KÊNH: {ch.get('name')}\nThị trường/ngôn ngữ: {p.get('market', 'US · English')}\n"
        f"Niche: {p.get('niche', '')}\nKHUÔN tiêu đề: {p.get('template', '')}\n"
        f"ANGLE (lời hứa, khoá vĩnh viễn): {p.get('angle', '')}\n"
        f"Đuôi tiêu đề: {p.get('title_tail', '')}\n"
        f"Giọng kể: {json.dumps(p.get('voice', {}), ensure_ascii=False)}\n"
        f"Câu chữ ký: {p.get('anti_clone', {}).get('signature_line', '')}\n"
    )


def lang_of(ch: dict) -> str:
    return ch.get("profile", {}).get("language", "English")


# ---- Phần C ---------------------------------------------------------------
def read_angle(ctx):
    titles = "\n".join(f"- {t}" for t in ctx["titles"])
    return SYSTEM_BASE, (
        f"Kênh: {ctx['channel']}. Code đã đếm: cụm mở đầu lặp quá nửa là \"{ctx['phrase']}\" "
        f"({ctx['count']}/{ctx['total']} tiêu đề).\n\nToàn bộ tiêu đề của kênh:\n{titles}\n\n"
        "1. Viết KHUÔN dạng có đúng MỘT chỗ trống [X] (cắt phần đuôi thay đổi như 'in N Minutes').\n"
        "2. Viết ANGLE: câu hỏi mà MỌI video của kênh đều trả lời (lời hứa với người xem).\n"
        "⛔ Không đoán sub hay tuổi kênh. Không viết tiêu đề mới. Chỉ đọc dữ liệu trên."
    )


def group_topics(ctx):
    rows = "\n".join(ctx["topics"])
    return SYSTEM_BASE, (
        f"Dưới đây là danh sách chủ đề của các video YouTube, mỗi dòng một chủ đề.\nKhuôn của tôi là: {ctx['template']}\n\n"
        "1. Xếp chúng vào 4 đến 7 NHÓM, theo LOẠI của chủ đề (ví dụ: thành phố · quốc gia · đế chế · người cụ thể · "
        "chiến tranh · công ty). Tên nhóm tiếng Việt, VIẾT HOA.\n2. Mỗi chủ đề vào ĐÚNG MỘT nhóm.\n"
        f"3. Trả về mảng groups có ĐÚNG {len(ctx['topics'])} phần tử, cùng thứ tự dòng vào. Chủ đề trùng thì giữ từng dòng.\n"
        "⛔ Không tạo nhóm chỉ có 1 chủ đề (cho vào nhóm gần nhất). Không chia 2-3 nhóm quá to hay 10 nhóm vụn. "
        "Không bình luận chủ đề nào hay hơn.\n\n" + rows
    )


def list_topics(ctx):
    rows = "\n".join(ctx["all_topics"])
    return SYSTEM_BASE, (
        f"Tôi đang làm kênh YouTube theo khuôn: {ctx['template']}\nTôi chọn nhóm chủ đề: {ctx['group']}\n\n"
        f"Đây là TOÀN BỘ chủ đề mà các kênh mẫu ĐÃ LÀM RỒI:\n{rows}\n\n"
        "Kê chủ đề CHƯA có trong danh sách (trùng một phần cũng tính là đã có: có 'Egypt' thì 'Ancient Egypt' là đã có).\n"
        f"1. Kê tối đa {ctx.get('n', 20)} chủ đề KHÁC cùng nhóm này.\n2. Xếp theo mức NHIỀU NGƯỜI BIẾT, đông nhất lên đầu "
        "(đông người biết, KHÔNG phải lạ và độc).\n3. Mỗi chủ đề một câu ngắn vì sao thuộc nhóm.\n"
        "⛔ Không bịa chủ đề không có thật. Không đề xuất chủ đề quá hẹp. Kê không nổi thì count_new = số thật, đừng độn."
    )


# ---- Dựng kênh ------------------------------------------------------------
def voice_profile(ctx):
    samples = "\n\n".join(ctx["samples"])
    return SYSTEM_BASE, (
        f"Rút GIỌNG KỂ (văn phong) từ các mẫu của kênh học giọng '{ctx['channel']}'. Không rút chủ đề, không rút ANGLE.\n"
        "Mô tả: cách mở đầu, độ dài câu, xưng hô, cách chuyển ý, cách kết; 5-8 luật viết cụ thể; 3 câu mẫu MỚI "
        f"theo đúng giọng đó (ngôn ngữ: {ctx.get('language', 'English')}).\n\nMẪU:\n{samples}"
    )


def thumbnail_rules(ctx):
    return SYSTEM_BASE, (
        "Đây là các thumbnail ăn nhất của các kênh làm thước. Rút LUẬT thumbnail (bố cục · kiểu chữ · mặt người · "
        "tương phản) để kênh mới HỌC CÁCH LÀM — không chép bộ mặt (nhân vật, logo, bảng màu chữ ký). "
        "Gợi ý 1 mode trong: Người que, Flat vector, Chibi, Toon cổ điển, Anime, Màu nước, Cổ tích thiếu nhi, "
        "Cắt giấy, Đất nặn 3D, Điện ảnh, Pixel 8-bit.\nTiêu đề đi kèm:\n" + "\n".join(ctx["titles"])
    )


def channel_names(ctx):
    return SYSTEM_BASE, (
        f"Gợi 8 tên kênh YouTube ({ctx.get('language', 'English')}) cho niche '{ctx['niche']}' với ANGLE "
        f"'{ctx['angle']}'. Ngắn, dễ nhớ, không trùng tên kênh mẫu: {', '.join(ctx.get('avoid', []))}."
    )


def anti_clone(ctx):
    return SYSTEM_BASE, (
        f"Kênh '{ctx['name']}' (niche {ctx['niche']}, ANGLE: {ctx['angle']}) học cách làm từ: "
        f"{', '.join(ctx.get('refs', []))}. Đề xuất 3 quyết định RIÊNG để không thành bản sao: "
        "① câu chữ ký mở/chốt, ② màu + motif thumbnail nhìn là biết kênh này, ③ cách dẫn nguồn."
    )


def aesthetic_lock(ctx):
    return SYSTEM_BASE, (
        f"Viết câu khoá phong cách (~40 từ, tiếng Anh) cho mode '{ctx['mode']}'. Chỉ tả nét · màu · đổ bóng · "
        "ánh sáng · tông. TUYỆT ĐỐI không tả cơ thể/tỉ lệ nhân vật. Ngắn, chắc, không mâu thuẫn."
    )


# ---- Dây chuyền video -----------------------------------------------------
def ideas(ctx):
    ch = ctx["channel"]
    seed = ctx.get("seed") or "(chưa có — gợi ý từ lộ trình)"
    road = "\n".join(f"- {t}" for t in ctx.get("roadmap", []))
    return SYSTEM_BASE + "\n" + _channel_block(ch), (
        f"Chủ đề gợi ý: {seed}\nLộ trình chờ làm:\n{road}\n\n"
        "Đưa 5 ý tưởng video (mỗi ý = một CHỦ ĐỀ điền vào KHUÔN, giữ nguyên ANGLE). Trường topic CHỈ ghi phần điền vào [X] "
        "(vd. 'the Byzantine Empire'), KHÔNG ghi cả tiêu đề. Chấm mỗi ý /50: trần người xem "
        "(đông người biết/tìm), độ hợp ANGLE, có con số sốc/nghịch lý để đóng gói. Ý đầu tiên phải là chủ đề gợi ý nếu có."
    )


def packaging(ctx):
    ch = ctx["channel"]
    return SYSTEM_BASE + "\n" + _channel_block(ch), (
        f"Chủ đề video: {ctx['topic']}\nLuật thumbnail của kênh: {json.dumps(ch.get('profile', {}).get('thumb_rules', {}), ensure_ascii=False)}\n\n"
        f"ĐÓNG GÓI TRƯỚC khi viết (ngôn ngữ tiêu đề: {lang_of(ch)}):\n"
        "- 5 tiêu đề, đều theo đúng KHUÔN + đuôi tiêu đề của kênh; tạo KHOẢNG TRỐNG TÒ MÒ (hé đủ để tò mò, không lộ hết).\n"
        "- 3 concept thumbnail: bố cục + cảm xúc mạnh trên mặt (biểu cảm ăn hơn kỹ thuật) + image_prompt tiếng Anh để vẽ nền.\n"
        "- thumb_text: 3-6 từ lấy từ tiêu đề, là cú đấm cảm xúc, KHÔNG chép nguyên tiêu đề.\n"
        + (f"\nGÓP Ý lần trước (đã KILL): {ctx['feedback']}" if ctx.get("feedback") else "")
    )


def research(ctx):
    ch = ctx["channel"]
    notes = ctx.get("notes") or "(không có)"
    return SYSTEM_BASE + "\n" + _channel_block(ch), (
        f"Tiêu đề đã chốt: {ctx['title']}\nChủ đề: {ctx['topic']}\n\nGhi chú/nguồn người dùng dán:\n{notes}\n\n"
        "Lập BẢNG DỮ KIỆN: dòng thời gian, con số, chi tiết giác quan, nhân vật. Mỗi fact ghi nguồn (URL/tên tài liệu) "
        "và độ chắc chắn. KHÔNG bịa: không chắc thì confidence=low và source='chưa rõ'. Gợi 3 GÓC KỂ khác nhau và các "
        "câu hỏi còn bỏ ngỏ người xem hay thắc mắc."
    )


def script(ctx):
    ch = ctx["channel"]
    facts = "\n".join(f"- [{f['kind']}] {f['text']} ({f['source']})" for f in ctx["facts"])
    words = int(ctx["minutes"] * 150)
    sig = ch.get("profile", {}).get("anti_clone", {}).get("signature_line", "").strip()
    return SYSTEM_BASE + "\n" + _channel_block(ch), (
        f"Viết KỊCH BẢN lời kể ({lang_of(ch)}) ~{words} từ cho video '{ctx['title']}'. Góc kể: {ctx.get('angle_choice', '')}.\n"
        f"Chỉ được dùng số/tên/mốc trong BẢNG FACT:\n{facts}\n\n"
        "Cấu trúc: đoạn 1 = HOOK (10-15 giây, mở vòng tò mò rồi trì hoãn trả lời) → "
        + (f"đoạn 2 MỞ ĐẦU bằng đúng câu chữ ký của kênh: \"{sig}\" (một lần, không đổi chữ) → " if sig else "")
        + "dẫn dắt → cao trào + điều đọng lại. Một khung kể chính duy nhất. Viết cho TAI nghe, không cho mắt đọc.\n"
        "LUẬT KIẾM TIỀN YOUTUBE (bắt buộc): có MẠCH KỂ rõ (nhân quả, căng thẳng, giải toả), không liệt kê sự kiện; "
        "không thuật lại kiểu bách khoa — mỗi phần phải có phân tích/góc nhìn riêng của kênh (vì sao, nghĩa là gì, "
        "điều người ta hay hiểu sai); bạo lực/mất mát chỉ khi phục vụ câu chuyện, không tả để gây sốc; "
        "không đưa lời khuyên kiểu chuyên gia về sức khoẻ/pháp lý/tài chính/chính trị.\n"
        + ("MỞ BÀI KHÁC HẲN các hook video trước của kênh (đừng lặp cấu trúc câu, câu hỏi tu từ hay cách vào đề):\n"
           + "\n".join(f"- {h[:220]}" for h in ctx["previous_hooks"]) + "\n" if ctx.get("previous_hooks") else "")
        +
        "NEO VÀO CÁI CÓ THẬT: khoảng mỗi 1-2 phút nhắc cụ thể một người/vật/nơi/tài liệu có thật mà khán giả có thể thấy "
        "ảnh tư liệu (vd. một đồng xu trong bảo tàng, bức tranh, bản đồ cổ, công trình còn đứng) — chỉ dùng thứ có trong bảng fact. "
        "Chỗ đó video sẽ chiếu ảnh thật, làm câu chuyện đáng tin hơn.\n"
        "5 luật chống 'mùi AI': từ đệm tự nhiên 4-6/100 từ; ≥3 câu nêu quan điểm; gạch ngang dài '—' ≤2/phút; "
        "câu song song đối xứng ≤1; câu châm ngôn tổng kết ≤1. Giữ đúng lời hứa của tiêu đề và ANGLE."
        + (f"\n\nSỬA THEO GÓP Ý: {ctx['feedback']}\nBản trước:\n" + "\n\n".join(ctx.get('previous', [])) if ctx.get("feedback") else "")
    )


def script_qc(ctx):
    facts = "\n".join(f"- {f['text']}" for f in ctx["facts"])
    return SYSTEM_BASE, (
        f"Biên tập viên soi kịch bản. ANGLE: {ctx['angle']}. Tiêu đề: {ctx['title']}.\nBẢNG FACT:\n{facts}\n\n"
        f"KỊCH BẢN:\n{ctx['script']}\n\n"
        "Đếm: câu song song đối xứng 3 vế; câu châm ngôn tổng kết; câu nêu quan điểm. Hook có mở vòng tò mò chưa trả lời? "
        "Liệt kê MỌI số/tên/mốc không có trong bảng fact. Có giữ lời hứa tiêu đề? Chấm /40.\n"
        "Soi thêm theo luật kiếm tiền YouTube: narrative_arc_ok = có mạch kể nhân quả rõ (không phải danh sách sự kiện); "
        "insight_lines = chép nguyên các câu thể hiện phân tích/góc nhìn riêng (không phải thuật lại sự kiện); "
        "reads_like_reference = cả bài đọc như bài bách khoa/tóm tắt tài liệu; shock_without_story = có đoạn bạo lực/"
        "mất mát chỉ để gây sốc; advice_on_sensitive = có câu khuyên kiểu chuyên gia về sức khoẻ/pháp lý/tài chính/"
        "chính trị. Ghi lý do ngắn ở policy_notes.\n"
        "Chỉ viết lại những câu vi phạm (old → new), không thêm fact mới. Không khen."
    )


def scene_visuals(ctx):
    ch = ctx["channel"]
    p = ch.get("profile", {})
    scenes = "\n".join(f"{i + 1}. {s['text']}" for i, s in enumerate(ctx["scenes"]))
    return SYSTEM_BASE, (
        f"Phân cảnh video faceless. Format kênh: {p.get('format', 'Kể chuyện')}. Người dẫn cố định: "
        f"{p.get('narrator', {}).get('name') or 'không'}.\nVới MỖI cảnh dưới đây (đúng {len(ctx['scenes'])} cảnh, cùng thứ tự), "
        "viết mô tả hình (tiếng Anh, cụ thể, không chữ trong ảnh), liệt kê tên nhân vật xuất hiện (dùng tên cố định, "
        "nhất quán giữa các cảnh; người dẫn luôn ghi đúng một tên, kể cả khi chỉ thấy tay), tên bối cảnh (nhất quán), và góc máy. Đổi góc máy/khoảng cách giữa các cảnh liền nhau "
        "để không thành slideshow; giữ nguyên danh tính nhân vật.\n"
        "ẢNH THẬT: chấm photo_fit 0-3 cho mỗi cảnh — 3 khi lời kể nhắc đúng một người/vật/nơi/tài liệu CÓ THẬT mà nhiều khả năng "
        "có ảnh public domain hoặc CC (chân dung/tượng/tranh cổ, hiện vật bảo tàng, đồng xu, bản đồ cổ, bản thảo, công trình còn "
        "đứng, ảnh lưu trữ); 0 với cảnh cảm xúc/khái niệm/giả định. Khi photo_fit ≥ 2 ghi photo_subject (cụ thể: hiện vật nào, "
        "góc nào, ở đâu) và photo_query (từ khoá Wikimedia Commons). Đừng bịa hiện vật không có trong lời kể.\n\n" + scenes
    )


def casting(ctx):
    return SYSTEM_BASE, (
        "Mô tả ngoại hình cố định (tiếng Anh, 1-2 câu, không tả chất vẽ) cho từng nhân vật và bối cảnh dưới đây, "
        "để vẽ ảnh gốc dùng lại mọi cảnh. Giữ đúng tên.\nNhân vật: " + ", ".join(ctx["characters"]) +
        "\nBối cảnh: " + ", ".join(ctx["locations"]) + f"\nBối cảnh câu chuyện: {ctx['title']}"
    )


def metadata(ctx):
    heads = "\n".join(f"{i + 1}. {h}" for i, h in enumerate(ctx["section_starts"]))
    return SYSTEM_BASE, (
        f"Viết metadata YouTube ({ctx['language']}) cho video '{ctx['title']}'.\n"
        "- description: 2-3 câu đầu chứa từ khoá chính, tả rõ nội dung; sau đó 1 dòng mời (link phễu: "
        f"{ctx.get('funnel') or 'bỏ qua'}); ghi công nhạc nếu có: {ctx.get('music_credit') or 'không'}.\n"
        "- tags: 8-12 từ khoá liên quan, không nhồi.\n"
        f"- chapter_titles: đúng {len(ctx['section_starts'])} tên chương ngắn, theo thứ tự các đoạn mở đầu sau:\n{heads}"
    )


def delivery(ctx):
    ch = ctx["channel"]
    return SYSTEM_BASE + "\n" + _channel_block(ch), (
        f"Đây là kịch bản đã duyệt của video '{ctx['title']}'. Soạn BẢN ĐỌC cho người/máy đọc lên.\n\n"
        f"{ctx['script']}\n\n"
        "Với mỗi câu:\n"
        "- text: giữ NGUYÊN Ý và gần như nguyên chữ, chỉ sửa cho dễ đọc lên: tách câu dài thành câu ngắn, "
        "đặt dấu phẩy/ba chấm ở chỗ cần lấy hơi, bỏ cụm khó đọc. KHÔNG thêm fact, KHÔNG đổi số.\n"
        "- style: một câu ngắn tiếng Anh chỉ đạo cách đọc câu đó (nhanh/chậm, nhấn vào đâu, nghỉ trước hay sau, "
        "cảm xúc). Câu hook và câu cao trào phải khác hẳn câu kể thường.\n"
        "⛔ Không viết lời dẫn, không thêm câu mới, không đổi thứ tự. Số câu ra phải bám sát kịch bản gốc."
    )
