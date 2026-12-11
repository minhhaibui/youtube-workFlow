# Video #3 — Alexander's Empire (the Macedonian Empire)

> **CẬP NHẬT 9/10/2026 (bản cuối, thay mọi thông tin cũ bên dưới về video/thumbnail):**
> - Video: `app/data/videos/4/video.mp4` — 11:24, 4K, đã sửa 24 lỗi nhẹ trên hình, đọc lại 20 câu cho tự nhiên (`rewrite-v2.json`), có đuôi kết 8 s, đã phủ lớp giấy ĐỨNG YÊN (`tools/video/look.sh` bản 11/10/2026: chỉ vân giấy + tối góc; user bảo bỏ rung/mờ/hạt của bản 9/10 vì xem mỏi mắt — dựng lại 11/10, tiếng y hệt bản cũ, cuối về đen hẳn). Đây là bản DUY NHẤT; bản rung và các bản cũ đã xoá. KHÔNG bấm "Ráp lại" (mất lớp giấy + đuôi; muốn sửa hình thì: sửa seg → repack/render → outro.sh → chép lại metadata.txt → look.sh trên video-final.mp4, look.sh nay tự mờ về đen ở cuối).
> - Thumbnail: **USER ĐÃ CHỌN 11/10/2026 cho test A/B: `thumbnails/thumb-C.jpg`** ("WHY DID IT FALL?", bản chính, đang nằm trong app) **và `thumbnails/thumb-F.jpg`** ("ALEXANDER / NO HEIR.") — Alexander cưỡi ngựa cùng đội quân, vẽ bằng code. Bản D, E không dùng; bản A (3 khung bản đồ) và B cũ đã bỏ. Dòng "Thumbnail map borders…" đã bỏ khỏi mô tả.
> - Phụ đề tải lên: `app/data/videos/4/subtitles.srt` (đã đổi chữ theo 20 câu mới).


> Kênh: *From Crown to Dust* (Lịch sử toàn tập) · Ngách ĐẾ CHẾ · KHUÔN `Why [X] Fell — The ENTIRE History` · Video #4 trong app (http://127.0.0.1:8765/videos/4)
> Làm: 2026-10-08 bằng workflow `lam-video` (Claude tự duyệt, mỗi cổng có agent độc lập soát — chi tiết ở [kiem-cheo.md](03-macedonian/kiem-cheo.md))
> **Trạng thái: XONG, CHỜ BẠN XEM — `app/data/videos/4/video.mp4` (11:24, 4K).** CHƯA tải lên, CHƯA hẹn giờ. Lịch dự kiến nếu bạn duyệt: Thứ Bảy 17/10/2026 12:00 ET (23:00 giờ VN). Soát hình 3 vòng: lỗi nặng và vừa đã sửa; còn lỗi NHẸ chưa sửa, liệt kê ở dưới để bạn quyết. **Hai thumbnail đều do agent dựng, bạn chưa duyệt.**

## Đóng gói

- **Tiêu đề:** Why Alexander's Empire Fell — The ENTIRE History — 48 ký tự, nêu câu hỏi sụp đổ, không nói đáp án, không có đuôi "(Full Documentary)". Cả 5 tiêu đề app đề xuất đều bị loại (khuôn cũ; bản app khuyến nghị còn nói thẳng đáp án). Bản dự phòng cho A/B: "…— The ENTIRE History in 12 Minutes" (video dài 11:24, "12" là làm tròn lên).
- **Chữ thumbnail:** bản đang dùng là **WHY DID IT FALL?**. Cổng ② chốt "WHY DID IT FALL APART?" (app vẫn lưu câu này); người dựng thumbnail rút gọn cho chữ to và đồng bộ video 1, 2.
- **Thumbnail A (đang nằm trong app):** `03-macedonian/thumbnails/thumb-A.jpg` = `app/data/videos/4/thumbnail.jpg`, 1920×1080 — 3 khung bản đồ **359 BC → 323 BC → 301 BC**, vẽ bằng code, không người, không thương vong. **Không ảnh AI.** Bản app sinh chỉ là nền tạm; cả 3 concept của app là tranh AI (một cái vẽ Alexander hấp hối) nên bị loại.
- **Thumbnail B (để test A/B):** `03-macedonian/thumbnails/thumb-B.jpg` — Alexander trên ngựa (hình vẽ code của cảnh 22) + "ALEXANDER'S EMPIRE" + "336–323 BC". Bản này không có câu hỏi "tại sao sụp đổ"; khung đó khi ấy chỉ còn ở tiêu đề.
- **Khi đăng:** mọi thứ dán sẵn ở [upload.md](03-macedonian/upload.md) — mô tả 3.376 ký tự, 27 chương, 12 tag, 11 dòng Image credits + 1 dòng nguồn biên giới bản đồ thumbnail, cài đặt tải lên, End Screen bắt đầu 11:06.

