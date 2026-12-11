# Quy trình làm 1 video (workflow `lam-video`)

Rút ra từ video 1 (Austro-Hungarian, 27/09/2026). Muốn làm video tiếp theo, bạn chỉ cần nói:

> **"dùng workflow lam-video làm video 2"**

Claude sẽ tự chia việc cho khoảng 40-60 agent. Mỗi cổng đều có agent độc lập kiểm trước khi duyệt.

- Code workflow: `.claude/workflows/lam-video.js`
- Công cụ đi kèm: `tools/video/`

## 0. Chốt trước khi chạy (Claude hỏi, bạn OK rồi mới chạy)

| Tham số | Mặc định | Ghi chú |
|---|---|---|
| Chủ đề + số video | theo danh sách 10 video trong `01-ket-qua-tim-ngach.md` | video 2 = Byzantine, 3 = Macedonian… |
| Tiêu đề | `Why [X] Fell — The ENTIRE History` | câu hỏi sụp đổ đứng trước; còn tồn tại thì `Why [X] Still Hasn't Fallen — …` (truyền `stillExists:true`); bỏ đuôi "(Full Documentary)" |
| Độ dài | 13 phút trong app ≈ **~16 phút thật** (chốt 15-18 phút) | Gemini đọc chậm hơn ước tính ~1,25×; video 1-2 làm 19 phút app (~25-28 phút thật) |
| Hình | ~85% vẽ code + ~15% ảnh thật public domain, **0 ảnh AI** | cài đặt app: `hf_photo_ratio=0.15`, `hf_image_ratio=0` |
| Giọng | Gemini TTS, giọng Charon | **tốn tiền: ~450 đ/phút ≈ 12-15 nghìn/video** |
| Video trong app | tạo mới trong kênh #2 From Crown to Dust | Byzantine đã có sẵn video #3 ở bước 1 → dùng lại |
| Lịch đăng | Thứ Bảy kế tiếp 12:00 ET (23:00 VN) | tải lên + hẹn giờ làm SAU workflow, có hỏi bạn |
| Đoạn kết mời đăng ký | 1 đoạn 20-30 từ ở cuối kịch bản + đuôi im lặng 8 s | nhắc video kế tiếp trước, mời subscribe sau; không chèn giữa video; cần `nextTopic` |

Khi chạy, Claude truyền cho workflow: `{topic, slug, videoNo, appVideoId?, appMinutes?, publishAt?, nextTopic?, tailSeconds?}`.

Nếu workflow dừng giữa chừng, chạy tiếp bằng `startAt` (`research` · `script` · `storyboard` · `voice` · `visuals` · `qa` · `finish`) kèm `appVideoId`.

> **Đã chốt 28/09/2026 cho video 2 trở đi:** render **4K** (`--resolution 4k`, đo thử 1 đoạn ~1 phút trước) · **không in phụ đề vào hình** (chỉ tải `captions.srt` lên YouTube làm CC) · đăng YouTube bằng Claude in Chrome, trình duyệt **voicon-youtube** (file video bạn tự kéo vào Upload, Claude điền phần còn lại). Cần sửa app (`hyperframes.py`) cho 2 điểm đầu trước khi chạy workflow.

> **Đã chốt 04/10/2026 cho video 2 trở đi:** kịch bản kết bằng **1 đoạn mời đăng ký** (nhắc video kế tiếp → subscribe, ~8-10 giây) · cảnh đó vẽ nền tối tĩnh, chừa chỗ cho End Screen · **đuôi kết 8 s** (`outro.sh VID 8`, tự khớp 1080p/4K) · khi đăng gắn **End Screen**: thẻ Video (video trước của kênh) + nút Subscribe, bắt đầu từ mốc cảnh mời đăng ký. Không kêu gọi giữa video.

> **26/10/2026 — CHỐT, áp dụng từ VIDEO 5 (video 4 giữ nguyên):** user muốn hình TRONG VIDEO cũng sinh động như thumbnail nhân vật cận mặt (mẫu `video/04-aztec/thumbnails/thumb-C.jpg`): nhân vật biểu cảm phóng đại theo lời kể, màu sáng rực, viền đen dày. Giữ luật cũ: không rung/mờ/hạt, đúng thời kỳ, không máu me. Đổi màu thôi chưa đủ (đã thử, mặt vẫn nhỏ — xem `video/04-aztec/thu-sinh-dong/README.md`): phải THÊM CẢNH CẬN MẶT (mặt chiếm khoảng nửa khung) ở các lúc quan trọng ngay từ bước chia cảnh. Nét vẽ do cài đặt kênh trong app (`mode`, `aesthetic_lock`) và brief trong `app/src/ytstudio/hyperframes.py` quyết định — sửa trước khi vẽ video 5.

> **Đã chốt 06/10/2026 — khung "tại sao sụp đổ" (video 3 trở đi, video 1-2 sửa tay):** tên kênh hứa chuyện sụp đổ nên **tiêu đề + thumbnail + 15 giây đầu** đều phải nêu câu hỏi "tại sao đế chế này sụp đổ?" (còn tồn tại tới nay → "tại sao chưa sụp đổ?"), chỉ nêu câu hỏi + độ lớn của thứ bị mất, không nói đáp án. ~~Thumbnail là **bản đồ vẽ bằng code** + câu hỏi IN HOA~~ **(thay 26/10/2026: thumbnail kiểu NHÂN VẬT CẬN MẶT — 1 nhân vật lớn lộ cảm xúc mạnh + phe đối thủ + chữ 2–4 từ như lời thoại + màu sáng; mẫu `04-aztec/thumbnails/thumb-C.jpg`, code `make_thumb_C.py`)** (mẫu: `01-austro-hungarian/thumbnails/thumb-H.jpg`, `02-byzantine/thumbnails/thumb-B.jpg`). Độ dài **15-18 phút thật**. Lý do: video 1 sau 2,5 ngày CTR 1,1% trên 2,9K lượt hiển thị.

