# Soát 30 giây đầu — bản cuối video 4 (Aztec), soát độc lập 23/10/2026

Bản soát: app/data/videos/5/video.mp4 (4K, 661,2 s). Khung 1 hình/giây: /private/tmp/claude-501/-Users-avada-Project-youtube-work-project/c1582452-3946-44e0-ac03-feff782e6a4c/scratchpad/hook30/f/s01..s30.png (s01 = giây 0), tấm ghép: /private/tmp/claude-501/-Users-avada-Project-youtube-work-project/c1582452-3946-44e0-ac03-feff782e6a4c/scratchpad/hook30/tile.png.
Whisper (small.en, có mốc từng từ): /private/tmp/claude-501/-Users-avada-Project-youtube-work-project/c1582452-3946-44e0-ac03-feff782e6a4c/scratchpad/hook30/a30.json. silencedetect -35dB/1,0 s.

**Kết luận: pass = true** (cả (a)–(e) đều đạt; có 3 góp ý nhẹ, không bắt buộc sửa).

| Mốc | Lời (Whisper) | Hình |
|---|---|---|
| 0,00–2,34 | A cannon boomed over Tenochtitlan. | Thành trên hồ, Templo Mayor, người rao đứng trên bục; một cụm khói nhỏ ở trên trời bên trái |
| 2,92–9,60 | A crier shouted, a shopping list. Tortillas, eggs, fodder for the horses. | Cùng cảnh; người rao chụm tay hét (có vạch sóng âm), có giỏ bánh tortilla, bát trứng, bó cỏ cho ngựa; nhãn "Tenochtitlan, November 1519" |
| 10,86–13,62 | Moctezuma sat captive in his father's old palace. | Cắt cảnh khoảng 10,8 s: Moctezuma ngồi trong phòng, hai lính Tây Ban Nha cầm giáo canh cửa; nhãn "Palace of Axayacatl, 1519" |
| 14,58–18,94 | So how did an empire of millions fall to a few hundred Spaniards? | Thẻ chữ câu hỏi hiện từ khoảng 15 s |
| 19,74–29,88 | Well, to get that… swampy little island… paying it. So here's the whole story… | Cắt cảnh khoảng 19,5 s sang đảo trên hồ, có xuồng chở cống phẩm; khoảng 27,5 s sang bản đồ có bàn tay đặt viên đá |

## (a) Giây 0 có hình + giọng — ĐẠT
- Khung 0,3 s đã là cảnh nội dung (/private/tmp/claude-501/-Users-avada-Project-youtube-work-project/c1582452-3946-44e0-ac03-feff782e6a4c/scratchpad/hook30/hd_0.3.png): không logo, không màn đen. blackdetect không bắt được khoảng đen nào.
- Giọng bắt đầu từ 0,00 s; mức âm 0–0,5 s: mean −23,8 dB, max −4,3 dB. Không có nhạc dạo.

## (b) 0–15 s là cảnh mở đầu đúng kịch bản, hình khớp lời, câu hỏi sụp đổ — ĐẠT
- Hình đúng câu chữ của script-final.md: pháo nổ → người rao đọc danh sách đồ → Moctezuma bị giam trong cung của cha. Khớp fact dòng 328 (Florentine Codex quyển 12: pháo nổ rồi người rao đòi tortilla, trứng, cỏ cho ngựa) và fact dòng 322 (cung Axayacatl, "his father's old palace").
- Lưu ý: brief ghi cảnh 1520–1521 có khói phủ thành. Nhưng kịch bản cuối và bảng fact đặt cảnh vào tháng 11/1519, nên nhãn "November 1519" và "1519" là ĐÚNG theo kịch bản. Cảnh trời nắng, không có khói lớn.
- Câu hỏi sụp đổ bắt đầu ở 14,58 s (trước giây 15) và nói xong ở 18,94 s. Thẻ chữ câu hỏi hiện từ khoảng 15 s (/private/tmp/claude-501/-Users-avada-Project-youtube-work-project/c1582452-3946-44e0-ac03-feff782e6a4c/scratchpad/hook30/hd_16.0.png).

## (c) Hình đổi hoặc chuyển động ít nhất mỗi ~4 s — ĐẠT (sát ngưỡng)
- Đo độ khác giữa các khung (4 hình/giây): không có lúc nào hình đứng yên hẳn. Cảnh người rao luôn có chuyển động: tay, sóng âm, xuồng, mây trôi. Cảnh trong cung có đuốc lập lòe; thẻ chữ hiện ở 15 s.
- Tuy vậy, bố cục chỉ đổi 2 lần: một cảnh từ 0 đến 10,8 s (~11 s) và một cảnh từ 10,8 đến 19,5 s (~8,7 s). Hai cảnh này dài hơn mức "mỗi ~4 s đổi hình" — xem góp ý 1.

## (d) Giọng khớp hình, không vấp/lặp, không lặng > 1,2 s — ĐẠT
- Whisper chép ra đúng từng chữ của kịch bản, không vấp, không lặp, không lọt lời chỉ đạo.
- Khoảng lặng duy nhất ≥ 1 s là 9,71–10,75 s (1,03 s), sau "fodder for the horses" — dưới ngưỡng 1,2 s.
- Lời và hình chuyển cùng lúc: "Moctezuma" ở 10,86 s, cắt cảnh khoảng 10,8 s; "swampy little island" khoảng 20,9 s, cảnh đảo từ khoảng 19,5 s.

## (e) Không thương vong/máu, chữ đọc được và đúng fact — ĐẠT
- Không có máu hay xác người (/private/tmp/claude-501/-Users-avada-Project-youtube-work-project/c1582452-3946-44e0-ac03-feff782e6a4c/scratchpad/hook30/tile.png).
- Chữ trên hình rõ ở 1920 px: "Tenochtitlan, November 1519" (fact 298/322/328); "Palace of Axayacatl, 1519" (fact 322); "How did an empire of millions fall to a few hundred Spaniards?" ("millions" khớp fact 130, "a few hundred" khớp fact 304).
- Moctezuma vẽ gầy, tuổi trung niên, râu thưa — khớp fact 238.

## Góp ý (không bắt buộc)
1. Một cảnh kéo dài 11 s ngay đầu video là rủi ro giữ chân, nhất là khi video 2 mất người xem ở khoảng giây 6. Nên chèn cận cảnh khi đọc "Tortillas / Eggs / Fodder" (6,5–9,6 s), hoặc cho từng món hiện lên đúng lúc đọc tên. Hiện cả ba món đã có trên hình từ giây 0.
2. Khi đọc "A cannon boomed" (0–2,3 s), trên hình chỉ có một cụm khói nhỏ, mờ, không thấy khẩu pháo hay chớp lửa. Nên cho khói/chớp pháo rõ hơn hoặc rung khung nhẹ một nhịp. Không rung kéo dài vì user mỏi mắt.
3. Cảnh trong cung (10,8–19,5 s) gần như tĩnh. Có thể đẩy camera chậm vào Moctezuma.