## Nội dung

- **Góc kể:** *The Empire That Was One Man* — sợi chỉ bạn đề xuất dùng được, không phải đổi. Điệp khúc **"It all ran through one man."** nhắc ở chương lời thề Corinth, chương xe tang và câu chốt. Bảng fact đỡ ở mọi chương: lời thề thề với "Philip or his descendants", Thebes nổi dậy vì một tin đồn, không chịu có người kế vị trước khi đi, giữ nguyên bộ máy Ba Tư, hai lần quân nổi loạn dập bằng uy tín cá nhân, hai vua không ai cai trị nổi.
- **Hai điều kiện giữ cho đúng sử:** nói rõ thứ sụp là SỰ THỐNG NHẤT, các mảnh sống thêm 108–275 năm; thừa nhận Philip dựng thứ bền ("Philip built the machine… That part was durable").
- **Hook (15 giây đầu):** "Eleven years. That's all it took to conquer one of the largest empires of the ancient world, about two-thirds the size of the lower 48 states. Then, in about forty years, it was torn to pieces. Why?" — chỉ câu hỏi + độ lớn, không lộ đáp án, không thương vong.
- **Kịch bản chốt:** [script-final.md](03-macedonian/script-final.md) — **27 đoạn, 1.807 từ** (mục tiêu ~1.705, dư khoảng 6%), 11 con số năm "BC" (trần ~15), câu trung bình khoảng 11 từ. Kiểm cuối kịch bản: 0 nặng / 0 vừa / 1 nhẹ (đã sửa).
- **Fact:** 74 fact, 3 agent kiểm độc lập (**49 giữ · 25 sửa · 0 bỏ**; 45 mức high, 27 medium, 2 low) → [facts-final.json](03-macedonian/facts-final.json). Research gốc ở `03-macedonian/research/`.
- **Đoạn "vì sao hôm nay còn liên quan"** (đoạn 25): Alexandria vẫn là thành phố lớn thứ hai Ai Cập, tiếng Hy Lạp chung và Tân Ước, Augustus đứng trước mộ.
- **Kết:** "Eleven years to conquer, about forty to tear apart, and the reason was already carved on that stone at the start. It all ran through one man." — vọng lại câu mở. Sau đó là đoạn 27 mời xem video kế (Aztec Empire) + Subscribe.

## Hình + giọng

- **73 cảnh:** 62 vẽ bằng code (HyperFrames, 10 đoạn seg-01…seg-10) + **11 ảnh thật (15,1%)**, 0 ảnh AI. Giấy phép đã đối chiếu API Wikimedia Commons 11/11: 5 public domain, 6 CC BY-SA có ghi tên giấy phép (cảnh 3, 9, 15, 61, 63, 65). Danh sách + nguồn: [photo-map-final.json](03-macedonian/photo-map-final.json); bản đã xử lý: `03-macedonian/photo-final/`; kho ảnh: `03-macedonian/photo-pool/`.
- **Giọng:** Gemini TTS, giọng Charon, **dài 11:16** (675,76 s), khoảng 160 từ/phút. Trước khi đọc cả bài đã thử 2 kiểu chỉ đạo nhịp trên 2 đoạn đầu và chọn bản B ([pace-test.md](03-macedonian/pace-test.md)); không tăng tốc bằng máy.
- **Kiểm bằng Whisper** (2 mô hình, so từng từ): không rò lời chỉ đạo, không lặp, không bỏ câu. Bắt và sửa **1 lỗi đọc sai chữ**: 9:39 "Macedonia itself **met** Rome" đọc thành "meant Rome". Đọc lại riêng câu này rồi cắt ghép vào khoảng lặng, không đọc lại cả bài. Bản lỗi giữ ở `app/data/videos/4/voice-v1-loi.mp3`.
- **Phụ đề:** không in vào hình; `app/data/videos/4/subtitles.srt` (185 câu, mốc thật theo Whisper, lệch trung vị 0,05 s, lớn nhất 0,32 s) để tải lên làm CC.
- **Render:** 4K 3840×2160, 30 fps.

