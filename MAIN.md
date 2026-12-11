# MAIN — đọc file này trước khi làm tiếp

Tài liệu bàn giao cho phiên làm việc sau. Cập nhật: 2026-09-25. **96 test đạt.**

---

## 1. Dự án này là gì

Hai phần, trong cùng một thư mục `/Users/avada/Project/youtube-work-project`:

1. **Bộ khởi động thủ công** — bản sao offline của [RX Studio Guide](https://guide.rxstudio.vn) (37 bài) + công cụ, prompt, template, sheet để làm theo tay.
2. **`app/` — app web tự động hoá toàn bộ quy trình đó.** Đây là phần đang phát triển.

Quy trình gốc (bản đồ 6 ô của guide): **tìm ngách (2 giờ) → dựng kênh (1 ngày) → làm 10 video (6 tuần) ⟲ đọc số → cửa 20.000 view → ra tiền → nhân bản.**

```
README.md          bộ khởi động thủ công: lộ trình + 10 luật
MAIN.md            ← file này
TOOLS.md           danh sách công cụ/key/dịch vụ của guide
docs/guide/        bản sao 37 bài guide (tải lại bằng scripts/sync_guide.py — sẽ GHI ĐÈ, đừng sửa tay)
prompts/           4 prompt tìm ngách nguyên văn + prompt kiểm kịch bản
templates/         mẫu kết quả tìm ngách · hồ sơ kênh · brief video · TIM-NGACH.xlsx
kenh/              workspace thủ công cho từng kênh
scripts/           sync_guide.py · kiem_apify.py · boi_so.py · kenh_moi.sh
app/               ⭐ app web (phần chính)
```

---

## 2. Chạy app

```bash
cd app
uv run ytstudio                    # http://127.0.0.1:8765
YTSTUDIO_RELOAD=1 uv run ytstudio  # dev: tự nạp lại khi sửa code
uv run pytest -q                   # 96 test, ~12 giây
uv run python -m ytstudio.scan     # đo lại tất cả ngách (hoặc thêm id ngách) → data/scan.json
```

Cần **ffmpeg** (`brew install ffmpeg`). Dữ liệu ở `app/data/` (SQLite + ảnh + giọng + mp4); đổi chỗ bằng `YTSTUDIO_DATA=/path`.

**Key để trong `app/.env` (đã gitignore), biến `KEYAI` = key Gemini.** Mẫu ở `app/.env.example`.

---

## 3. Kiến trúc

| File | Việc |
|---|---|
| `store.py` | SQLite, mỗi bản ghi = 1 dòng JSON (`settings/channels/niche_runs/videos/published`). Mọi truy cập khoá bằng `threading.RLock` vì job chạy nền |
| `niche.py` | **Phần C thuần thuật toán**: tìm khuôn, 3 cửa, trung vị, bội số, bảng nhóm, cửa 20.000 |
| `niche_flow.py` | Ô 1 — trạng thái từng bước của một lượt tìm ngách |
| `channel_flow.py` | Ô 2 + lộ trình 30 video + ô 4 đọc số |
| `pipeline.py` | ⭐ Dây chuyền 9 ô có cổng duyệt + job nền + vẽ ảnh tự động + các nguồn giọng |
| `llm.py` | 3 nguồn AI chữ: `CliLLM` (Claude CLI) · `ClaudeLLM` (API key) · `FakeLLM` (demo) |
| `imagegen.py` | Vẽ ảnh bằng Gemini + trần chi mỗi ngày |
| `tts.py` | 4 nguồn giọng: edge-tts · Gemini TTS · ElevenLabs · (macOS `say` ở pipeline) |
| `media.py` | Chia cảnh, SRT, căn ảnh↔giọng, thumbnail, render ffmpeg, bộ rời zip |
| `hyperframes.py` | ⭐ Làn dựng hình **HyperFrames** (mặc định mới): chọn cảnh dùng ảnh, chia đoạn ~90s, mỗi đoạn một lượt `claude -p` (opus) viết `compositions/seg-NN.html`, code ghép giọng + phụ đề + các đoạn rồi `npx hyperframes render` |
| `youtube.py` | YouTube Data API + nhập CSV Apify |
| `prompts.py` / `schemas.py` / `fake.py` | Prompt · schema JSON · dữ liệu mẫu cho demo mode |
| `policy.py` | Luật kiếm tiền YouTube: chèn câu chữ ký sau hook, soi lặp giữa các video (cụm 5 từ), AI persona + chủ đề nhạy cảm, nhãn AI, nhịp đăng, bảng kiểm ô ⑨. Căn cứ: `docs/youtube-policy/` |
| `scan.py` | **Tab 📊 Đo ngách** (`/scan`): đọc thẳng trang tìm kiếm + tab Videos của YouTube (ytInitialData, **không cookie, không cần API key**), đo ~24 ngách trong `NICHES`, mỗi ngách ≤14 kênh → trung vị 20 video, khuôn đầu/đuôi, cờ P (cửa 2) / Y (kênh trẻ thắng: ≤50 video, trung vị ≥50K) / D (kênh nhỏ chết), điểm ngách. `fit/rpm/safe` trong `NICHES` là đánh giá cảm tính, giao diện ghi rõ. Kết quả: `data/scan.json` |
| `web.py` + `templates/` | FastAPI + Jinja2, giao diện tiếng Việt |

### Nguyên tắc đã chốt

- **Code đếm, AI hiểu nghĩa.** Mọi phép đếm/đo của Phần C làm bằng code (chính xác, rẻ); AI chỉ làm việc cần hiểu nghĩa: đọc ANGLE, chia nhóm, kê chủ đề, viết.
- **Chia nhóm không được thấy view** — gửi AI chỉ tên chủ đề, đúng luật "chia nhóm trước, nhìn bội số sau".
- **Cổng duyệt là chính.** Máy đề xuất, người duyệt. Ô đã xong vẫn `reopen` sửa tay được; các ô sau khoá lại.
- **Lỗi ghi vào chính video** (`status=error` + `error`), UI hiện hộp đỏ + "Thử lại từ đây" — không mất phần đã làm.
- **Việc tốn tiền phải báo giá trước + hỏi xác nhận**, và dừng ngay khi gặp lỗi key/quota.
- Giao diện, thông báo lỗi, comment trong code: **tiếng Việt**.

---

## 4. Nguồn AI

### Chữ — mặc định **Claude CLI** (gói subscription của user)

`CliLLM` gọi `claude -p --output-format json --json-schema <schema>`; đọc kết quả ở `structured_output`.

Cờ bắt buộc để **không tốn 63k token overhead mỗi lượt**: `--system-prompt` (thay prompt mặc định), `--setting-sources ""`, `--strict-mcp-config`, `--disable-slash-commands`, `--no-session-persistence`, chạy trong thư mục trống. Với ảnh: ghi ảnh ra file tạm, `--add-dir`, `--tools Read`, prompt bảo Claude dùng Read.

- **Không dùng `--bare`** — chế độ đó chỉ nhận API key, không nhận đăng nhập subscription.
- `claude` trong shell của user là **alias tới `cc`** → phải gọi đường dẫn thật `~/.local/bin/claude` (`find_claude_cli()`).
- Model đang đặt: **`opus` cho mọi bước** — gói CLI tính cố định nên tận dụng, không có lý do dùng model nhỏ hơn.
- `CliLLM.HIGH_EFFORT_TASKS`: các bước quyết định chất lượng (đọc ANGLE, chia nhóm, ý tưởng, đóng gói, research, kịch bản, QC, phân cảnh, bản đọc) tự nâng lên `--effort high`; bước phụ như metadata giữ `medium`.

### Ảnh — **Gemini API** (trả tiền theo ảnh)

`POST /v1beta/models/{model}:generateContent` + `responseModalities:["IMAGE"]` + `imageConfig{aspectRatio,imageSize}`.
Ảnh cảnh **đính ảnh gốc làm `inlineData`** (tối đa 3) → giữ mặt nhân vật giống nhau giữa các cảnh. Đây là thứ quyết định chất lượng.

### Giọng — 4 nguồn

| Nguồn | Key | Mốc thời gian | Ghi chú |
|---|---|---|---|
| **edge-tts** (đang dùng) | không | **đo thật** (SentenceBoundary) | 322 giọng neural MS, có tiếng Việt. Endpoint **không chính thức** của Microsoft |
| Gemini TTS | dùng chung key ảnh | đo theo đoạn | Nhận **chỉ đạo ngữ điệu từng câu** |
| ElevenLabs | key riêng | đo thật | `with-timestamps` |
| macOS `say` | không | ước lượng | Chỉ để xem thử hình |

**Bản đọc (`delivery`)**: nút "✍️ Claude soạn bản đọc" → Claude viết lại kịch bản cho tai nghe (chèn `...`, tách câu dài) + chỉ đạo ngữ điệu từng câu. Chữ dùng cho **mọi** giọng; phần chỉ đạo chỉ Gemini TTS đọc được. `spoken_paragraphs()` ưu tiên bản đọc nếu có.

---

## 4b. Nhịp hình — chia cảnh co giãn

`media.split_scenes(paragraphs, pace_s, min_s)` — mặc định **8-10 giây/cảnh**, nhưng **co giãn tới `pace_s × 1,3` (≈13s)**.

- Mỗi đoạn kịch bản chia thành `k = độ dài đoạn ÷ mức giữa khoảng` cảnh, rồi **quy hoạch động** (`_best_split`) chọn cách cắt cân nhất trong mọi cách cắt ở ranh giới câu.
- Đoạn 12s gồm 2 câu → **để nguyên 1 cảnh**, không cắt thành 6+6. Không tô vàng vì còn trong mức co giãn.
- Cảnh vụn gộp vào cảnh trước, không được thì gộp vào cảnh sau.
- ⚠️ **Đã thử cách "cắt tham lam có co giãn" và nó hỏng**: ra 12s → 2,1s → 12,5s → 3,9s xen kẽ, vì mỗi lần nhượng bộ lại đẩy phần lẻ sang cảnh sau. Phải chọn tối ưu **toàn cục**. Test `test_no_long_scene_next_to_tiny_scene` khoá lại chuyện này.
- Cảnh không nhảy qua ranh giới đoạn (mốc chương dựa vào `para`), nên cảnh cuối mỗi đoạn có thể ngắn.

Nhịp là **chỗ quyết định một nửa chi phí**: video 15 phút ở nhịp 5s cần 180 ảnh, nhịp 8-10s chỉ ~100 ảnh.

---

## 5. Chi phí thật (đã đo, không phải ước)

| Việc | Giá | Video 1 phút (20 ảnh) | Video 10 phút (~120 ảnh) |
|---|---|---|---|
| Ảnh — Nano Banana 2, **1K** | ~1.040đ/ảnh | ~21.000đ | ~145.000đ |
| Ảnh — Lite, 1K | ~520đ/ảnh | ~10.400đ | ~73.000đ |
| Ảnh — 2K | **gấp 3 lần 1K** | 63.000đ | — |
| Gemini TTS | ~690đ/92 giây | ~690đ | ~4.500đ |
| edge-tts | 0đ | 0đ | 0đ |
| Chữ (Claude CLI) | gói subscription | — | — |

**1K là đủ cho YouTube 1080p.** Mặc định đã để 1K sau khi user bị mất 63k cho một video 2K.

| Gemini TTS | ~450đ/phút audio (32 token/giây) | — | ~4.500đ |

**Vẽ song song KHÔNG tốn thêm token** — tiền tính theo từng ảnh. `image_workers` (mặc định 4) chỉ rút ngắn thời gian: video 20 phút từ 72 phút xuống 18 phút. Gặp 429 thì `generate_retry` tự chờ theo `retry-after` rồi thử lại 3 lần. **Chỉ tính tiền khi vẽ THÀNH CÔNG** (ảnh lỗi không trừ trần chi).

Ba lớp chặn tiền: Auto-reload Off ở Google → credit trả trước hết thì API trả 429 → **trần chi Gemini mỗi ngày trong app** (`image_daily_cap`, đang đặt 80.000đ) — áp chung cho **ảnh + Gemini TTS**: TTS báo giá trước theo độ dài ước (`tts.gemini_quote`), chặn trước khi gọi, cộng tiền theo độ dài audio thật sau khi đọc xong.

---

## 6. Bẫy đã cắn — đừng cắn lại

| Bẫy | Thực tế |
|---|---|
| Anthropic SDK 1.x dùng **`httpx2`**, không phải `httpx` | Mock transport phải là `httpx2.MockTransport` |
| Claude từ chối (`refusal`) | Đọc `stop_reason` từ **raw response trước** khi `.parse()`, nếu không sẽ văng ValidationError khó hiểu |
| Gemini **ảnh**: tài liệu ghi endpoint `/v1beta/interactions` | Endpoint đó trả 403; phải dùng `models/{model}:generateContent` |
| Gemini **TTS**: tài liệu ghi audio ở `interaction.output_audio` | Thực tế nằm ở `steps[].content[]` (`_gemini_audio()` đọc cả hai) |
| Key Gemini free tier | Model ảnh có `limit: 0` → **bắt buộc bật billing**, không phải hết lượt ngày |
| 403 "project has been denied access" | Tài khoản Workspace bị admin chặn AI Studio → dùng Gmail cá nhân |
| `edge-tts` | Bản mới trả `SentenceBoundary` (không phải `WordBoundary`); `Communicate` **không nhận SSML**, chỉ rate/pitch/volume |
| Jinja `{% from %}` | Phải `with context`, nếu không macro không thấy biến toàn cục |
| Redirect có sẵn query | `back()` phải dùng `&` khi URL đã có `?` |
| SQLite + job nền | Khoá cả thao tác **đọc**, không chỉ ghi |
| Tên tab cũ (`nhan-dien`) | Tab lạ phải fallback về `ho-so`, nếu không ra trang trắng |
| Nút gọi AI mất 10-30 giây | Phải có trạng thái "⏳ đang chạy" + thông báo nổi, nếu không user tưởng hỏng |
| AI trả ý tưởng | Hay trả **cả tiêu đề** thay vì chủ đề → `clean_topic()` cắt về phần điền vào `[X]` |
| Ảnh AI vẽ chữ | Prompt phải cấm cụ thể: chữ trên bản đồ, gáy sách, biển hiệu |
| macOS `say` | Không có ngữ điệu — chỉ dùng để xem thử hình, đừng để user tưởng đó là giọng thật |
| Chia cảnh bằng cách cắt tham lam | Để lại cảnh dài cạnh cảnh vụn (12s → 2,1s → 12,5s). Phải chọn tối ưu toàn cục (§4b) |
| Tính tiền trước khi gọi API | Ảnh lỗi vẫn bị trừ trần chi — phải cộng tiền SAU khi thành công |
| Thư viện video chỉ đọc `video.mp4` | Các bản dựng thêm (`ban-A-*.mp4`…) phải quét cả thư mục mới hiện |

---

## 7. Trạng thái hiện tại

- **75 test đạt** (`uv run pytest -q`): logic Phần C theo đúng ví dụ trong guide · đi hết 9 ô + render MP4 thật · đi hết giao diện web · Claude API/CLI, YouTube API, Gemini ảnh, 3 nguồn TTS đều test bằng máy chủ/lệnh giả (không tốn tiền).
- **Đã chạy thật trọn quy trình 2 lần** bằng Claude CLI: ~9 phút cho video 1 phút (research tra web lâu nhất, ~3 phút). Ảnh Gemini thật: 3 ảnh gốc 47 giây, 17 ảnh cảnh 5 phút (tuần tự, trước khi có song song).
- Trong `app/data/`: kênh *"Kênh thử — Lịch sử"* + video #1 *The Entire History of the Byzantine Empire* — 17 cảnh, ảnh Gemini thật, và **3 bản MP4 để so giọng**: `ban-A-khong-ngu-dieu.mp4` (neural, đọc thẳng) · `ban-B-co-ngu-dieu.mp4` (neural + bản đọc Claude) · `ban-C-gemini-tts.mp4` (Gemini TTS + chỉ đạo từng câu, 92s vs 70s vì có khoảng lặng thật).
- **Cấu hình đang đặt (giai đoạn thử, rẻ nhất):** chữ = Claude CLI / **opus** (effort cao cho bước quan trọng) · ảnh = **Nano Banana Lite 1K, 4 luồng** (520đ/ảnh) · giọng = **Gemini TTS** giọng Charon (~450đ/phút) · nhịp hình mặc định **10s** · trần chi ảnh 80.000đ/ngày · research tra web bật.
- Tổng cho video 15 phút với cấu hình này: **~54.000đ** (ảnh 47.000đ + giọng 6.700đ). Credit còn lại ≈ 4 video.
- Kênh thử này chỉ để chạy thử — **kênh thật phải dựng từ một lượt Tìm ngách**.

### Đã thêm sau bản ghi đầu
- **Thư viện video** (`/videos`) — thẻ có ảnh bìa, trạng thái, tiến độ vẽ, và **liệt kê mọi bản MP4** đã dựng.
- **Trang danh sách ảnh** (`/videos/{id}/images`) — thumbnail, ảnh gốc, từng ảnh cảnh kèm mốc thời gian.
- **Vẽ ảnh song song** + tự thử lại khi 429 + trần chi ngày.
- **4 nguồn giọng** + nút "✍️ Claude soạn bản đọc".
- **Nhịp hình co giãn 8-13s** (§4b).
- Giao diện: nút đổi sang "⏳ đang chạy", thông báo nổi góc phải, tab lạ fallback về Hồ sơ.
- **Trần chi chung ảnh + Gemini TTS**; nút Gemini TTS hiện giá ước, giọng đã đọc ghi `voice.vnd`.
- **Nút "🔁 Ráp lại" ở ô ⑨** — `run_package(keep_meta=True)`: dựng lại MP4 + bộ rời từ ảnh/giọng hiện có, giữ mô tả + tag (không gọi AI, 0 đồng). Nếu số chương đổi thì mới gọi AI viết lại metadata.
- **"Đặt làm bản chính"** cho bất kỳ bản MP4 nào (`pipeline.set_main`); bản chính cũ đổi tên `ban-chinh-cu-N.mp4`, không mất.

---

## 7a. Dựng hình bằng HyperFrames (thêm 2026-09-25)

**Quyết định của user:** HyperFrames làm chính, trộn một ít ảnh Gemini; Gemini còn dùng chủ yếu cho **giọng**. Căn cứ: so bản C (ảnh Gemini + zoom) với D1/D2 (vẽ 100% bằng code) trên video Byzantine 92s — `app/data/videos/1/ban-C…/ban-D…/ban-D2….mp4`, project thử ở `hyperframes/byzantine-v2/`.

- **Bật:** Cài đặt → *Cách dựng hình* → HyperFrames (hoặc chọn riêng từng video ở ô ⑤). Chốt vào `v["engine"]` khi duyệt ô ⑤.
- **3 loại cảnh (`kind`):** `code` (Claude vẽ) · `image` (ảnh Gemini, `hf_image_ratio` mặc định **10%**) · `photo` (**ảnh thật** tư liệu user tự nạp, `hf_photo_ratio` mặc định **10%**). Quyết định của user 2026-09-25: không làm video 100% AI.
- **Ảnh thật:** ô ④ prompt kịch bản bắt neo vào người/vật/nơi có thật (chỉ từ bảng fact); ô ⑤ Claude chấm `photo_fit` 0-3 + `photo_subject` + `photo_query`. Code chỉ chọn cảnh `photo_fit ≥ 2` (thiếu thì ít hơn tỷ lệ, không nhét bừa). Ô ⑦ có bảng "📷 Ảnh thật cần tìm" với link Wikimedia Commons / Library of Congress / The Met open access, nạp từng cảnh → `photo-NNN.jpg` (giữ tỷ lệ) + ô ghi nguồn `photo_credit`. Ô ⑨: brief bảo Opus dựng kiểu tư liệu (không kéo méo, có dòng credit góc hình); mô tả tự thêm mục **Image credits**; bảng kiểm báo đỏ nếu ảnh thật chưa ghi nguồn. Luật YouTube không phạt AI mà phạt nội dung hàng loạt/không có giá trị riêng; ảnh có bản quyền → chỉ dùng public domain / CC.
- **Ô ⑤→⑥:** Ô ⑥ chỉ đếm nhân vật trong cảnh `image`.
- **Ô ⑦:** chỉ vẽ ảnh Gemini cho cảnh `image`; nút đổi loại xoay vòng CODE → ẢNH AI → ẢNH THẬT; cảnh thiếu ảnh/ảnh thật được chuyển sang CODE (không bỏ lời).
- **Ô ⑨:** `hyperframes.build` → `data/videos/N/hf/`. Mỗi đoạn có thư mục làm việc riêng `hf/work/seg-NN/` (host tạm + BRIEF.md + ảnh + `.claude/skills` symlink) để các lượt song song (`hf_workers`, mặc định 2) không giẫm nhau. Đoạn có vân tay (lời/mô tả/mốc/loại cảnh) không đổi thì **Ráp lại không gọi Claude**; nút "🧩 vẽ lại TẤT CẢ" để ép viết lại. Phụ đề + giọng + nhạc (−24 dB) do code sinh trong `hf/index.html`.
- **Chuyển cảnh mượt (user yêu cầu):** giữa 2 đoạn không cắt thẳng — đoạn trước có đuôi `XFADE`=0,8s, đoạn sau nằm lớp trên (`data-track-index` 10+i) và mờ dần hiện ra bằng GSAP ở `index.html` gốc (đã render thật kiểm tra). Brief bắt đoạn sau vẽ sẵn đầy đủ ở t=0, đoạn trước giữ cảnh cuối chạy tiếp trong đuôi. Trong đoạn: chuyển cảnh 0,5-0,9s có easing, bắt đầu trước ranh giới cảnh ~0,3s; cấm cắt cứng, khung đen, flash, xoay/lật, iris; mọi phần tử vào/ra ≥0,35s; máy quay luôn trôi chậm.
- **Cần:** Node ≥22 (tự tìm trong nvm/Homebrew, hoặc Cài đặt `node_bin`); bộ skill `npx skills add heygen-com/hyperframes` ở gốc repo (cài vào `.agents/skills`, app symlink sang `.claude/skills` của từng project). CLI ghim `hyperframes@0.8.75`.
- **Chi phí đo thật:** ~40 phút opus / 90s video (D2: 44 phút, 146 lượt, ~$11 quy đổi API — user dùng Max 20x). Render local ~1,5 phút / 90s. Video 15 phút ≈ 10 đoạn → nhiều giờ quota: **chưa đo thật trên video dài**.
- **Bẫy:** sub-composition phải để `<style>/<script>` TRONG `<template>`, id host = id bên trong = key timeline (xem `.agents/skills/hyperframes-core/references/sub-compositions.md`). `claude -p` chạy với `--setting-sources project` để nạp skill; auto mode của Claude Code chặn tự cài skill bên thứ ba — user tự chạy lệnh cài.

## 7b. Kênh thật — đang ở đâu (cập nhật 2026-09-27)

- **Tài khoản theo dõi (scout):** đã tạo Gmail riêng, YouTube đặt Location = United States, ngôn ngữ English, đã sub các kênh công nghệ, đang nuôi feed. Chrome có thêm 1 profile vùng US **chưa sub gì** — dùng để đo, không làm bẩn feed scout.
- **Hướng ban đầu "lịch sử công nghệ" đã bị loại** sau khi đo (7/11 kênh nhỏ chết; kênh AI kể chuyện Nokia chỉ vài chục view).
- **Kết quả đo 27 ngách:** tab 📊 Đo ngách (`/scan`), dữ liệu `app/data/scan.json`, nhận định soát tay `kenh/_tong-hop-ngach.md`. Top 4: kinh doanh chuyện đang xảy ra (@InvisibleGameCo) · lịch sử toàn tập (@TheEntireHistoryDocumentaries) · vũ trụ (@NullSpaceYT, @BluntlyExplained) · kịch bản tương lai AI (@AISpecies).
- **Đo thêm 2026-09-26:** đo tay 12 ngách thiên nhiên/cổ đại qua Chrome + thêm 10 ngách vào `NICHES` (tổng 37). Bảng tổng hợp 1 bảng duy nhất trong `kenh/_tong-hop-ngach.md` (hiện trên `/scan`).
- **ĐÃ CHỐT 2026-09-27:** ngách **Lịch sử toàn tập**, nhóm **ĐẾ CHẾ**, KHUÔN `The ENTIRE History of [X]` (lượt Tìm ngách #2 trong app). Sau này mở rộng sang "đời sống thời xưa" trên cùng kênh. Chi tiết + 10 video đầu + cách dựng: `kenh/lich-su-toan-tap/01-ket-qua-tim-ngach.md`. Video 1: *The ENTIRE History of the Austro-Hungarian Empire*.
- **Video 1 đã làm 2026-09-27** (Claude tự duyệt + agent kiểm chéo từng cổng): `app/data/videos/2/video.mp4` (28:34, đã sửa hết lỗi nhẹ theo yêu cầu user; bản cũ đã xoá). Note: `kenh/lich-su-toan-tap/video/01-austro-hungarian.md`. Bản ghi kênh trong app là tạm (#2 'Lịch sử toàn tập (tạm)'). **Đã tải lên kênh From Crown to Dust (https://youtu.be/V64v64-b9H8), hẹn công khai Thứ Bảy 3/10/2026 12:00 ET (23:00 VN).** Lịch đăng cố định: Thứ Bảy 12:00 ET hằng tuần.
- **Làm video tiếp theo:** workflow `lam-video` (`.claude/workflows/lam-video.js`) + công cụ `tools/video/` — hướng dẫn `kenh/lich-su-toan-tap/QUY-TRINH-VIDEO.md`.
- **Việc tiếp theo:** user xem kịch bản + video → sửa chỗ chưa ổn → ghép bản final → ② Dựng kênh thật (tên, hồ sơ) → đăng.
- Thuế: Việt–Mỹ chưa có hiệp định thuế hiệu lực → nộp W-8BEN vẫn bị trừ 30% phần view Mỹ (guide ghi "nhẹ hơn" là chưa đúng với VN); không nộp có thể bị trừ 24% toàn bộ.


- **Tab "Ảnh kênh & handle"** (`/channels/{id}?tab=anh-kenh`, module `branding.py`, 2026-09-27): quản lý ảnh đại diện + ảnh bìa + ảnh xem thử (lưu `data/channel-brand/<id>/`), xem avatar hình tròn ở 3 cỡ nền sáng/tối, ảnh bìa có khung vùng an toàn 1546×423, kiểm chuẩn YouTube (800×800 vuông; 2560×1440 16:9 ≤ 6 MB), chọn ảnh chính, nạp/tải/xoá, handle @ và checklist việc tự làm trên YouTube (`channel.branding`). Ảnh vẽ bằng code (script ở `kenh/lich-su-toan-tap/branding/src/`). Kênh #2 "From Crown to Dust" đã nạp 3 avatar A/B/C + banner.

### Sửa sau khi làm video thật #1 (2026-09-27)
- **TTS — đọc lặp câu:** `tts.assign_lines` gán câu bản đọc vào khúc THEO THỨ TỰ (trước đây dò chuỗi con → câu ngắn như "June 8th, 1867." nằm lại trong đoạn sau bị đọc 2 lần). Test hồi quy trong `test_tts.py`.
- **TTS — rò chỉ đạo:** Gemini có lúc ĐỌC TO lời chỉ đạo khi nó trích chữ của lời thoại ('Ultimatum' alone…). Chưa sửa bằng code (thử "làm sạch" chỉ đạo thì Gemini chặn "content_blocked") → **luôn kiểm giọng bằng Whisper** (mlx-whisper, so từng từ với bản đọc) trước khi dựng hình; sửa chỗ hỏng bằng đọc lại riêng câu đó + cắt ghép. Gemini TTS có thể chặn một khúc không rõ lý do dù lần trước cho qua.
- **Phụ đề mốc thật:** video 2 dùng SRT dựng từ mốc từ Whisper (khớp chữ kịch bản) thay cho ước theo số ký tự.
- **HyperFrames:** `hf_workers` tối đa 16 (trước 6). Video > 5 phút render theo khúc (`HF_SEGMENTED_CAPTURE=true` + `--resume`) — render 1 lượt dồn ~51.000 khung ảnh thì chết. Log đầy đủ ở `hf/render.log`. Video 28 phút: 22 đoạn × 8 luồng Opus ≈ 40 phút; render ≈ 18 phút.
- **Phụ đề hiển thị riêng:** nếu có `data/videos/N/captions.srt` thì `run_package` dùng nó cho phụ đề (và subtitles.srt), còn mốc CẢNH vẫn theo `voice.srt` — thay `voice.srt` sẽ đổi vân tay mọi đoạn → Claude vẽ lại hết, mất sửa tay. Video 2: captions.srt dựng từ mốc Whisper từng câu/từng phần + dời tới lúc hết khoảng lặng (silencedetect −40 dB/80 ms); lệch trung vị 0,07 s.
- **Phụ đề:** `hyperframes.split_long_cues` — mỗi phụ đề một câu (`_split_sentences`, nhận cả dấu chấm trước dấu nháy đóng), câu dài chia các phần gần bằng nhau (ưu tiên dấu kết câu), ≤ 110 ký tự, không cắt ngay sau từ chức năng (`_FUNC_END`); `glue_short_words` nối từ ngắn + tên 2 chữ bằng NBSP; CSS `text-wrap: balance` + nền ôm từng dòng (`box-decoration-break: clone`).
- **Sửa tay file đoạn** (`hf/compositions/seg-NN.html`) được giữ khi Ráp lại, miễn vân tay đoạn (lời/mô tả/mốc/loại cảnh) không đổi.
- **Kết video:** app chưa có đuôi → video 2 làm tay 5,5 s: chụp khung cuối KHÔNG phụ đề (`hyperframes snapshot --at <cuối>` trên bản sao có `.cap{display:none}`), phụ đề mờ 0,6 s → giữ → mờ về đen → 0,7 s đen; nối `-c copy`. Nên đưa vào app.

## 8. Việc chưa làm / gợi ý làm tiếp

### Đo ngách (thêm 2026-09-25)
- Vì sao có: cửa 2 gốc (kênh <15K sub, trung vị ≥20K) ở thị trường Mỹ gần như không kênh nào qua — kênh AI thắng vượt 15K rất nhanh. Nên thêm cờ **Y** để không bỏ sót.
- Đây là **lọc ứng viên** trước Ô 1, không thay Tìm ngách: kết quả tìm kiếm nghiêng về kênh to.
- YouTube đổi cấu trúc trang thì `parse_channel` / `parse_search` hỏng đầu tiên (hiện đọc `lockupViewModel` và `videoRenderer`).

### Luật kiếm tiền YouTube (thêm 2026-09-24)
- Luật chính thức có 3 mục: *Generic or Repetitive* · *Unsatisfying or Off-putting* · *AI Personas Related to Sensitive Topics* (+ *Reused content*). Bản chép nguyên văn: `docs/youtube-policy/`.
- **Câu chữ ký**: HOOK trước, câu chữ ký ngay đầu đoạn 2 (prompt yêu cầu + `policy.ensure_signature` chèn nếu AI quên). Không đặt ở giây đầu.
- **Prompt kịch bản** bắt mạch kể + góc nhìn riêng, cấm lối bách khoa, cấm gây sốc vô cớ, cấm lời khuyên chuyên gia; đưa hook các video trước để AI mở bài khác đi.
- **QC** chấm thêm `narrative_arc_ok · insight_lines · reads_like_reference · shock_without_story · advice_on_sensitive`.
- **Soi lặp bằng code** giữa các video cùng kênh (bỏ câu chữ ký trước khi so); ngưỡng 12% đoạn văn / 25% hook là mức TỰ ĐẶT — YouTube không công bố con số.
- **Chuyển động máy** 5 kiểu có easing, chọn theo góc máy, hai cảnh liền nhau không trùng (`media.motion_plan`), ghi vào timeline.json.
- **Bảng kiểm ô ⑨**: nhãn AI (mode Điện ảnh → phải bật), nhạc AI, AI persona, độ lặp, nhịp đăng ≥ 7 ngày (`finished_at`), mục About.

**Chưa có key nên chưa test được:**
- **Ô ① không cần Apify nữa (2026-09-25):** chưa có YouTube key thì dán link kênh là app đọc thẳng tab Videos (`scan.channel_videos`: trang đầu + các trang 'tải thêm' qua youtubei/browse, tới 100 video; ngày chính xác từ RSS cho 15 video mới nhất, còn lại ƯỚC từ '… ago' — có cảnh báo). Không cookie.
- **YouTube Data API** — ô 1 vẫn phải tự nhập điểm gõ thử; có key thì tự cào kênh, tự gom kênh theo khuôn, tự gõ thử, tự lấy view ở ô 4.
- ElevenLabs (code xong, test bằng máy chủ giả).

**Tính năng của guide còn thiếu:**
- Xuất **dự án CapCut** (định dạng draft không công khai) — hiện thay bằng MP4 + bộ rời.
- **Clip Veo** cho vài cảnh động (guide: 3 lô 4s/6s/8s).
- **Kho biểu cảm mascot** cho thumbnail.
- A/B thumbnail, đăng thẳng lên YouTube.

**Đáng cải thiện:**
- Chưa kiểm lại luật cấm chữ mới có hết "chữ méo" trong ảnh chưa.
- Lỗi gộp nhân vật trùng tên ("Narrator" vs "Narrator (hand only)") đã sửa bằng prompt, lần chạy sau không tái hiện, nhưng chưa test lại nhiều lần.

**Quy ước khi làm tiếp:** mỗi thay đổi kèm test; giữ đường thủ công (G-Labs/Flow, nạp file giọng) song song với đường tự động; đừng tiêu tiền của user khi chưa hỏi.
