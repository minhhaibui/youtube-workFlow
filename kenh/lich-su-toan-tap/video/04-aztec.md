# Video #4 — Why the Aztec Empire Fell

> Kênh: *From Crown to Dust* (Lịch sử toàn tập) · Ngách ĐẾ CHẾ · KHUÔN `Why [X] Fell — The ENTIRE History` · Video #5 trong app (http://127.0.0.1:8765/videos/5)
> Làm: 21–23/10/2026 bằng workflow `lam-video` (Claude tự duyệt, mỗi cổng có agent độc lập soát — chi tiết ở [kiem-cheo.md](04-aztec/kiem-cheo.md)). 21/10 tạm dừng vì reset máy ([TAM-DUNG.md](04-aztec/TAM-DUNG.md)), làm tiếp tối 22–23/10.
> **26/10/2026: ĐÃ TẢI LÊN https://youtu.be/yq1wPOZHmBo, Scheduled 26/10 23:00 giờ VN.** Thumbnail C, phụ đề CC, 12 tag, AI = No, End screen từ 10:47 (video Alexander bên trái + Subscribe bên phải), Copyright/Community Guidelines "No issues found". KHÔNG có playlist (kênh chưa tạo playlist nào).
>
> (Cũ) **Trạng thái: XONG, CHỜ BẠN XEM — `app/data/videos/5/video.mp4` (11:01, 4K).** CHƯA tải lên, CHƯA hẹn giờ. Lịch bạn đã hẹn: Thứ Bảy 24/10/2026 12:00 ET (23:00 giờ VN). Soát hình 3 vòng: lỗi nặng và vừa đã sửa hết; còn vài lỗi NHẸ, liệt kê ở dưới. **Hai thumbnail do agent vẽ, bạn chưa duyệt.**

## Đóng gói

- **Tiêu đề:** Why the Aztec Empire Fell — The ENTIRE History — 46 ký tự, câu hỏi sụp đổ nằm ngay đầu, không có "(Full Documentary)". Cả 5 tiêu đề app đề xuất bị loại (khuôn cũ).
- **Tiêu đề phụ (A/B sau):** "Why the Aztec Empire Fell in Just 2 Years" — ⚠ thực tế ~2,5 năm (Cortés rời Cuba 2/1519 → thành thất thủ 13/8/1521). Gợi ý đổi "in Under 3 Years".
- **Thumbnail A (đang nằm trong app):** cảnh Tenochtitlan 1521 + chữ **WHY DID IT FALL?** — vẽ bằng code, không ảnh AI. File trong `04-aztec/thumbnails/`.
- **Thumbnail C (26/10, kiểu nhân vật cận mặt):** chiến binh Mexica hoảng hốt + Cortés cười khẩy + đám đồng minh bản địa, chữ **THEY TURNED ON US!** — vẽ bằng code (`thumbnails/make_thumb_C.py`). **User chốt 26/10: C là thumbnail chính, không A/B test** (đã chép vào `app/data/videos/5/thumbnail.jpg`; bản A cũ ở `thumbnail-A-old.jpg`).
- **Thumbnail B:** chữ "AZTECS 1428 1521" — vẽ bằng code. Bản này KHÔNG có câu hỏi sụp đổ (chỉ tên + năm).
- Cả 3 concept thumbnail của app là tranh AI (một cái có trời đỏ máu, lính cầm kiếm) → loại. Bản app cũ giữ ở `app/data/videos/5/thumbnail-app-old.jpg`.
- **Khi đăng:** dán mọi thứ từ [upload.md](04-aztec/upload.md) — mô tả 2.701 ký tự, chương, 12 tag, credit 10 ảnh thật, cài đặt, End Screen từ 10:47. **Đừng lấy mô tả trong app** (`metadata.txt` chưa sửa).

## Nội dung

