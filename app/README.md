# YT Faceless Studio — app chạy trên máy

> 📌 Làm tiếp code? Đọc [../MAIN.md](../MAIN.md) — kiến trúc, quyết định đã chốt, bẫy đã gặp, việc còn lại.

App web chạy trên máy bạn, làm theo đúng quy trình trong [RX Studio Guide](../docs/guide/README.md):
**Tìm ngách (Phần C) → Dựng kênh → Dây chuyền 9 ô có cổng duyệt → Đọc số & cửa 20.000 view.**

## Chạy

```bash
cd app
uv run ytstudio            # mở http://127.0.0.1:8765
```

Lần đầu `uv` sẽ tự cài Python 3.12 và thư viện. Cần có **ffmpeg** để dựng video (`brew install ffmpeg`).
Dữ liệu (SQLite, ảnh, giọng, video) nằm trong `app/data/`. Đổi chỗ lưu bằng biến môi trường `YTSTUDIO_DATA=/đường/dẫn`.

Chưa chọn nguồn AI thì app chạy ở **demo mode**: AI trả dữ liệu mẫu để bạn đi thử hết quy trình, 0 đồng.

## Nguồn AI (⚙️ Cài đặt → Nguồn AI)

| Nguồn | Dùng khi | Ghi chú |
|---|---|---|
| **Claude CLI** *(khuyên dùng nếu bạn có gói Pro/Max)* | đã cài Claude Code và đăng nhập (`claude` → `/login`) | App gọi `claude -p` trên máy, tính vào hạn mức subscription, **không cần API key**. Mỗi lượt gọi chỉ thêm ~1k token vì app thay system prompt mặc định và không nạp CLAUDE.md, settings hay MCP. Research dùng WebSearch của CLI, học thumbnail dùng Read để xem ảnh. Model mặc định `opus`; muốn tiết kiệm hạn mức thì đổi sang `sonnet`. Bấm **Gọi thử Claude CLI** để kiểm tra |
| Anthropic API key | có key ở console.anthropic.com | Trả theo token, tách riêng với subscription |
| Demo | tập quy trình | 0 đồng |

## Key khác

| Key | Cần cho | Ghi chú |
|---|---|---|
| Claude API key *(chỉ khi chọn nguồn API)* | mọi bước AI | Có thể dùng cổng bán lẻ, điền Base URL. Model mặc định `claude-opus-5`. Với key chính hãng, app bật server-side fallback: nếu model từ chối, Anthropic tự chạy lại trên model dự phòng |
| **YouTube Data API key** | cào kênh, gom kênh theo khuôn, gõ thử, lấy view kênh của bạn | Miễn phí 10.000 lượt/ngày. *Application restrictions* = None. Không có key thì dán CSV từ Apify và tự nhập điểm gõ thử |
| ElevenLabs *(tuỳ chọn)* | Studio tự đọc giọng, có sẵn mốc thời gian | Người mới đi đường nạp `.mp3` + `.srt` |

## App làm gì ở từng ô

| Ô | Máy làm | Bạn duyệt |
|---|---|---|
| **1 · Tìm ngách** | Code đếm cụm mở đầu dài nhất lặp quá nửa · 3 cửa kênh chỉ đường · lọc video có mang khuôn và >90 ngày · trung vị · **bội số** · kho · bảng nhóm (≥5 video + ≥3 kênh) · điểm gõ thử /20. AI đọc ANGLE, chia nhóm (chỉ thấy tên chủ đề), kê chủ đề chưa ai làm | chọn kênh chỉ đường, sửa KHUÔN/ANGLE, soát nhóm, chọn nhóm, chốt 3 chủ đề mở màn |
| **2 · Dựng kênh** | Hồ sơ lấy từ Tìm ngách · rút giọng kể · học luật thumbnail (nhìn thumbnail kênh thước) · mode → van + câu khoá phong cách · gợi tên · gợi 3 quyết định chống clone · lộ trình 30 video (kho + máy kê) | bảng kiểm CHẶN/NHẮC, an toàn tài khoản, chốt lộ trình |
| **3 · 9 ô** | ① ý tưởng /50 → ② 5 tiêu đề + 3 concept + ghép thumbnail theo brand kit (GO/KILL) → ③ tra web có nguồn + bảng fact → ④ kịch bản + chấm 5 luật chống "mùi AI" → ⑤ chia cảnh theo nhịp + mô tả hình → ⑥ dàn diễn viên (ref khi ≥2/≥4 cảnh) → ⑦ xuất prompt cho G-Labs, nạp ảnh theo tên file → ⑧ nạp mp3 + srt (hoặc ElevenLabs) → ⑨ căn ảnh ↔ giọng, render **MP4** (Ken Burns, phụ đề, nhạc −24 dB), mô tả + tag + chương, **bộ nguyên liệu rời** cho CapCut | từng cổng; sửa tay ô đã xong bất kỳ lúc nào |
| **4 · Đọc số** | Lấy view kênh bạn · bội số theo trung vị 20 video gần nhất · chấm cửa 20.000 (chờ đủ 10 video + 3 tháng) · cảnh báo đăng dày hơn 7 ngày/video | ghi CTR/AVD, quyết làm thêm hay đổi nhóm |

## Chưa làm được, và vì sao

- **Vẽ ảnh vẫn làm ở app G-Labs** (0 đồng, đúng như guide): app xuất danh sách prompt, bạn dán vào G-Labs, rồi nạp ảnh về (nạp cả loạt, app tự khớp theo tên file `scene-012.png` / `ref-…png`). Nút *placeholder (demo)* tạo ảnh tạm để đi hết dây chuyền.
- **Chưa xuất file dự án CapCut** (định dạng draft của CapCut không công khai và đổi theo phiên bản). Thay vào đó app dựng sẵn **MP4 hoàn chỉnh** và **bộ nguyên liệu rời** (ảnh theo thứ tự, giọng, `subtitles.srt`, `timeline.json`, metadata, thumbnail) để ráp trong CapCut nếu muốn chỉnh tay.
- Giọng macOS (`say`) chỉ để xem thử hình. Đăng thật thì dùng giọng ElevenLabs / LarVoice / tự thu.

## Test

```bash
uv run pytest -q
```

Có 59 test, gồm:
- Logic Phần C, kiểm bằng đúng ví dụ trong guide (Genius History 5/9, kênh ca nhạc lọt kho, nhóm ×5,26 chỉ có 1 kênh…).
- Đi hết 9 ô và render MP4 thật.
- Đi hết giao diện web.
- Claude API, Claude CLI, YouTube API và ElevenLabs với máy chủ / lệnh giả, không tốn tiền.

Đã chạy thật qua Claude CLI (structured JSON, xem ảnh, tra web). Chưa test với key YouTube và ElevenLabs thật.