## Chi phí

| Việc | Tiền | Ghi chú |
|---|---|---|
| Gemini TTS | **5.070 đ** (app ghi, `voice.vnd`) + 599 đ thử tốc độ đọc (đã vào sổ chi của app) + khoảng 200 đ đọc lại câu 9:39 (6 lượt ngắn, CHƯA vào sổ app) | 16.899 token audio |
| Ảnh | 0 đ | không dùng ảnh Gemini |
| Claude dựng hình (ô ⑨) | quota Max | 10 đoạn · 132,1 phút Opus cộng dồn (8 luồng) · 502 lượt · ≈ $28,9 nếu tính giá API |
| Claude research + agent kiểm chéo/sửa/soát hình 3 vòng | quota Max | không đo riêng |

## Việc bạn cần kiểm

1. **Hook (đoạn 1) và kết (đoạn 26–27):** đọc `script-final.md`. Câu mở dùng phép so "two-thirds the size of the lower 48 states".
2. **2 câu quan điểm cá nhân còn giữ:** đoạn 2 "I don't think that holds up." (bác ý "đế chế quá lớn") · đoạn 23 "I think that is the real proof."
3. **Nghe 9:36–9:43** — chỗ cắt ghép giọng ở **9:38–9:41** (hai điểm nối 578,10 s và 580,28 s). Máy đo không thấy tiếng tách, Whisper nghe đúng chữ; chưa ai nghe bằng tai.
4. **Nghe 0:57** "longer than three men **are** tall" — cả 2 mô hình Whisper chép thành "or tall", đọc lại 3 lần vẫn vậy nên giữ nguyên. Cần tai người xác nhận.
5. **Thumbnail:** chọn A hay B làm bản chính, và có giữ chữ "WHY DID IT FALL?" (thay cho "…FALL APART?" đã chốt ở cổng ②) không. Hai điểm về độ chính xác của bản A:
   - Khung **359 BC**: bộ dữ liệu không có biên giới Macedonia thời Philip, nên chấm đỏ là hình **vẽ tay xấp xỉ** (vùng quanh vịnh Thermaic), các đường biên nhạt xung quanh là của năm 400 BC.
   - Khung **301 BC**: dùng bộ dữ liệu `world_bc300` (tình trạng ngay trước trận Ipsus, đủ 5 vương quốc). Cổng ②/③ từng nêu vùng Seleucid trong bộ này còn chạm sông Indus trong khi bảng fact không có dữ kiện đỡ mép đông; `upload.md` không ghi đã xử lý điểm này → cần nhìn lại.
6. **Đuôi và End Screen (11:06–11:24):** khung "Next: the Aztec Empire" trên nền xanh đậm, mờ dần từ khoảng 11:21, đen hẳn từ 11:23, im lặng.
7. **Chỗ nghi ngờ về nội dung:**
   - Độ dài 11:24 và 1.807 từ, hơn mục tiêu 11 phút / 1.705 từ khoảng 6%. Tiêu đề A/B "in 12 Minutes" là làm tròn lên.
   - Dải băng chữ Hy Lạp ở 10:49–10:55 giờ là câu thật "ΕΝ ΑΡΧΗ ΗΝ Ο ΛΟΓΟΣ" (Gioan 1:1), đọc rõ. Mô tả cảnh ban đầu yêu cầu chữ "không đọc được"; người sửa hình đổi sang câu thật để khỏi có chữ bịa. Bạn quyết có để một câu Kinh Thánh hiện trên hình không.
   - 3 chỗ fact còn hở: #35 (số 20.000 talent của Arrian ghi theo trí nhớ — lời không dùng số này), #47 (trang Diodorus 18A không mở được ở lượt soát), #44 (quãng đường 22.000 dặm, độ tin thấp — không dùng trong lời).
   - Đoạn mời xem video kế nói "less than two years" (Cortés vào 11/1519, thành thất thủ 8/1521): hai mốc này không có trong bảng fact, đã kiểm ngoài bằng Wikipedia; cảnh kết không in số.
   - "about 190 years" ở Pydna: bảng fact ghi 191; lời rào vì năm Philip lên ngôi (360/359) còn tranh cãi.
   - Chương "01:48 Murder at the Wedding" trong mô tả có chữ "Murder" — muốn thật an toàn thì đổi thành "A Wedding at Dawn".
   - Tên riêng (Gaugamela, Diodorus, Arrian, Perdiccas, Hephaestion, Antigonus) do TTS tự đọc — cần tai người.