- **Góc kể:** *An Empire Built on Tribute — and Everyone Who Paid It Hated Them.* Điệp khúc "Everyone paid. And everyone remembered." Có rào "many who paid it", và nói rõ đậu mùa + người Tây Ban Nha cũng là nguyên nhân.
- **Mở đầu (cold open, 37 từ, câu hỏi xong trước giây 15):** "A cannon boomed over Tenochtitlan. A crier shouted a shopping list. Tortillas. Eggs. Fodder for the horses. Moctezuma sat captive in his father's old palace. So how did an empire of millions fall to a few hundred Spaniards?"
- **Soát 30 giây đầu:** xem `hook-30s.md` — kết quả: (chưa có file lúc viết note)
- **Kết:** trả lời lại câu hỏi mở đầu — "They didn't, not on their own. Smallpox tore through the city, and the people who'd paid the tribute, or refused it, came to collect." Rồi câu chốt "Here's where I land…", quay lại hình người rao đồ ăn. Sau đó đoạn mời xem video kế ("another empire that looked unbeatable") + Subscribe.
- **Kịch bản chốt:** [script-final.md](04-aztec/script-final.md) — **25 đoạn, ~1.797 từ** (mục tiêu ~1.705, dư ~5%), khoảng 12 mốc năm. 3 câu quan điểm cá nhân ("key move", "won't oversell", "where I land"). Kiểm cuối kịch bản: 0 nặng / 0 vừa / 1 nhẹ (đã sửa).
- **Fact:** 91 fact, 3 agent kiểm độc lập (**67 giữ · 24 sửa · 0 bỏ**; 3 fact độ tin thấp) → [facts-final.json](04-aztec/facts-final.json). Research gốc ở `04-aztec/research/`.

## Hình + giọng

- **76 cảnh:** 66 vẽ bằng code (HyperFrames) + **10 ảnh thật (13,2%)**, 0 ảnh AI. Giấy phép: 8 public domain, 1 CC0, 1 CC BY-SA 4.0, đã đối chiếu Wikimedia Commons ([audit-photos.json](04-aztec/audit-photos.json)). Danh sách: [photo-map.json](04-aztec/photo-map.json); bản đã cắt: `04-aztec/photo-crop/`. Bỏ ảnh đậu mùa của Florentine Codex (người đầy nốt, nằm như xác) → cảnh 52 vẽ bằng code.
- **Giọng:** Gemini TTS, giọng Charon, **dài 10:53** (653,16 s). Trước khi đọc cả bài đã thử nhịp nhanh trên 2 đoạn đầu: ~147 từ/phút ([pace-test.md](04-aztec/pace-test.md)). Không tăng tốc bằng máy.
- **Kiểm bằng Whisper** (2 mô hình): không rò lời chỉ đạo, không lặp, không bỏ câu. **Không có lỗi đọc thật → không sửa giọng, không đọc lại câu nào.** 4 chỗ nghi đều đọc đúng khi nghe bằng mô hình lớn.
- **Phụ đề:** không in vào hình. `app/data/videos/5/captions.srt` (205 câu, mốc theo Whisper, lệch lớn nhất 0,54 s) để tải lên làm CC.
- **Render:** 4K 3840×2160.

## Chi phí

| Việc | Tiền | Ghi chú |
|---|---|---|
| Gemini TTS | **4.899 đ** (app ghi, `voice.vnd`) + khoảng 190 đ thử tốc độ đọc (643 token, tôi tự tính theo giá cùng lượt) | 16.329 token audio |
| Ảnh | 0 đ | không dùng ảnh Gemini |
| Claude dựng hình, research, kiểm chéo, soát hình 3 vòng | quota Max | không đo riêng |

## Việc bạn cần kiểm

