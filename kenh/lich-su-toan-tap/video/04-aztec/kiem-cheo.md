# Nhật ký kiểm chéo

## Cổng ② Tiêu đề + thumbnail

**21/10/2026 ~10:00 — ĐÃ CHỐT** (người soát đóng gói độc lập, đọc `packaging-app.json` + `research/part1-3.md` + `plan.md`).

### Tiêu đề — chốt: `Why the Aztec Empire Fell — The ENTIRE History`
- 45 ký tự; câu hỏi sụp đổ + chủ thể ("Why the Aztec Empire Fell") nằm trong 25 ký tự đầu. Không "(Full Documentary)".
- Bỏ CẢ 5 tiêu đề app đề xuất: cả 5 dùng khuôn cũ "The ENTIRE History of… (Full Documentary)", sai khuôn đã chốt 6/10. Gợi ý số 3 của app ("…and Why It Fell So Fast") có ý đúng nhưng câu hỏi nằm sau ký tự 45 → không đạt.
- Không đổi động từ: "Fell" đúng sử (thành thất thủ 13/8/1521, part3) và trùng cụm người Mỹ hay tìm ("fall of the Aztec Empire"). "Aztec Empire" giữ nguyên, không đổi sang "Mexica" (tên lạ với khán giả Mỹ; kịch bản giải thích 1 lần). Không có lý do mạnh để đổi → không cần thử A/B tiêu đề.

### Chữ thumbnail — chốt: `WHY DID IT FALL` (trắng) + `SO FAST?` (vàng), viền đen
- Sửa chữ app "WHY IT FELL SO FAST" → không phải câu hỏi, đọc như lời khẳng định → đổi thành câu hỏi 5 từ. "So fast" là độ lớn (tốc độ sụp), không lộ đáp án (không nhắc Cortés/đậu mùa/đồng minh).
- Không thêm con số: thumb-L video 1 chỉ có câu hỏi + năm vàng; các số ứng viên đều yếu ở thumbnail — "93 years" bị part2 #7 ghi DISPUTED (dùng "less than a century"), "200,000" là khoảng tranh cãi, "about 400 towns" chỉ [medium]. Không nhắc tên đế chế.

### Concept thumbnail — chọn số app: **2** (gần nhất), nhưng THAY toàn bộ bằng kiểu thumb-L bản đồ
- Cả 3 concept app là tranh AI ("cinematic digital painting") → vi phạm luật 3 (không ảnh AI). Concept 3 còn "blood-red sky", conquistador cầm kiếm, tháp đổ → vi phạm luật 2 (an toàn quảng cáo). Concept 1 vẽ mặt Moctezuma bàng hoàng — không có chân dung thật, dễ sai ngoại hình/tuổi. Concept 2 (chia trước/sau: thành rực rỡ → tàn tích) là ý tiến trình thời gian gần nhất với 3 khung bản đồ → lấy số 2.
- Làm bằng `make_map_thumbs.py` (thumb_c, bản L/K: `title="WHY DID IT FALL "`, `hi="SO FAST?"`), nền sáng, lãnh thổ đỏ viền đen, năm VÀNG lớn dưới khung.
- Năm phải là năm của tệp `aourednik/historical-basemaps` (đã kiểm danh sách tệp trên GitHub 21/10: có 1400, 1492, 1500, 1530; KHÔNG có 1428/1519/1521):
  | Khung | Tệp | Polygon (`NAME`) | Ghi chú đã đo |
  |---|---|---|---|
  | 1 — lớn mạnh | `world_1492.geojson` | `Mexihcah (Triple Alliance)` | diện tích ~17 độ²; chứa Tenochtitlan, Veracruz, Oaxaca |
  | 2 — đỉnh cao | `world_1500.geojson` | `Aztec Empire` | ~29,5 độ² (lớn gần gấp đôi khung 1); chạm biển Thái Bình Dương (Colima) |
  | 3 — sau sụp đổ | `world_1530.geojson` | `Viceroyalty of New Spain` + các tộc phía bắc | không còn đỏ: tô New Spain 1 màu khác (vd vàng đất) + các tộc còn độc lập nhiều màu nhạt; có thể vẽ viền đứt nét của polygon 1500 để thấy "phần đã mất" |
  → Năm in: **1492 · 1500 · 1530**. KHÔNG in 1428/1519/1521 (không có tệp biên giới khớp). 1400 không dùng được (tệp 1400 chưa có Aztec, chỉ Mixtec/Zapotec/Maya).
