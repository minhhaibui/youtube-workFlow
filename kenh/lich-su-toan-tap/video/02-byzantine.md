# Video #2 — The Byzantine Empire

> Kênh: *From Crown to Dust* (Lịch sử toàn tập) · Ngách ĐẾ CHẾ · KHUÔN `The ENTIRE History of [X]` · Video #3 trong app (http://127.0.0.1:8765/videos/3)
> Làm: 2026-10-05 bằng workflow `lam-video` (Claude tự duyệt, mỗi cổng có agent độc lập soát — chi tiết ở [kiem-cheo.md](02-byzantine/kiem-cheo.md))
> **Trạng thái: XONG, CHỜ BẠN XEM — `app/data/videos/3/video.mp4` (25:12, 4K).** CHƯA tải lên, CHƯA hẹn giờ (theo lời dặn 5/10: làm xong thì dừng). Lịch dự kiến nếu bạn duyệt: Thứ Bảy 10/10/2026 12:00 ET (23:00 giờ VN). Soát hình 3 vòng: lỗi nặng và vừa đã sửa hết; còn lỗi NHẸ chưa sửa, liệt kê ở dưới để bạn quyết.

## Đóng gói

- **Tiêu đề:** The ENTIRE History of the Byzantine Empire (Full Documentary) — 61 ký tự, đúng khuôn. Không lấy bản 91 ký tự app đề xuất ("…, the Rome That Refused to Die"): bị cắt trên di động, lệch khuôn video 1.
- **Chữ thumbnail:** ROME REFUSED TO DIE (không trùng từ nào với tiêu đề). Dự phòng cho A/B: "ROME FELL IN 1453".
- **Thumbnail:** `app/data/videos/3/thumbnail.jpg` (1280×720) — cận mặt Justinian từ tranh khảm San Vitale, Ravenna (c. 547), chữ vàng 3 dòng. **Không ảnh AI.** Cả 3 concept app sinh đều là tranh AI có tường thành cháy nên bị loại; bản app tạo ra chỉ là nền tạm. **Bản này do agent soát dựng, bạn chưa duyệt.** Khác với concept chốt ở cổng ②: không có bản đồ năm 555 bên trái. Nguồn dựng: `02-byzantine/thumbnails/make_thumb.py`.
- **Khi đăng:** mọi thứ dán sẵn ở [upload.md](02-byzantine/upload.md) — mô tả 4.051 ký tự, 22 chương, 12 tag, 19 dòng Image credits + 1 dòng credit thumbnail (ảnh nền CC BY-SA 4.0 của Username.Ruge), cài đặt tải lên, End Screen bắt đầu 24:52.

## Nội dung

- **Góc kể:** *The Empire That Refused to Die* — La Mã không hết năm 476 mà sống thêm 977 năm; một câu hỏi kéo suốt bài ("Is this the end?"). Ba mô-típ hình: bộ đếm nhảy 5 lần (476, 626, 717–718, 1071, 1204) rồi đứng ở 1453; bản đồ "thở" theo 4 mốc diện tích (565, 775, 1025, 1097); bức tường thành.
- **Hook:** "Here's something you were probably taught in school, and honestly, it's wrong. Rome fell in the year 476. Well, no. It didn't." — rồi tới cậu sultan 21 tuổi mang đại bác tới tường thành. 30 giây đầu không có thương vong.
- **Kịch bản chốt:** [script-final.md](02-byzantine/script-final.md) — 22 đoạn, 3.131 từ (trần 3.150). Kiểm cuối kịch bản: 0 nặng / 0 vừa / 0 nhẹ.
- **Fact:** 86 fact, 3 agent kiểm độc lập (**53 giữ · 33 sửa · 0 bỏ**; 38 mức high, 48 mức medium) → [facts-final.json](02-byzantine/facts-final.json). Research gốc ở `02-byzantine/research/`.
- **Kết:** trả lời câu hỏi đầu bài — không phải vì mạnh nhất, mà vì có kinh đô "đóng lại được như một cánh cửa" và thói quen co về phần giữ được rồi lớn lại. Câu chốt: "What posterity actually took from these people, about a century later, was the name Roman." Sau đó là đoạn 22 mời xem video 3 (Macedonian Empire) + Subscribe.

## Hình + giọng