1. **Xem video cuối** `app/data/videos/5/video.mp4` (11:01).
2. **Thumbnail:** chọn A hay B (hoặc cả hai cho A/B). Bản B không có câu hỏi sụp đổ.
3. **Tiêu đề phụ** "in Just 2 Years" → đổi thành "in Under 3 Years" cho đúng?
4. **Chương cuối "Next Time":** lời đọc hứa "another empire" nhưng video 5 chưa chốt. Nếu video 5 không hợp thì đổi tên chương thành "Final Thoughts".
5. **Nghe 6:42 "Mexica nobles"** — cả 2 mô hình Whisper chép "Mexican nobles". Có thể chỉ do dính âm; cần tai người.
6. **Tên riêng Nahuatl** (Itzcoatl, Huexotzinco, Azcapotzalco, Tlaxcala, Cuauhtémoc, Coyolxauhqui…) do TTS tự đọc — cần tai người.
7. Bảng fact vẫn ghi Cuauhtémoc là "nephew"; lời đọc nói "young cousin and son-in-law" (đã kiểm là đúng). Không ảnh hưởng video.

## Chỗ chưa ổn đã biết

Lỗi NHẸ còn lại (mốc tính theo giây video):
- 389 s: sợi tóc bạc sau tai Moctezuma + dải mũ miện, khi phóng to hơi gợi tai nghe. Cỡ xem thường thì không thấy.
- 562–568 s: thẻ địa danh "Mexico City, c. 1531" che ngọn lửa cây nến bên trái.
- 275 s: vua Texcoco hơi mỉm cười (hợp cảnh nhận lễ).
- 58–62 s: tóc bạc vua Tezozomoc ôm mặt trông như mũ trùm.
- ~180 s: số 400 hiện sau chữ "towns" khoảng 1,2 s.
- Ảnh thật: cảnh 38 chỉ 1240×698 (Commons chỉ có bản này) → 4K hơi mờ; cảnh 70 nạp bản 853 px (Commons có bản 1920 px); cảnh 6 còn glyph giá sọ nhỏ trong codex (không phóng to).
- Mô tả trong app (`metadata.txt`) chưa sửa — dùng `upload.md`.

## Video cuối

- **File đăng:** `app/data/videos/5/video.mp4` — **11:01** (661,2 s = 653,2 s nội dung + 8 s đuôi), 3840×2160, **2,6 GB**. Có đuôi kết 8 s (`outro.sh`) và lớp giấy ĐỨNG YÊN (`look.sh`). Chỉ còn một bản, không bản nháp.
- Thumbnail: `app/data/videos/5/thumbnail.jpg` (= thumb-C, chốt 26/10) · Phụ đề CC: `app/data/videos/5/captions.srt` · Mô tả, chương, tag, cài đặt: `04-aztec/upload.md`.
- ⚠️ **KHÔNG bấm "Ráp lại" trong app** — sẽ mất đuôi kết + lớp giấy.
- Cách render tay (nếu cần làm lại): trong `app/data/videos/5/hf` chạy `npx hyperframes@0.8.75 render --quality delivery --resolution 4k`, phải dùng Node 22 (`PATH=$HOME/.nvm/versions/node/v22.23.4/bin:$PATH`; Node 20 mặc định báo lỗi). Mất ~21 phút. Sau đó chạy `outro.sh` rồi `look.sh`.

### Lịch sử sửa (chi tiết trong `04-aztec/`)

