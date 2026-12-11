# Video #1 — The Austro-Hungarian Empire

> Kênh: *Lịch sử toàn tập (tạm)* · Ngách ĐẾ CHẾ · KHUÔN `The ENTIRE History of [X]` · Video #2 trong app (http://127.0.0.1:8765/videos/2)
> Làm: 2026-09-27 (Claude tự duyệt, mỗi cổng có agent độc lập soát — chi tiết ở [kiem-cheo.md](01-austro-hungarian/kiem-cheo.md))
> **Trạng thái: ĐÃ HẸN GIỜ CÔNG KHAI — https://youtu.be/V64v64-b9H8 — Thứ Bảy 3/10/2026 12:00 ET (23:00 VN); trước giờ đó vẫn Private.** Khai báo AI: No, không thêm dòng AI vào mô tả (theo quyết định của bạn). Lịch cố định sau này: Thứ Bảy 12:00 ET hằng tuần · trước đó: XONG, CHỜ BẠN XEM — `app/data/videos/2/video.mp4` (28:34). Đã sửa hết lỗi nhẹ theo yêu cầu; vòng kiểm cuối ĐẠT / ĐĂNG ĐƯỢC.

## Đóng gói

- **Tiêu đề:** The ENTIRE History of the Austro-Hungarian Empire (Full Documentary) — 68 ký tự, đúng khuôn.
- **Chữ thumbnail:** SHATTERED IN 1918 (bản máy "THE EMPIRE THAT VANISHED" bị agent soát loại: lệch sự thật + lặp chữ EMPIRE).
- **Thumbnail:** `app/data/videos/2/thumbnail.jpg` — ảnh thật Franz Joseph 1910 + bản đồ dân tộc Áo-Hung (biên giới 1914/1920) có vết nứt vẽ code. **Không ảnh AI.**
- **Khi đăng:** đưa "Austria-Hungary" + "Habsburg" vào 1-2 dòng đầu mô tả, tên chương, tag. Mô tả phải có mục **Image credits** (app tự thêm từ 23 dòng nguồn).

## Nội dung

- **Góc kể:** *The Empire That Survived by Making Deals* — đế chế sống nhờ thoả hiệp (hôn nhân → Thoả hiệp 1867 → mặc cả 10 năm/lần), đến 1914 lần đầu chọn KHÔNG thoả hiệp (tối hậu thư) và tan rã trong 14 ngày tháng 10/1918. Bốn mất mát của Franz Joseph (Maximilian 1867, Rudolf 1889, Sisi 1898, Franz Ferdinand 1914) làm nhịp cảm xúc.
- **Hook:** lễ đăng quang 8/6/1867 — người từng bị kết án tử (treo hình nộm) đội vương miện cho chính hoàng đế đã kết án mình.
- **Kịch bản chốt:** [script-final.md](01-austro-hungarian/script-final.md) — 41 đoạn, 3.552 từ.
- **Fact:** 126 fact, 3 agent research + 3 agent kiểm fact (55 giữ · 71 sửa · 0 bỏ) → [facts-final.json](01-austro-hungarian/facts-final.json). Research gốc ở `01-austro-hungarian/research/`.
- **Kết:** "An empire that lives by deals can survive almost anything, except the day it stops making them."

## Hình + giọng

- **146 cảnh:** 123 vẽ bằng code (HyperFrames: bản đồ động, nhân vật hoạt hình, dòng thời gian) + **23 ảnh thật public domain (15,8%)**, 0 ảnh AI. Danh sách ảnh + nguồn: [photo-map-final.json](01-austro-hungarian/photo-map-final.json); kho 36 ảnh: `01-austro-hungarian/photo-pool/`.
- **Giọng:** Gemini TTS, giọng Charon, có bản đọc chỉ đạo ngữ điệu từng câu. **Dài 28:28** (dài hơn ước tính 24 phút vì khoảng lặng nhấn nhá).
- Giọng đã qua **kiểm bằng Whisper** (chép lời → so từng từ): bắt và sửa 2 lỗi TTS (rò lời chỉ đạo ở 2:21, đọc lặp ở 9:41). Phụ đề làm lại theo mốc thật.

## Chi phí