- **129 cảnh:** 110 vẽ bằng code (HyperFrames, 20 đoạn seg-01…seg-20) + **19 ảnh thật (14,7%)**, 0 ảnh AI. Giấy phép đã đối chiếu Wikimedia Commons: 13 public domain, 2 CC0, 4 CC có ghi tên giấy phép (cảnh 21, 23, 98, 124). Danh sách + nguồn: [photo-map.json](02-byzantine/photo-map.json); bản đã cắt: `02-byzantine/photo-crop/`; kho ảnh: `02-byzantine/photo-pool/`.
- **Giọng:** Gemini TTS, giọng Charon. **Dài 25:04** (app ước 20:34; giọng đọc chậm hơn ước 22% và nghỉ dài).
- **Kiểm bằng Whisper** (2 mô hình, so từng từ): không rò lời chỉ đạo, không lặp, không bỏ câu. Bắt và sửa **3 lỗi đọc sai chữ**: 3:56 "nearly" đọc thành "merely"; 4:11 và 4:25 "Hippodrome" đọc thành "Hippochrome". Đọc lại riêng 3 câu rồi cắt ghép vào, không đọc lại cả bài. Bản lỗi giữ ở `app/data/videos/3/voice-v1-loi.mp3`.
- **Phụ đề:** không in vào hình; `app/data/videos/3/subtitles.srt` (328 câu, mốc thật) để tải lên làm CC. Đã sửa 4 mốc trễ 0,36–0,67 s sau kiểm cuối.
- **Render:** 4K 3840×2160, 30 fps.

## Chi phí

| Việc | Tiền | Ghi chú |
|---|---|---|
| Gemini TTS | **11.281 đ** (app ghi, `voice.vnd`) + 3 câu đọc lại, mỗi câu 2–3 bản (không ghi trong app) | 48.133 token |
| Ảnh | 0 đ | không dùng ảnh Gemini |
| Claude dựng hình (ô ⑨) | quota Max | 20 đoạn · 269,6 phút Opus cộng dồn (8 luồng) · 987 lượt · ≈ $57,3 nếu tính giá API |
| Claude research + agent kiểm chéo/sửa/soát hình 3 vòng | quota Max | không đo riêng |

## Việc bạn cần kiểm

1. **Hook (đoạn 1) và kết (đoạn 21–22):** đọc `script-final.md`. Hook có ý mới thêm ở vòng sửa (sultan 21 tuổi + đại bác). Đoạn 22 là lời mời đăng ký — video 1 không có đoạn này.
2. **3 câu quan điểm cá nhân còn giữ:** đoạn 7 "Here's my take: that's a state getting bigger and emptier at the same time." · đoạn 11 "And here's what I think most people miss." · đoạn 21 "I'd add that 1204 came first, and left fewer than five thousand Greeks behind that wall."
3. **Nghe 3:50–4:35** — 3 chỗ cắt ghép giọng ở **3:56, 4:11, 4:25**. Chưa ai nghe bằng tai; Whisper nghe đúng chữ nhưng không đánh giá được độ liền giọng.
4. **Nghe 7:51–7:54** (lặng 3,4 s) và các quãng nghỉ 2,3–3,0 s ở 7:17–7:30, 23:50–24:32 — là nghỉ của TTS, để nguyên. Nếu thấy hụt thì cắt bớt.
5. **Thumbnail:** bạn chưa duyệt bản này (xem mục Đóng gói).
6. **Đuôi và End Screen (24:52–25:12):** nền tối có "NEXT — The Macedonian Empire / Alexander the Great", dải giữa để trống cho thẻ Video + nút Subscribe.
7. **Chỗ nghi ngờ về nội dung:**
   - Yarmouk 636 nêu tên đối phương là quân Arab — feedback v1 từng cấm vì bảng fact không ghi; vòng audit thêm lại, đã kiểm Wikipedia.
   - Câu "everything was decided by the cannon" chỉ có nguồn thứ cấp, lời đọc đã rào "is quoted as".
   - 48/86 fact ở mức medium (một nguồn hoặc số ước tính); kịch bản giữ các chữ rào.
   - Vương miện Theodora năm 843: đã đổi sang vòng thấp không chóp; người sửa ghi mũ hoàng hậu thời này có thể có vài chóp nhỏ, chưa mở ảnh tiền xu kiểm.
   - Cảnh Nicaea 958 s có 3 lá cờ đỏ chữ thập vàng trên tường thành — chưa ai xác nhận dáng cờ.
   - Cảnh 13: đầu đồng Capitoline gọi là Constantine I theo cách gọi thông dụng; có học giả cho là Constantius II.
   - Tên riêng Hy Lạp (Psellos, Choniates, Sphrantzes, Manzikert) do TTS tự đọc — cần tai người.

## Chỗ chưa ổn đã biết

Lỗi NHẸ soát hình tìm ra, **chưa sửa**, để bạn quyết. Danh sách tôi nhận được bị cụt ở mục cuối, nên có thể thiếu một vài mục sau 22:40. Mốc tính theo giây video.