1. **Cổng ② đóng gói:** bỏ cả 5 tiêu đề app; chữ thumbnail app "WHY IT FELL SO FAST" đọc như lời khẳng định → đổi thành câu hỏi; loại cả 3 concept thumbnail AI.
2. **Cổng ③ fact:** 24/91 fact sửa. Ví dụ: Templo Mayor dựng lại 6 lần (7 lớp), không phải 7 lần; bỏ câu trích "vegetable basket" không nguồn; con số 90% là của Pollard; Malintzin năm 1519 khoảng 14–19 tuổi; bỏ số quân đồng minh lấy từ bình luận độc giả.
3. **Cổng ④ kịch bản:** 17 chỗ sửa (2 nặng, 8 vừa, 7 nhẹ). Cold open viết gọn để câu hỏi lọt trong 15 giây; Cuauhtémoc "nephew" → "young cousin and son-in-law"; Tlaxcala sau 1521 không phải "miễn cống"; câu quan điểm cá nhân 7 → 3; thêm đoạn mời đăng ký.
4. **Cổng ⑤ chia cảnh:** áp 40/40 sửa mô tả hình (4 nặng, 9 vừa, 27 nhẹ). Cảnh chết chóc đổi thành biểu tượng (khiên rỗng, trống đổ, bát cháo chưa động). Đúng thời kỳ: mũ lính kiểu 1519, đại bàng không ngậm rắn, chiếu cói thay bàn gỗ.
5. **Cổng ⑦ ảnh thật:** 10/10 đạt (0 nặng, 1 vừa, 6 nhẹ). Cắt dải chiến binh khỏi Codex Mendoza, cắt nhãn bảo tàng. Bắt lỗi `ytapp.py photo` cắt cụt credit sau dấu `;`.
6. **Cổng ⑧ giọng:** không lỗi đọc; làm lại 181 mốc `voice.srt` theo Whisper (mốc ước của app lệch tới 5,27 s).
7. **Soát hình vòng 1** ([qa-r1-fixes.md](04-aztec/qa-r1-fixes.md)): ví dụ người bệnh đậu mùa trông như xác liệm → vẽ lại người còn sống; tỉ lệ tượng 21:1 không có trong fact → 50:1; lều trông như tipi → nhà mái bằng Texcoco; bỏ các bộ đếm chạy hiện số trung gian; sửa credit bị cụt.
8. **Soát hình vòng 2** ([qa-r2-fixes.md](04-aztec/qa-r2-fixes.md)): áo người Tây Ban Nha 1541 bỏ cổ ruff; mặt tư tế lễ đăng quang 1502; vẽ lại hoàng tử Texcoco. Còn mở: thẻ "MEANWHILE · Huexotzinco breaks away" ở 286 s khớp lời nhưng đè cận cảnh hoàng tử.
9. **Tạm dừng 21/10** (reset máy): bản render sau vòng 2 bị dừng giữa chừng. Tối 22/10 render lại 4K bằng tay (Node 22, ~21 phút).
10. **Soát hình vòng 3:** 3 agent độc lập xem toàn video → 0 nặng, 2 vừa (râu 3 quan toà ở 563 s trông như miệng cười; thẻ Huexotzinco đè hoàng tử), ~13 nhẹ. 2 agent sửa 15 lỗi ([qa-r3-fixes.md](04-aztec/qa-r3-fixes.md)) — thẻ Huexotzinco thay bằng bản đồ phác Huexotzinco tách khỏi liên minh (283,7–288,2 s). Render lại, agent độc lập kiểm **15/15 đạt** ([qa-r3-verify.md](04-aztec/qa-r3-verify.md)).
11. **Hoàn thiện (22–23/10):** ghép đuôi kết 8 s + lớp giấy đứng yên; soát mô tả (3 chỗ sửa nhẹ) và vẽ thumb-A, thumb-B; ghi `upload.md`.

## Cập nhật 23/10 ~01:30 — làm động 19 giây đầu
Soát 30 giây đầu đạt (hook-30s.md) nhưng cảnh đầu đứng một bố cục 11 s. Đã sửa seg-01 (hook-fixes.md, bản cũ ở 04-aztec/hook-backup/): pháo chớp lửa + khói rõ ở 0,4–2,3 s (có 1 chớp sáng nhẹ toàn khung ~0,5 s, KHÔNG rung); tortilla / trứng / cỏ hiện lần lượt đúng lúc đọc tên (6,5 / 7,8 / 9,0 s); camera đẩy chậm vào người rao và vào Moctezuma. Đã render lại + đuôi + lớp giấy; kiểm khung trên bản cuối đạt. Video cuối vẫn 11:01, 4K, bản duy nhất.