- BẮT BUỘC sửa dữ liệu khi vẽ (luật 1 — đúng thời kỳ): cả polygon 1492 và 1500 đều CHỨA Tlaxcala (kiểm point-in-polygon tại −98,24/19,32 = True) — sai sử: Tlaxcala chưa bao giờ bị chinh phục (part2 #25, part3). Phải khoét Tlaxcala thành ô không đỏ (dùng chính polygon/khoanh `Nahua (… Tlaxcala…)` hoặc khoanh tay có nguồn bản đồ Aztec 1519) ở khung 1 và 2. Purépecha (Pátzcuaro) nằm ngoài cả hai polygon → đúng.
- Polygon 1500 còn thô (thiếu Oaxaca/Soconusco mà 1492 lại có) — chấp nhận vì là dữ liệu nguồn, không tự vẽ thêm biên giới không nguồn; ở cỡ thumbnail không thấy rõ.
- Khung xem: cắt vùng Mexico trung tâm ~(−108…−88, 13…24); polygon New Spain 1530 trải tới −61 (vùng Caribe) → phải cắt khung, không để co bản đồ.
- Không người, không thương vong, không ảnh AI; ghi nguồn biên giới: aourednik/historical-basemaps (GPL-3.0 dữ liệu — ghi nguồn trong mô tả video như video 1).

### Việc cho bước dựng thumbnail
1. Copy script mẫu sang `04-aztec/thumbnails/`, đổi YEARS = (1492, 1500, 1530), EMPIRE_NAMES như bảng trên, view vùng Mexico, khoét Tlaxcala.
2. Render rồi soát: năm dưới khung khớp tệp; Tlaxcala không đỏ; chữ đọc được ở cỡ 320×180.

---
*Lần chạy trước 21/10/2026 09:41: dừng vì chưa có `packaging-app.json`/bảng fact — nay đã có, mục trên thay thế.*

## Cổng ③ Research

**21/10/2026 — ĐÃ DUYỆT** (gộp `factcheck-out-1..3.json` với `facts-app.json` theo id → `facts-final.json`, POST `a=research` lên video 5; app chuyển sang bước 4 viết kịch bản).

- Đủ id 0–90 (91 fact, không trùng/thiếu). **Giữ 67 · Sửa 24 · Bỏ 0** → 91 fact vào app (3 fact confidence low).
- Sửa quan trọng:
  - #9 Itzcoatl: tuổi khi lên ngôi 45–48; mẹ "nô lệ" phải rào (Wikipedia chỉ nói "Tepanec woman").
  - #12 bỏ câu trích "vegetable basket" (không nguồn nào có).
  - #15 hồ Texcoco "saline" (không phải brackish). #17 đê: chỉ nói "three main causeways", độ dài nói "miles" (Cortés 2 league vs Wikipedia 4.8 km).
  - #18 Templo Mayor: "dựng lại 6 lần = 7 lớp đền" (không phải 7 lần); bỏ so sánh 18–20 tầng (nguồn lệch 27–60 m).
  - #26 "One study found 80% of provincial tribute was cloth" — thêm "one study", là vải, không riêng "áo choàng". #28 glyph số trong codex: vẽ như codex, không gọi tên glyph 400.
  - #34 con số 90% là của Pollard 1993 (không phải Smith); năm 1476/1479 lệch → không nói năm.
  - #38 Huexotzinco bỏ liên minh: không nói năm (1515/1516 lệch).
  - #43 thay "thư Cortés không nhắc" bằng trích Townsend đã kiểm (không có chuyện thần Quetzalcoatl trong thư).
  - #44 Malintzin sinh ~1500–1505 → năm 1519 khoảng 14–19 tuổi, vẽ tuổi cuối thiếu niên (không phải 19–20).
  - #50 bỏ số quân đồng minh (lấy từ bình luận độc giả); tránh "fewer than four hundred". #52 chương LXXXVII, cảnh nhìn thành ngày 7/11 (trước khi vào).
  - #56 Moctezuma: dùng mô tả của Díaz ("black" hair). #65 tỉ lệ McCaa 1/10–1/2. #66 "in his forties", #67 "in his twenties".
  - #70 kênh đào: "over a mile", 8,000 nhân công (Prescott), ước lượng khác nhau. #74 ~930 người TBN, Restall 50:1.
  - #83 Xochimilco GIAHS 2017 (không phải 2018) → kịch bản chỉ nói "still farmed today". #86 chỉ dùng chi tiết khói copal. #88 dân số 5–15 triệu (bỏ 7–17 triệu, ngoài phạm vi). #89 200×200 m chỉ 1 nguồn → rào "is said to" hoặc bỏ.
- **Góc đã chọn: A — "An Empire Built on Tribute — and Everyone Who Paid It Hated Them"** (điệp khúc "Everyone paid. And everyone remembered."; rào "many who paid it"; nêu rõ đậu mùa + Tây Ban Nha cũng là nhân tố). Lý do: có xương sống cảm xúc xuyên suốt trả lời thẳng "tại sao sụp đổ", fact đỡ được (Tepanec, Codex Mendoza, không đồn trú, Totonac, Tlaxcala, Texcoco đổi phe). Góc B "The City on the Lake" dùng làm lớp hình nền; góc "Ninety-Three Years" không dùng (93 năm bị ghi DISPUTED).

## Cổng ④ Kịch bản — vòng 1

**21/10/2026** — áp `audit-facts-r1.json` (7) + `audit-story-r1.json` (10) vào `script-work.md` bằng code (mỗi `old` khớp đúng 1 lần, không có sửa chồng nhau). Bản trước lưu ở `script-r1-before.md`.

- **17 chỗ sửa, áp 17, bỏ 0.** Theo mức: nặng 2 · vừa 8 · nhẹ 7 (fact: 1 nặng/2 vừa/4 nhẹ; mạch truyện: 1 nặng/6 vừa/2 nhẹ).
- Độ dài: 1.766 → ~1.800 từ (mục tiêu ~1.705; còn 25 đoạn, giữ phân đoạn).
- Sửa quan trọng:
  - **Cold open (nặng):** câu hỏi sụp đổ cũ rơi vào giây ~16–24 → viết gọn lại 41 từ (đại bác, người rao danh sách đồ ăn, Moctezuma bị giữ trong cung điện của cha), câu hỏi "how did an empire of millions fall to a few hundred Spaniards?" kết thúc ≈ giây 15; bỏ "400 towns" ở đây (đã có ở đoạn sổ cống nạp).
  - **Cuauhtémoc (nặng):** "Moctezuma's nephew" → "young cousin and son-in-law" (con Ahuitzotl, chú của Moctezuma; vợ là Tecuichpo). ⚠ `facts-final.json` vẫn ghi "nephew" — cần sửa bảng fact (ngoài phạm vi bước này).
  - Tlaxcala sau 1521: bỏ "exempted from tribute" (vẫn nộp ngô cho vua TBN) → "special privileges… spared the Spanish forced-labor grants". ⚠ bảng fact cũng cần hạ mức.
  - Townsend: "nobody thought" → "almost certainly didn't think", trích nguyên văn "absolutely no evidence".
  - Trình tự 1520: Toxcatl xảy ra khi Cortés mới đi đối phó Narváez, chưa đánh thắng → "away dealing with".
  - Huexotzinco "broke off its alliance" (không phải chư hầu); "one of the first doors" (bớt nói quá); Mexico City lún "partly because" (chủ yếu do hút nước ngầm).
  - Kết bài: thêm câu hỏi lặp + đáp án gọn (đậu mùa + người nộp/không chịu nộp cống quay lại "came to collect") trước "Here's where I land"; thêm đoạn mời subscribe riêng sau câu chốt (như video 2–3, không nêu tên đế chế sau).
  - Câu quan điểm cá nhân 7 → 3 (giữ "key move", "won't oversell", "where I land"); bỏ tên Hassig, Restall (chỉ giữ Townsend); giải nghĩa "Tepanecs" = "their overlords".

## Cổng ④ Kịch bản — kiểm CUỐI vòng 1 (người kiểm độc lập)

**21/10/2026 — DUYỆT ĐƯỢC** (0 nặng · 0 vừa · 1 nhẹ đã tự áp; `audit-final-r1.json`).

- Kiểm web các ý mới so với `script-r1-before.md`:
  - Cuauhtémoc "Moctezuma's young cousin and son-in-law" — ĐÚNG (Wikipedia: con Ahuitzotl, "a cousin of the late emperor Moctezuma II", vợ là con gái Moctezuma). Britannica/bảng fact ghi "nephew" → bảng fact vẫn cần sửa (ngoài phạm vi).
  - Townsend "absolutely no evidence" — khớp nguyên văn trang tin Rutgers.
  - Tlaxcala "spared the Spanish forced-labor grants" — đúng (không bị chia encomienda, thành vùng thuộc Vương miện; quyền lợi bị vi phạm dần về sau).
  - Mexico City lún "partly because… drained lake bed" — đúng (nén lớp sét đáy hồ cũ + hút nước ngầm).
  - "away dealing with" Narváez, "broke off its alliance", "their overlords", "one of the first doors" — khớp bảng fact, không nói quá.
- Đọc lại toàn bài: số/tên/ngày đều có trong `facts-final.json` (Tochtepec 16.000 bóng/200 tải cacao/1.600 áo mỗi 6 tháng; Díaz "fairy castles", "excessive joy", 30 thị trấn; Florentine "sixty days"; 1,6 triệu người nói Nahuatl; "barely 90 years" được bảng fact cho phép). Không máu me; truyền thuyết có rào; ~12 mốc năm.
- Đoạn mời đăng ký: có, đoạn cuối riêng sau câu chốt, 22 từ, nhắc video sau trước, subscribe sau, không nêu tên, không like/chuông — đạt. Không có chi tiết cụ thể về video sau nên không cần kiểm thêm.
- Sửa nhẹ (đã áp): cold open 40 → 37 từ ("A crier shouted a shopping list.") để câu hỏi sụp đổ xong trước giây 15 (~14,8 s ở 150 từ/phút).
- Độ dài: ~1.797 từ (mục tiêu ~1.705, chấp nhận).

## Cổng ⑤ Chia cảnh

**21/10/2026** — app video 5, 76 cảnh. Thẩm `audit-storyboard.json` (40 sửa: nặng 4 · vừa 9 · nhẹ 27) với `facts-final.json`, áp bằng `ytapp.py act 5 a=edit` (chỉ `visual`, lời giữ nguyên — đã so 76/76 câu lời trước/sau, khớp).

- **Áp 40/40, bỏ 0** — không sửa nào sai sử. Mọi số trên hình đều có trong bảng fact: "millions" / "a few hundred" (#2), ~2.000 ft cao hơn Denver (#6), 1428 (#14), "maybe 200,000? historians still argue" + "tens of thousands a day" (#21), Tochtepec 16.000 bóng / 200 tải cacao mỗi năm, 1.600 áo mỗi 6 tháng (#24), 11 tàu · ~500 người · 16 ngựa (#36), ~30 thị trấn + trích Díaz (#41), 8/11/1519 + đường đắp "8 paces" (#44), 30/6/1520 + cầu mang theo (#48), thỏi vàng 1981 (#49), "a full sixty days" (#52), 13 tàu (#57), 8.000+/ngày · 50 ngày "Cortés's numbers" (#58), 13/8/1521 (#62), 21/2/1978 (#67), 90 vs 250 năm (#68), 1,6 triệu người nói Nahuatl (#70).
- Sửa nặng đã áp (an toàn quảng cáo): #31 bỏ xác + cung thủ bắn quân chạy → bản đồ mũi tên vỡ, khiên rỗng mờ dần; #47 Toxcatl (bảng fact: "no images") → sân đền vắng, trống nằm đổ, bản đồ cung điện bị vây; #49 bỏ lính rơi xuống hồ → thuyền độc mộc vây + vàng chìm; #52 bỏ người "đầy mụn, nằm bất động" → người nằm chiếu dưới chăn, quay mặt đi, bát cháo chưa động.
- Sửa đúng thời kỳ: mũ morion có mào (dáng sau 1519 vài chục năm) → mũ cabasset/sallet vành nhỏ (#2, #37, #39, #46); đại bàng KHÔNG có rắn, mổ quả xương rồng (#6, theo Crónica Mexicayotl); cờ vải châu Âu → cờ lông vũ đeo lưng (#8); bàn gỗ kiểu châu Âu → chiếu cói (#30); không đặt Moctezuma ở Texcoco (#33); 3 đường đắp đúng hướng B/N/T (#20); ảnh Xochimilco hiện đại chuyển khỏi cảnh 1400s (#19) sang cảnh "today" (#70); người rao ở #75 đặt lại đúng tháng 11/1519 (không phải sau vây thành), vọng cảnh #1.
- Chỉnh thêm khi áp (không đổi nội dung sử): sửa câu bị chèn hỏng "in Spanish soldiers of 1519 wear…" ở #2/#37/#39/#46 cho mạch lạc; #39 Díaz "about 25" → "in his twenties" (năm sinh Díaz không có trong bảng fact); #33 Cacamatzin "early 20s" → "a young man" (tuổi không có trong bảng fact); #2 bỏ câu "nếu chèn chân dung thời thuộc địa" (cảnh này là code).
- Ghi chú #54 (Cuauhtémoc "cousin" vs bảng fact "nephew"): lời "cousin" đúng (đã kiểm ở cổng ④); bảng fact vẫn cần sửa — ngoài phạm vi.
- Duyệt ⑤ (`storyboard_ok`) → app sang ⑥ gate; engine = hyperframes; cast rỗng (không có cảnh ảnh AI). Đặt loại cảnh: **10 photo** (6, 20, 24, 32, 38, 43, 57, 66, 67, 70) · **66 code** · **0 image**. Duyệt ⑥ (`cast_ok`) → app ở ⑦ gate.

## Ghép ảnh thật

- **Bỏ ảnh cảnh 52** (`florentine-codex-smallpox-1577.jpg` trong photo-map): tranh vẽ người đầy nốt đậu, nằm như xác — trái bảng fact ("NO sores, NO bodies") và luật an toàn quảng cáo; audit cũng ghi "Do NOT use". Cảnh 52 để **code** theo mô tả đã sửa.
- Cắt bằng PIL trước khi nạp (bản cắt ở `photo-crop/`, gốc giữ nguyên ở `photo-pool/`):
  - #6 Codex Mendoza fol. 2r: giữ ô vuông giữa (đại bàng–xương rồng); cắt bỏ dải dưới (chiến binh cầm vũ khí, đền cháy — theo bảng fact), chữ ghi chú "A. Thevet cosmographe" ở đầu trang và viền lịch năm. ⚠ trong ô vẫn còn glyph giá sọ (tzompantli) nhỏ cạnh xương rồng — glyph codex cách điệu, cảnh ở ~giây 35+ (ngoài 30 giây đầu); soát hình nên xem lại.
  - #20 Bản đồ Nuremberg 1524: cắt bỏ trang trái (vịnh Mexico + chữ Latin) và nếp gáy sách, giữ thành phố + 3 đường đắp. Lưu ý: nhà kiểu châu Âu là quy ước của thợ khắc, đã ghi "European woodcut, 1524" ở mô tả cảnh.
  - #32 Codex Durán lễ đăng quang: cắt viền đen ngoài + dòng chữ thủ bản ở mép dưới.
  - #67 Đá Coyolxauhqui: cắt biển nhãn bảo tàng màu đỏ ở mép trên và phần nền tối thừa. Phù điêu nữ thần bị chặt (cách điệu, không máu) — chỉ ở đoạn "today", không thumbnail/30 giây đầu.
  - #24, #38, #43, #57, #66, #70: không có nhãn lưu trữ/viền xước → nạp nguyên.
- Nạp 10/10 bằng `ytapp.py photo 5 <n>` (file `app/data/videos/5/photo-0NN.jpg`), credit theo `photo-map.json`. **Lỗi bắt được:** credit #43 có dấu `;` bị curl `-F` cắt cụt ("…16th-c. original, lost") → nạp lại với credit không có `;`: "Tlaxcalan painters, Lienzo de Tlaxcala – Cortés and Malintzin receive Tlaxcalan lords (16th-c. original, lost — later copy). Wikimedia Commons / Public domain". Bài học: credit đưa qua `ytapp.py photo` không được chứa `;`.
- Đã kiểm lại dump: 10 cảnh photo đều có `photo_credit` đủ; lưu `scenes-final.json`.

## Cổng ⑦ Ảnh thật (người kiểm độc lập)

**21/10/2026** — mở 10/10 file `app/data/videos/5/photo-0NN.jpg`, so với lời + visual ở `scenes-final.json`, kiểm credit bằng Commons API (tác giả/giấy phép/ngày). Chi tiết: `audit-photos.json`. **PASS** — nặng 0 · vừa 1 · nhẹ 6, không must_fix.

- Đúng người/nơi/năm cả 10: #6 Codex Mendoza fol. 2r (đại bàng không rắn, dải chiến binh đã cắt) · #20 bản đồ Nuremberg 1524 · #24 Mendoza fol. 46r đúng trang Tochtepec, thấy chữ "xvi mill pellas de ole" và "dozientas cargas de cacao" khớp 16.000 bóng / 200 tải cacao · #32 Durán fol. 152r đăng quang Moctezuma II · #38 Durán, nhãn "marina"/"marques" · #43 Lienzo de Tlaxcala, Cortés + Malintzin nhận lễ vật lãnh chúa Tlaxcala · #57 Durán f.217 đóng brigantine · #66 Huexotzinco Codex (LoC) · #67 đá Coyolxauhqui, Gary Todd 2012, CC0 · #70 Xochimilco, Emmanuel Eslava 2015, CC BY-SA 4.0.
- Giấy phép: 8 PD, 1 CC0, 1 CC BY-SA 4.0 — đều dùng được; credit khớp trang Commons.
- **Vừa:** #38 chỉ 1240×698 (Commons cũng chỉ bản này) → render 4K hơi mờ; nếu muốn nét lấy trang từ BNE (bdh0000169486).
- **Nhẹ:** #70 853 px cao, Commons có 1920×1280 → nên tải lại nạp lại · #66 sát ngưỡng 1011 px · #6 còn glyph giá sọ (tzompantli) — cảnh ở ~giây 47, không zoom vào · #20 ô nhỏ "Capita sacrificatorum" giữa đền — không zoom; nhớ caption "European woodcut, 1524" · #43 nhãn "Xaltelolco" trên tranh (địa danh ô Lienzo, dễ nhầm Tlatelolco) — chấp nhận hoặc khung tránh nhãn; bản vẽ nét là bản in lại (Chavero 1892) · #67 màu là đèn chiếu phục dựng của bảo tàng; phù điêu nữ thần bị chặt (đá, không máu) — không zoom vào chi.
- Cảnh 52 (Florentine Codex đậu mùa) đã bỏ ảnh là đúng.

## Cổng ⑧ Giọng — 2026-10-21 (kiểm bằng Whisper + mốc thật)
- **Whisper lượt 1** (`stt_check.py`, whisper-small.en → `stt/voice.json`): bản đọc 1.842 từ / nghe 1.816 từ, khớp 0,9492 (thấp hơn video 3 vì bản đọc viết năm bằng chữ: "fifteen nineteen" ↔ "1519"). **Không rò lời chỉ đạo (0 LEAK), không lặp câu, không bỏ câu.** Giọng 653,16 s = 10:53.
- Soát cả 36 dòng công cụ in + 32 chỗ lệch 1 từ (công cụ không in):
  - Năm/số viết chữ ↔ chữ số (thirteen twenty five↔1325, five hundred↔500, eighth↔8th, sixty↔60, twenties↔20s…), "the Second"↔"II", "kind of"↔"kinda", "couldve"↔"could have" — không phải lỗi.
  - Tên riêng Whisper viết khác (Itzcoatl→"its squaddle", Huexotzinco→"huijo cinco/well zingo", Cortés/Díaz/Cuauhtémoc/Tlaxcala/Texcoco/Azcapotzalco/Malintzin/Coyolxauhqui/Tlatelolco/Nahuatl…), "brigantines"→"brigand teams", "a Nahua lament"→"anahuala ment" — không phải lỗi.
  - 4 chỗ nghi, chép lại riêng bằng whisper-large-v3-turbo: 3:13 "Flip to Tochtepec" → model lớn nghe đúng "Flip to" · 9:37 "the US is 250 years old" → đúng "250" · 6:42 "Mexica nobles" cả 2 model chép "Mexican nobles" (âm /n/ của "nobles" dính vào, không đổi nghĩa) · 6:57 "Warriors in hundreds of canoes" chép "and" (giới từ không nhấn) · 9:16 "forced labor" chép "force labor" — **không phải lỗi đọc, giữ nguyên**.
- **Không có lỗi thật → không sửa giọng**, không đọc lại câu nào, không tạo `voice-v1-loi.mp3`; `voice.mp3` giữ nguyên bản app.
- **`voice.srt` mốc thật**: giữ nguyên 181 cue của app (cách chia câu y nguyên), thay mốc bằng thời điểm Whisper nghe từ đầu câu (difflib) — 181/181 cue có mốc đo, không cue nào nội suy; mốc ước của app lệch tới 5,27 s. Bản ước cũ: `stt/voice-app-uoc.srt`; script: `stt/retime_voice_srt.py`.
  - **Một thay đổi chữ trong cue:** 11 năm/ngày đổi từ dạng đọc về dạng chữ số như trong cảnh (thirteen twenty-five→1325, fourteen twenty-eight→1428, fourteen-seventies→1470s, fifteen-oh-two→1502, fifteen nineteen→1519, November eighth→8th, fifteen twenty→1520 ×2, August thirteenth, fifteen twenty-one→13th, 1521, fifteen twenty-eight→1528, nineteen seventy-eight→1978). Lý do: `media.align_scenes` khớp theo vị trí ký tự với hệ số tổng; chữ cue dài hơn chữ cảnh 1,6% làm cảnh vào lệch tới **2,18 s** (cảnh 61) dù mốc cue đúng. Sau khi đổi: tổng ký tự cue = cảnh, **mọi cảnh bắt đầu khớp đầu câu Whisper (≤ 0,04 s)**. Lời đọc/giọng không đổi (phụ đề hiển thị lấy từ bản đọc, không từ voice.srt).
  - `media.align_scenes`: chế độ "do", 76 cảnh, ngắn nhất 2,44 s (cảnh 53 "It killed a huge share of the city." — câu ngắn thật, giọng 459,14–460,6 s + lặng), dài nhất 16,94 s (cảnh 39, câu Díaz kể đoàn thu thuế dài). **Không cảnh nào > 17 s**; cảnh 53 dưới 2,5 s 0,06 s là do câu ngắn, không phải mốc sai — để người dựng hình biết (1 hình tĩnh/1 chuyển động đơn).
- **Phụ đề hiển thị** `captions.srt` (`captions.py 5 stt/voice.json`, Whisper của bản giọng cuối = bản gốc): **205 phụ đề, after_app_split = 205, mid_sentence_ending_on_function_word = []**, 47 mốc dời tới lúc giọng vang lên; ngắn nhất 0,56 s ("They paid."). Mốc bắt đầu so với từ đầu Whisper: lệch lớn nhất 0,54 s, chỉ 2 phụ đề > 0,4 s.
- Còn lại cho người nghe duyệt: 6:42 "Mexica nobles" (Whisper chép "Mexican") — nên nghe bằng tai một lần.