**Chữ và số trên hình (đã mở mã kiểm lại: còn nguyên)**
- 84 s (seg 02): bộ đếm lần đầu hiện 5 ô số để trống, trong khi lời nói "there's a counter on screen".
- 330 s (seg 05) và 625 s (seg 09): "3.4 million sq km" thiếu chữ rào "est." (dòng 775 ngay dưới thì có).
- 662 s (seg 09): "c. 726–730" đọc như một khoảng năm; fact là "726 or 730".
- 757 s (seg 10): "A chronicler's study, c. 1095" — năm 1095 là số tự suy, không có trong bảng fact.
- 1103 s (seg 15): huy hiệu "10× more than the debt" — số tự suy (900.000/85.000 = 10,6).
- 1361 s (seg 18): "Day 53 · before dawn" — lời là "after fifty-three days"; đếm thứ tự thì 29/5 là ngày 54.
- 1356 s (seg 18): thẻ "1,000+ years" sát mép phải, rớt dòng lẻ chữ "FOR".
- 1322 s và 1345–1355 s: dòng nguồn dưới bản đồ Buondelmonti và tiểu hoạ Le Tavernier quá nhỏ, nhạt.

**Đúng thời kỳ**
- 18–26 s: mái vòm vàng rực sau tường đất liền (Hagia Sophia mái chì xám, cách tường khoảng 5 km).
- 399–406 s và 720–727 s: tàu có hàng khiên tròn dọc mạn, trông như thuyền Viking; cảnh Crete 961 còn có tháp mái nón đỏ kiểu Tây Âu.
- 466–475 s và 793–803 s: lan can con tiện bầu kiểu Phục Hưng; Antioch có vòm xanh cắm cờ đỏ không rõ là gì.
- 519–526 s: tường thành trước cuộc vây 717 chỉ vẽ một lớp, thiếu tường ngoài và hào (có từ 447).
- 638–652 s: pháo đài thema vẽ như lâu đài Tây Âu, nhà nông mái ngói đỏ dốc.
- 858–866 s: Romanos IV ở Manzikert còn vương miện chóp nhọn; núi nền trông như kim tự tháp.
- 848–858 s: Bari 1071 có khiên và cờ trắng chữ thập đỏ kiểu thập tự quân, sớm 25 năm.
- 938–953 s: nhà thờ Gothic hai tháp nhọn ở Clermont 1095; cửa sổ vòm nhọn trong phòng Anna Komnene.

**Bản đồ**
- 44–58 s: mảng tím đậm phía đông lan sang Lưỡng Hà/Ả Rập (phần Tây đã sửa ở vòng 2).
- 298–303 s: bản đồ 533 tô tím cả hai bờ Biển Đỏ; ở 302 s mép phải lộ một dải của cảnh sau.
- 535–540 s: chữ CONSTANTINOPLE dính mép trên; thành phố tô đỏ cam dễ lẫn với quân địch; nhãn LAND WALLS nằm giữa thành.
- 728–733 s: Cyprus còn màu kem khi thẻ 969 đã hiện (về tay đế quốc năm 965).

**Nhân vật**
- Belisarius 289–322 s: mặt nhẵn → râu ngắn → râu rậm trong 30 giây.
- Mehmed II: 1285 s có ria, kaftan đỏ; 1459–1472 s cạo nhẵn, kaftan xanh. Ở 1274–1283 s lúc làm mờ hiện da nâu sẫm, thẻ năm thoáng hiện "1402 → 1402".
- 873–884 s: Romanos cao gấp đôi kỵ binh bên cạnh.

**Khác**
- Chữ credit in trên hình ở cảnh 21, 52, 98 còn bản cũ (thiếu dấu; cảnh 98 thiếu "brightened by Morn"). Mô tả đã ghi đúng.
- Chương "06:27 The Persians Take Jerusalem" bắt đầu sau câu dẫn "From 602…" 5 giây.
- `voice.duration` trong app ghi 1504,0 (thật 1504,09).
- Lỗi công cụ chưa sửa mã: `ytapp.py photo` cắt credit sau dấu `;`; `align_scenes` trôi mốc khi chữ đọc khác chính tả kịch bản (đã lách bằng cách sửa `voice.srt`).

## Video cuối

- **File đăng:** `app/data/videos/3/video.mp4` — **25:12** (1512,12 s), 3840×2160, 30 fps, H.264 + AAC, **4,85 GB** (4.845.146.694 byte). Đuôi kết 8 s: giữ khung "NEXT — The Macedonian Empire" → mờ dần → 0,8 s đen hẳn, im lặng. Chỉ còn một bản `video.mp4`, không có bản nháp.
- Thumbnail: `app/data/videos/3/thumbnail.jpg` · Phụ đề CC: `app/data/videos/3/subtitles.srt` · Mô tả, chương, tag, cài đặt: `02-byzantine/upload.md`.
- ⚠️ Bấm "Ráp lại" trong app sẽ ghi đè `video.mp4` bằng bản KHÔNG có đuôi kết, và dựng lại mô tả làm mất dòng credit thumbnail. Khi đó chạy lại `tools/video/outro.sh 3 8` và lấy mô tả trong `upload.md`.
- ⚠️ Chạy lại `apply_storyboard.py --apply` sẽ ghi đè các sửa ảnh thật; phải chạy `apply_photo_fixes.py` ngay sau.