## Chỗ chưa ổn đã biết

**Cập nhật 9/10/2026 (vòng 4, chi tiết ở [qa-r4-fixes.md](03-macedonian/qa-r4-fixes.md)):** 23/24 mục hình dưới đây đã sửa trong các file seg (mục gạch ngang), 1 mục thẩm lại không phải lỗi (550 s). Các chỗ sửa mới kiểm bằng khung chụp HyperFrames, **CHƯA ráp lại video** — `video.mp4` trong app vẫn là bản cũ (bản sao: `03-macedonian/video-truoc-sua-nhe.mp4`); sẽ ráp một lần sau khi giọng đọc lại ~20 câu (`rewrite-v2.json`). 5 thẻ chữ đã đổi theo lời MỚI (It wasn't. / Egypt didn't put up a fight / new guy on top / who he was, not any institution / Why does any of this still matter?) nên đang lệch với giọng cũ. Nhóm "Khác" chưa đụng.

Còn hở sau vòng 4: chuyển động mới xem khung tĩnh; khoảng 17 nét vẽ dần khác (tween `strokeDashoffset`) có thể bật hiện thay vì vẽ dần — chưa sửa, không sai nội dung.

Danh sách gốc (soát hình vòng 1–3): lỗi NHẸ soát hình tìm ra. Danh sách tôi nhận được bị cụt ở mục cuối (đang dở ở cảnh 52), nên có thể thiếu một vài mục. Mốc tính theo giây video. Trước khi ghi, tôi đã mở mã và 4 khung hình của bản cuối để bỏ những mục đã được sửa ở vòng 1–2 (nhãn "northern India", ba bộ đếm 2,300 / 11 / 40, dải chữ Hy Lạp bịa).