| Việc | Tiền | Ghi chú |
|---|---|---|
| Gemini TTS | 12.844 đ (app ghi) + 1 câu đọc lại + vài khúc của 3 lần đọc lại bị chặn (không ghi, ước < 5.000 đ) | hạn mức ngày 80.000 đ |
| Ảnh | 0 đ | không dùng ảnh Gemini |
| Claude dựng hình (ô ⑨) | quota Max 20x | 22 đoạn · 295 phút Opus cộng dồn (8 luồng → ~40 phút thực) · 1.027 lượt · ≈ $65,6 nếu tính giá API |
| Claude research + ~25 agent kiểm chéo/sửa | quota Max 20x | không đo riêng |

## Việc bạn cần kiểm (sáng mai)

1. **Kịch bản:** đọc `script-final.md` — nhất là hook (đoạn 1) và kết (đoạn 41); 3 câu quan điểm cá nhân còn giữ ("My take", "For me", "Here's my view").
2. **Video cuối:** xem nhịp hình, bản đồ có đúng năm không, ảnh thật có đúng chỗ không, phụ đề khớp lời.
3. **Nghe:** 2:21 (đoạn chèn "Hold on to that word. Ultimatum." — nghe có liền giọng không) và 9:38-9:42 (chỗ cắt câu lặp).
4. **Thumbnail:** góc trên trái bản đồ hơi sáng — nếu muốn chữ nổi hơn thì làm tối thêm.
5. **Độ dài:** bạn đã chốt GIỮ NGUYÊN (28:34).

## Chỗ chưa ổn đã biết

- Cảnh 89 (Sarajevo) ảnh gốc nhỏ 800×649 → hơi mờ ở 1080p.
- Tên riêng nước ngoài (Deák, Palacký, Königgrätz…) do TTS tự đọc — Whisper nghe hơi khác chính tả, cần tai người xác nhận.

## Tuỳ chọn thêm

- Kho ảnh sau cùng có 47 ảnh (lúc ghép cảnh mới có 36). Ảnh mới có thể dùng khi sửa bản final: Otto von Habsburg 1963 (CC BY 4.0) / 2006 (CC BY-SA 4.0) cho đoạn picnic 1989 — **nếu dùng phải ghi tên giấy phép trong mô tả**; trang Wiener Zeitung tuyên chiến 1914; bản đồ chia cắt 1922; tranh Klimt *The Kiss* (cảnh 79 hợp, nhưng sát cảnh ảnh 78).

## Video cuối