### Lịch sử sửa (chi tiết trong `02-byzantine/`)

1. **Cổng ② đóng gói:** đổi tiêu đề về bản thuần khuôn; loại cả 3 concept thumbnail AI.
2. **Cổng ③ fact:** 33/86 fact sửa. Sai thật đáng nhớ: Wolf chỉ *dùng lần đầu* tên "Byzantine" năm 1557; vòm Hagia Sophia 55,6 m là vòm sau 562; Belisarius khoảng 33 tuổi; Nikephoros lấy Crete khi còn là tướng; bỏ số tự tính "536 năm"; quân giữ thành 1453 nói "fewer than five thousand".
3. **Cổng ④ kịch bản:** 25 đề xuất → 24 chỗ sửa (8 vừa, 17 nhẹ), 2.999 → 3.131 từ. Thêm Constantine VIII, nêu đối phương ở Yarmouk, bỏ "about two hundred foreigners", thêm đoạn mời đăng ký, bớt 1 câu quan điểm.
4. **Cổng ⑤ chia cảnh:** 107/129 mô tả hình được sửa (8 nặng, 42 vừa, 57 nhẹ); 6 đề xuất của agent bị chỉnh lại trước khi áp (tuổi Romulus, mũ Humbert, cờ Đế quốc Latin, tuổi Sphrantzes 51, đầu đồng, ngựa St Mark's).
5. **Cổng ⑦ ảnh thật:** 4 vừa đã sửa — bản đồ Buondelmonti cắt cụt 37% → cắt lại; credit Wolf sai tác giả → Theodor de Bry; 2 ảnh CC thiếu chữ "cropped". Bắt lỗi `ytapp.py` làm mất 9 dòng credit, gửi lại đủ 19/19.
6. **Cổng ⑧ giọng:** sửa 3 lỗi đọc sai; làm lại 294 mốc `voice.srt` theo Whisper (mốc ước cũ lệch trung bình 3,3 s); sửa lỗi trôi cảnh tới 2,3 s; sửa 4 mốc phụ đề.
7. **Soát hình vòng 1** (5 agent soát, 3 agent sửa, [qa-r1-fixes.md](02-byzantine/qa-r1-fixes.md)) — sửa 19 lỗi nặng/vừa: Liutprand nằm sấp trên thảm đỏ trông như xác → tư thế quỳ lạy; áo choàng + ủng + vương miện trông như thi thể phủ vải → vẽ lại; cần cẩu giống giá treo cổ → giàn chữ A; cột mốc giống bia mộ; cánh tay "đứt"; lính năm 324 và 622 mặc giáp bản sai 300–500 năm → giáp lưới; kỵ sĩ 1095 → giáp lưới + mũ che mũi; mũ kiểu fez; Theodora trông có râu; thẻ Jerusalem đè lên cảng Alexandria → thêm nhịp bản đồ riêng; nhịp 1182 thiếu hình; bỏ bộ đếm số trung gian ở hợp đồng Venice; thêm chữ rào cho nomisma, "10 : 1", biểu đồ diện tích; nhãn bản đồ "c. 750" → "775".
8. **Soát hình vòng 2** ([qa-r2-fixes.md](02-byzantine/qa-r2-fixes.md)) — sửa 9 chỗ: bản đồ 476 chỉ còn Ý màu tím (thêm Dalmatia của Julius Nepos); bỏ 4 bộ đếm lăn ("60 DAYS", "57 towers", 1.675.000, "122 YEARS"); vương miện Leo III (2 cảnh), Theodora, Michael III → stemma; màn kết trống 11 s → thêm tiêu đề NEXT + dải GREECE–INDIA, vẫn chừa chỗ End Screen.
9. **Soát hình vòng 3:** có 34 tấm ghép ở `02-byzantine/qa-r3/`, không có file ghi kết quả sửa; theo workflow, vòng này không còn lỗi nặng/vừa, lỗi nhẹ gom vào mục "Chỗ chưa ổn đã biết".
10. **Hoàn thiện (5/10, 20:28–20:35):** ghép đuôi kết 8 s (25:04 → 25:12, giải mã 20 s cuối không lỗi); soát mô tả đạt; thay thumbnail nền tạm bằng ảnh thật; sửa 3 dòng credit (Milošević, España, "brightened by Morn"); ghi `upload.md`. Bản trước khi sửa: `02-byzantine/upload-backup/`.