## 1. Các giai đoạn và agent

| # | Giai đoạn | Agent làm | Agent kiểm độc lập | Cổng app |
|---|---|---|---|---|
| 1 | Chuẩn bị | Dựng video trong app · Trưởng nhóm research lên kế hoạch 3 giai đoạn + góc kể + danh sách ảnh (2 agent chạy song song) | Soát tiêu đề + chữ thumbnail + concept | ① ② |
| 2 | Research | 3 researcher chạy song song, mỗi người 1 giai đoạn, 40-60 fact có nguồn · Agent nạp research vào app | 3 agent kiểm fact song song (mỗi fact mở nguồn + tìm nguồn thứ 2) → Agent chốt: gộp, chọn góc kể | ③ |
| 3 | Ảnh thật (chạy nền) | Săn 30-45 tranh/ảnh trên Commons, **mở từng ảnh xem**, ghi nguồn + giấy phép | (kiểm ở giai đoạn 5) | — |
| 4 | Kịch bản | App viết · Agent giữ khung (sai độ dài/QC thấp → cho app viết lại 1 lần) | **2 agent soát song song:** fact · mạch kể + chính sách YouTube → Biên tập viên áp sửa → **Agent kiểm cuối** chỉ duyệt khi 0 lỗi nặng/vừa (tối đa 2 vòng) | ④ |
| 5 | Chia cảnh | Soát storyboard từng cảnh (đúng thời kỳ, không máu me, dễ vẽ) · Ghép ~15% cảnh với ảnh thật · Agent áp vào app | Agent kiểm ảnh thật: mở từng ảnh, đối chiếu lời + nguồn + giấy phép | ⑤ ⑥ ⑦ |
| 6 | Giọng | Soạn bản đọc (so từng từ với kịch bản, chỉ đạo không trích chữ lời thoại) → Gemini TTS | **Whisper kiểm từng từ** → sửa có mục tiêu (đọc lại riêng câu hỏng + cắt ghép) → voice.srt mốc thật → captions.srt đúng ngay từ đầu → **Agent kiểm cuối** giọng + phụ đề | ⑧ |
| 7 | Dựng hình | App: 8 luồng Opus vẽ HyperFrames (~40 phút) + render theo khúc (~20 phút) · Agent trông render | — | ⑨ |
| 8 | Soát hình (lặp ≤ 3 vòng) | Tấm ghép 9 khung, 1 khung/5 s · **3 agent soát bằng mắt** (chia theo thời gian) + vòng 1 thêm **2 agent soát chữ/số trong mã** | Lỗi nặng/vừa → tối đa 3 agent sửa, mỗi agent 1 nhóm đoạn **không chồng nhau** (thẩm lại lỗi "sai thời kỳ" trước khi sửa) → Agent ráp lại + kiểm từng điểm sửa trên video mới | — |
| 9 | Hoàn thiện | Đuôi kết 8 s (video 1: 5,5 s) · File note video | Soát mô tả (chương, Image credits, tag) + thumbnail → `upload.md` sẵn để tải lên | — |

## 2. Luật chung cho mọi agent (đã nằm trong prompt của workflow)

1. **Đúng thời kỳ:** công trình, nội thất, bản đồ, biên giới, quân phục, tuổi và ngoại hình nhân vật phải đúng như tại năm được kể.
2. **An toàn quảng cáo:** không vẽ trực tiếp cái chết, máu, cảnh hành quyết; chỉ gợi ý bằng biểu tượng.
3. **Không ảnh AI:** ảnh thật chỉ dùng public domain hoặc CC, phải ghi nguồn.
4. **Không bịa số:** mọi chữ và số trên hình phải khớp bảng fact đã kiểm.
5. **Ghi lại mọi chỗ bắt được + cách sửa** vào `video/NN-slug/kiem-cheo.md`.

## 3. Điểm dừng (bài học video 1)

- **Soát hình:** dừng khi còn 0 lỗi nặng và 0 lỗi vừa. Mỗi vòng "nhìn lại toàn bộ" luôn tìm thêm vài lỗi nhẹ mới, nên lỗi nhẹ chỉ được liệt kê trong file note để bạn quyết.
- **Kịch bản:** tối đa 2 vòng soát. Nếu vẫn chưa đạt thì workflow dừng và Claude xem tay.
- **Gemini TTS chặn "content_blocked":** thử lại 1 lần. Không đọc lại cả bài; chỉ sửa đúng câu hỏng.

## 4. Sau workflow (Claude làm cùng bạn, có hỏi xác nhận)

1. Bạn xem kịch bản và video cuối: `app/data/videos/<VID>/video.mp4`, file note `video/NN-slug.md`.
2. Tải lên YouTube Studio: bạn kéo thả file video, Claude điền các trường theo `upload.md`. Gắn End Screen (Video trước + Subscribe) theo mốc ghi trong `upload.md`.
3. Hẹn giờ vào Thứ Bảy 12:00 ET.

## 5. Ước lượng

- Thời gian: khoảng 5-8 giờ cho 1 video, chạy tự động (có thể chạy qua đêm).
- Tiền: Gemini TTS ~15 nghìn đồng/video.
- Agent: khoảng 40-60 lượt agent; phần vẽ HyperFrames là app tự gọi, không tính trong số này.
- Quota: dùng Claude Max.