- **File đăng:** `app/data/videos/2/video.mp4` (bản chính của app) — **28:34**, 1920×1080, 30 fps, H.264 + AAC, ~1,72 GB. Kết: phụ đề cuối mờ đi → giữ cảnh Prague → mờ về đen → 0,7 s đen hẳn, im lặng.
- Thumbnail: `app/data/videos/2/thumbnail.jpg` · Mô tả + 41 chương + 11 tag + Image credits: app ô ⑨ (http://127.0.0.1:8765/videos/2?view=9).
- Bản cũ đã xoá hết theo yêu cầu (2026-09-27), chỉ giữ 1 bản hoàn chỉnh. ⚠️ Bấm "Ráp lại" trong app sẽ render đè `video.mp4` bằng bản CHƯA có đuôi mờ dần — phải làm lại đuôi bằng ffmpeg (cách làm ghi ở MAIN.md).

### Lịch sử sửa (chi tiết trong `01-austro-hungarian/`)
1. Soát chữ trên hình trong mã (2 agent) → 20 chỗ.
2. Soát bằng mắt bản nháp (3 agent) → 2 nặng + 10 vừa + ~30 nhẹ → sửa.
3. Chỉnh 6 lỗi nhẹ + phụ đề mồ côi.
4. **Theo yêu cầu của bạn "sửa hết lỗi nhẹ"** (2026-09-27): nhà thờ Matthias kiểu Gothic 1867 · bộ đếm 36,4% đúng lúc · thẻ Franz Joseph I có khoảng trống · nhãn AUSTRIA không bị cắt · 2 cảnh bạo lực làm nhẹ (bắn chỉ thiên; dao dừng trước cổ áo) · tiệm Schiller + xe khớp nhau · lâu đài Saint-Germain vẽ lại · bản đồ tổng kết vẽ lại theo biên giới thật · cân dòng phụ đề.
5. Vòng kiểm thêm tìm ra và đã sửa: bản đồ Brusilov hiện sớm 8 s · thẻ Schönbrunn che ảnh · Dalmatia tô như biển · râu Franz Joseph 1866-67 phủ cằm (6 hình) · nền phụ đề rộng cố định → ôm từng dòng · phụ đề mỗi cái một câu · đoạn kết (phụ đề mờ trước, kết bằng màn đen).
- Vòng kiểm cuối: **ĐẠT** (kiểm điểm sửa) + **ĐĂNG ĐƯỢC** (soát toàn bộ, 0 nặng/vừa).

### Vòng sửa nốt 10 lỗi rất nhẹ (theo yêu cầu, luật "đúng thời kỳ") — ĐÃ XONG
- Mây không còn đè thẻ Querétaro · bán đảo Ý 1882 liền khối, biên giới 1882 (Trentino/Trieste/Istria thuộc Áo) · vệt da dưới râu Franz Joseph · bàn Mayerling không còn chất lỏng/màu đỏ (ly rỗng, chai nút bần, nến).
- "Stay alive for our children!" nằm trên cảnh xe ở Sarajevo · kỵ binh không bị cắt mép · cảnh Spa + thẻ "Spa, May 1918" chỉ vào khi lời đọc nói tới Spa (trước đó là thư Sixtus).
- Thêm hình **Phòng Salon Trung Hoa Xanh** đúng nội thất 1918 (rococo trắng-vàng, giấy dán tường Trung Hoa xanh, đèn chùm nến pha lê, bàn viết gỗ gụ — đối chiếu trang chính thức Schönbrunn); cảnh ký dùng cùng chiếc bàn.
- Bảng Palacký đủ thời gian đọc, chuyển cảnh sạch; tóc Palacký khớp cảnh trước.
- Đèn điện ở ga tàu điện ngầm Budapest 1896: GIỮ (tuyến chạy điện, ga dùng đèn điện — đổi sang nến mới là sai thời kỳ).
- **Phụ đề làm lại hoàn toàn:** file riêng `captions.srt` (không đụng mốc cảnh), mỗi câu 1 phụ đề, câu dài tách sẵn với mốc thật từng phần, không kết thúc bằng giới từ/mạo từ, không ngắt dòng giữa cụm từ ngắn hay tên 2 chữ; mốc bắt đầu = lúc giọng vang lên. Đo lệch: trung vị 0,07 s; 11 phụ đề lệch còn lại được đặt theo số đo của agent kiểm.

### Còn lại (không sửa)
- Sicily trên bản đồ 1882 phần lớn nằm dưới dải phụ đề (đổi khung bản đồ sẽ phá các thẻ chú thích).
- Chữ ROME hơi lệch ra biển trên bản đồ 1882. "Sopherl!" hiện 0,54 s (đúng bằng lúc giọng đọc).

### 2026-09-28 — Bỏ phụ đề in trong hình, đăng lại
- User chốt: không in phụ đề vào hình, chỉ tải `captions.srt` lên YouTube làm CC.
- Render lại từ bản sao `hf/` bỏ 367 div `.cap` (19m26s), đuôi 5,52 s ghép lại (khung Prague không chữ → mờ đen → đen). Tiếng giống bản cũ từng byte (MD5). `video.mp4` = bản mới 28:34; bản cũ đã xoá.
- ⚠️ `hf/index.html` trong app vẫn còn lớp phụ đề — bấm "Ráp lại" sẽ in phụ đề trở lại.
- YouTube: xoá V64v64-b9H8, đăng lại **https://youtu.be/SM9Vxk60AVc** — đủ tiêu đề/mô tả/41 chương/credits, 11 tag, thumbnail, CC captions.srt, not for kids, paid promo No, AI No; Scheduled 3/10/2026 12:00 PM (New York) = 23:00 VN.

- **05/10/2026 — đổi thumbnail:** CTR 1,0% sau ~1,2K lượt hiển thị, 29 view (86% từ Suggested) → thay bằng `video/01-austro-hungarian/thumbnails/thumb-A.jpg` (cùng chữ SHATTERED IN 1918, bỏ bản đồ, nền đỏ sẫm, mặt Franz Joseph 1910 phóng to; dựng bằng `make_thumbs.py`, ảnh public domain). Bản cũ vẫn ở `app/data/videos/2/thumbnail.jpg`. Mốc so sánh: CTR 1,0% trước khi đổi.