**Chữ và số trên hình**
- ~~309,8 s (seg 05): thẻ hiện "**1 days of rain**" khoảng 0,8 s trước khi bộ đếm chạy (đã xem khung 310,1 s: còn nguyên). Bộ đếm chạy 1→70 nên thoáng hiện số trung gian như "69 days of rain"; số chốt 70 đúng fact.~~ → **ĐÃ SỬA vòng 4: bỏ bộ đếm, ghi tĩnh "70 days of rain".**
- ~~353 s (seg 06): nhãn "second-in-command" thiếu chữ rào "effectively" (lời và fact #37 đều có).~~ → **ĐÃ SỬA vòng 4: "effectively his second-in-command".**
- ~~293,6 s (seg 05): cả 6 ô tỉnh vẽ cùng một hình người Ba Tư, ngụ ý TẤT CẢ tổng trấn là người Ba Tư; lời chỉ nói "often".~~ → **ĐÃ SỬA vòng 4: 2/6 ô đổi sang người Macedonia khi vua mới lên.**
- ~~481,6–487 s (seg 08, cảnh 52): huy hiệu gia đình tắt theo thứ tự "sister" trước "son", ngược trình tự fact #53 (con trai mất 310/309, em gái 308 TCN). Mục này bị cụt trong danh sách tôi nhận.~~ → **ĐÃ SỬA vòng 4: half-brother → mother → son + wife → sister.**
- ~~82 s (seg 01): thẻ "father and son, one wing each" chỉ hiện rõ từ 83 s, ngay trước khi chuyển cảnh; đè lên bờ biển.~~ → **ĐÃ SỬA vòng 4 (một phần): thẻ rõ từ ~81,4 s; vẫn nằm trên bờ biển (không dời, chữ đọc rõ).**
- ~~120 s (seg 02): nhãn "Philip himself" không có vạch chỉ vào tượng thứ 13; tượng này giống hệt 12 tượng thần.~~ → **ĐÃ SỬA vòng 4: thêm mũi tên chỉ vào tượng 13; tượng giữ nguyên dáng (đúng ý nguồn).**
- ~~173 s (seg 03): khung trống khoảng 3 s lúc đọc "the peace rested on one living man"; ghim hiện trễ tới 175 s.~~ → **ĐÃ SỬA vòng 4: ghim vào sớm hơn 0,9 s.**

**Chữ đè hình, sát mép**
- ~~410 s (seg 07): thẻ "The king died. Clouds." chạm đỉnh tháp cổng; thẻ "no adult heir" nhảy vị trí.~~ → **ĐÃ SỬA vòng 4: nhích thẻ lên, hết chạm tháp. Ý "no adult heir nhảy vị trí" không tái hiện được.**
- ~~463 s (seg 07): biểu tượng xe tang đè lên nhãn "Syria".~~ → **ĐÃ SỬA vòng 4: dời nhãn "Syria".**
- ~~497,5 s (seg 08): thẻ trích "They all abstained…" trôi sát mép trên khung, dòng nguồn cách mép khoảng 15 px.~~ → **ĐÃ SỬA vòng 4: hạ thẻ, cách mép ~65 px.**
- ~~516,5 s (seg 08): thẻ "five rival royal courts" và ô đếm "5" chồng lên dãy núi.~~ → **ĐÃ SỬA vòng 4: bỏ núi nằm dưới ô đếm + thẻ.**
- ~~637 s (seg 10): thẻ "the future emperor Augustus" che gần hết cây đuốc bên phải (đã xem khung 637 s: còn nguyên).~~ → **ĐÃ SỬA vòng 4: dời thẻ vào giữa hai cây đuốc.**
- ~~664,5 s (seg 10): bóng người đổ ngang qua dòng "Philip or his descendants" trên phiến đá kết, thoáng nhìn giống người nằm.~~ → **ĐÃ SỬA vòng 4 (giảm): bóng nhạt hơn 0,42 → 0,24; cần mắt người xem lại.**

**Đúng thời kỳ**
- ~~168–171 s (seg 03): thành Thebes vẽ như lâu đài trung cổ (hai tháp vuông răng cưa), khác hẳn Thebes ở 130–135 s.~~ → **ĐÃ SỬA vòng 4: tường phẳng + tháp mái dốc, cùng kiểu Thebes ở 130–135 s (vẽ trung tính, không có nguồn hình dáng).**
- ~~104–109 s (seg 02): lối vào nhà hát Aegae có hai tường đá rất cao, giống đường hầm sân vận động; mô tả yêu cầu tường thấp, lối lộ thiên.~~ → **ĐÃ SỬA vòng 4: bờ đất + tường chắn đá thấp, lối lộ thiên.**
- ~~431,8–436,2 s (seg 07): Perdiccas mặc giáp trắng, áo choàng đỏ dài, ủng vàng — giống tướng La Mã hơn sĩ quan Macedonia năm 323 TCN.~~ → **ĐÃ SỬA vòng 4: áo choàng ngắn màu đất, ủng da nâu.**
- ~~652 s (seg 10): thuyền trong cảng là thuyền buồm nhỏ kiểu hiện đại (đã xem khung 652 s: còn nguyên).~~ → **ĐÃ SỬA vòng 4: thuyền cổ buồm vuông + mái chèo.**
- ~~535 s (seg 08): băng vải (diadem) của hai ông vua già vẽ dày, có nút, trông như khăn băng bó.~~ → **ĐÃ SỬA vòng 4: dải vải mảnh, tóc xám đậm hơn.**

**Bản đồ**
- ~~159–168 s (seg 03): bộ đếm ngày và đường đỏ hành quân lệch nhau; có bóng đầu người tím đen đè lên biển suốt cảnh.~~ → **ĐÃ SỬA vòng 4: đường đỏ vẽ dần khớp bộ đếm; bỏ bóng đầu người.**
- ~~440 s (seg 07): tỉnh cực đông tô xanh xám gần trùng màu biển.~~ → **ĐÃ SỬA vòng 4: đổi màu 3 tỉnh tông xanh xám.**
- 550 s (seg 09): vùng xanh "Ptolemy's line" kéo dọc bờ Libya sang tây quá xa, gây cảm giác Ai Cập trải hết Bắc Phi. → **Thẩm lại vòng 4: KHÔNG phải lỗi, không sửa** — vùng xanh dừng ở Cyrenaica (~20°Đ), vùng nhà Ptolemy có giữ; mép tây bản đồ ở ~13°Đ.
- ~~575,1–578,9 s (seg 09): chữ "Rome" nằm trên biển Ionia / bờ tây Hy Lạp, bóng đỏ phủ cả Hy Lạp và Macedonia trước khi lời kể tới Pydna (đã xem khung 577 s: còn nguyên).~~ → **ĐÃ SỬA vòng 4: bóng dừng ở mép tây, chữ "Rome" nằm trong bóng kèm mũi tên chỉ về tây.**

**Nhân vật**
- ~~202–212 s (seg 04): kỵ sĩ Ba Tư mặt cùng màu vàng với mũ trùm, một mắt tròn, trông như mặt nạ.~~ → **ĐÃ SỬA vòng 4: mặt nghiêng màu da + râu.**
- ~~282,9–293,3 s (seg 05): người cưỡi voi chỉ là chấm đen lơ lửng trên lưng voi; khăn của Porus có cục tròn như mũ len.~~ → **ĐÃ SỬA vòng 4: đầu người cưỡi sát vai; nút khăn nhỏ phía trước.**

**Khác**
- Ảnh thật: cảnh 24 (khảm Alexander, hai chi tiết) nửa phải lệch tông và hơi mềm; cảnh 43 (tấm đất sét) ảnh gốc mềm; cảnh 49 chỉ cao 752 px; 7 ảnh nạp ở bề ngang 1920 trong khi video render 4K.
- Thumbnail B: 2 lông trắng trên mũ chạm mép dưới chữ "ALEXANDER'S".
- `voice.duration` trong app ghi 675,88 (thật 675,76).
- Lỗi công cụ chưa sửa mã: `ytapp.py photo` cắt dòng nguồn sau dấu `;` (đã gửi lại đủ 11/11 bằng cách khác).
- `video-log.csv` còn ghi video 2 theo tiêu đề cũ "The ENTIRE History of the Byzantine Empire (Full Documentary)"; `upload.md` của video này gọi nó là "Why the Byzantine Empire Fell — The ENTIRE History". Tôi không sửa dòng đó.

## Video cuối

- **File đăng:** `app/data/videos/4/video.mp4` — **11:24** (683,79 s = 675,77 s nội dung + 8 s đuôi), 3840×2160, 30 fps, H.264 + AAC, **1,91 GB** (1.907.300.938 byte). Đuôi kết 8 s: giữ khung "Next: the Aztec Empire" → mờ dần → đen hẳn, im lặng. Chỉ còn một bản `video.mp4`, không có bản nháp.
- Thumbnail: `app/data/videos/4/thumbnail.jpg` (= thumb-A) · Phụ đề CC: `app/data/videos/4/subtitles.srt` · Mô tả, chương, tag, cài đặt: `03-macedonian/upload.md`.
- ⚠️ Bấm "Ráp lại" trong app sẽ ghi đè `video.mp4` bằng bản KHÔNG có đuôi kết, dựng lại mô tả (mất dòng nguồn bản đồ thumbnail, mốc chương 06:02 có thể về 06:07) và có thể ghi đè `thumbnail.jpg` bằng nền tạm. Khi đó chạy lại `tools/video/outro.sh 4 8`, lấy mô tả trong `upload.md` và chép lại thumb-A.

### Lịch sử sửa (chi tiết trong `03-macedonian/`)

1. **Cổng ② đóng gói:** bỏ cả 5 tiêu đề app, đổi chữ thumbnail, loại cả 3 concept thumbnail AI; thay bằng 3 khung bản đồ. Bắt được 2 chỗ trong dữ liệu biên giới: không có Macedonia thời Philip, và bộ "300 BC" thật ra là tình trạng trước trận Ipsus (in 301).
2. **Cổng ③ fact:** 25/74 fact sửa. Sai thật đáng nhớ: 30.000 thanh niên Ba Tư tới Susa chứ không phải Opis; vây Tyre chỉ trong năm 332; "five kings" đếm sai (6 người đội băng, 5 triều đình); Apama là người Sogdia; Ptolemy không phải "bạn thuở nhỏ"; bỏ số hiệu tấm đất sét không kiểm được; bỏ "outnumbered two to one" ở Issus và "about a hundred" voi của Porus.
3. **Cổng ④ kịch bản:** 23 đề xuất → 23 chỗ sửa (1 nặng, 10 vừa, 12 nhẹ), 1.829 → 1.807 từ. Câu mở rút từ 48 xuống 37 từ để câu hỏi lọt trong 15 giây đầu; cắt 2 ý phụ (Philip làm con tin, vây Tyre); bớt 7 tên riêng dùng một lần; thêm đoạn mời đăng ký. Một đề xuất bị bỏ vì sai sử (Augustus và Tân Ước "cùng lúc").
4. **Cổng ⑤ chia cảnh:** áp cả 73 mô tả hình (13 nặng, 38 vừa, 22 nhẹ). 8 đề xuất của agent bị sửa nội dung trước khi áp, ví dụ: bỏ băng vải hoàng gia trước năm 330 TCN, bỏ nền khảm sỏi Pella năm 335, khiên ở Thebes chỉ nghiêng (mới bỏ phiếu đuổi đồn binh), trả chữ "however," vào câu trích Justin. Các cảnh chết chóc đổi thành biểu tượng (áo choàng trắng, tường chìm, mũ nứt, đèn tắt, lều trống).
5. **Cổng ⑦ ảnh thật:** 11/11 đạt (0 nặng, 0 vừa, 5 nhẹ). Khảm Alexander ghép từ hai chi tiết sạch, bỏ phần giữa có người bị đâm; cắt nhãn tủ kính khỏi ảnh tấm đất sét. Bắt lỗi `ytapp.py` làm cụt cả 11 dòng nguồn, gửi lại đủ.
6. **Cổng ⑧ giọng:** sửa 1 lỗi đọc sai (9:39); làm lại 159 mốc `voice.srt` theo Whisper (mốc ước của app lệch tới 4,8 s); tách 1 mốc dài để cảnh 54 vào đúng lúc; sửa công cụ `captions.py` để câu trích dài có mốc riêng từng phần. Kiểm cuối giọng: 0 nặng / 0 vừa / 2 nhẹ.
7. **Soát hình vòng 1** ([qa-r1-fixes.md](03-macedonian/qa-r1-fixes.md)) — sửa 12 chỗ: ba hình người nằm ngang làm thước đo cây giáo trông như xác → thước nét đứt + người đứng; 8 người quỳ nhìn từ trên trông như nằm sấp → quỳ nhìn nghiêng; Philip năm 336 TCN tóc bạc → tóc đen (46 tuổi); dấu ngoặc kép lời thề ôm cả phần không phải nguyên văn; tóc Alexander và tay Parmenion ở Pella; viên sĩ quan ở Granicus chĩa kiếm vào chính Alexander → dời sang phía kỵ sĩ Ba Tư; nhãn "northern India" đặt sai chỗ; 6 tướng đội mũ kiểu cảnh sát thế kỷ 19 → đầu trần; mũ ở cảnh giường trống → mũ Phrygia; bỏ bộ đếm 0→2,300; Augustus vẽ như trẻ con → dáng người lớn khoảng 32 tuổi; chữ Hy Lạp bịa → câu Koine thật.
8. **Soát hình vòng 2** ([qa-r2-fixes.md](03-macedonian/qa-r2-fixes.md)) — sửa 2 chỗ: bỏ hai bộ đếm 0→11 và 0→40 trên phiến đá kết; thẻ nguồn "Diodorus" treo sang cảnh lều (câu đó là của Arrian) → cho mờ đi đúng lúc.
9. **Soát hình vòng 3:** có 16 tấm ghép ở `03-macedonian/qa-r3/`, không có file ghi kết quả sửa; theo workflow, vòng này không còn lỗi nặng/vừa, lỗi nhẹ gom vào mục "Chỗ chưa ổn đã biết".
10. **Hoàn thiện (8/10, 21:52–22:00):** ghép đuôi kết 8 s (675,77 → 683,79 s, giải mã 20 s cuối không lỗi); soát mô tả đạt sau 3 chỗ sửa nhẹ (câu "eleven-year conquest", tên chương 00:21, mốc chương 06:02); thay thumbnail nền tạm bằng thumb-A, dựng thêm thumb-B; ghi `upload.md`. Bản trước khi sửa: `03-macedonian/upload-backup/`.
