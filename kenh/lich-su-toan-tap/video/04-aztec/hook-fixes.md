# Sửa phần mở đầu (0–19,5 s) — video 4 Aztec, 23/10/2026

File đã sửa: app/data/videos/5/hf/compositions/seg-01.html (bản cũ: hook-backup/seg-01.html).
Không đổi: giọng, scenes, index.html, mốc chuyển cảnh (10,31 / 19,19 / 26,29 ...), thẻ chữ, id animation cũ (#s01-smoke, #s01-basket, #s01-eggs, ...).
Mốc từng từ lấy từ Whisper (hook30/a30.json): "cannon" 0,36 · "boomed" 0,70 · "Tortillas" 6,52 · "eggs" 7,78 · "fodder" 8,96.

| # | Mốc | Đã sửa |
|---|---|---|
| 1 | 0,42–2,35 s | Thêm khẩu pháo nhỏ Tây Ban Nha (falconet bằng đồng, bệ gỗ, 1 bánh xe) trên bờ kênh bên trái (#s01-cannon). Chớp lửa nòng pháo ở 0,42 s (#s01-mflash, tắt hẳn ~0,97 s) + chớp sáng cả khung rất ngắn, độ mờ 0,28, tắt ~0,93 s (#s01-bflash). Cụm khói trắng (#s01-csmoke) nở từ nòng: 0,45 → 2,35 s (to dần 0,12 → 1), sau đó trôi chậm và nở thêm tới 1,18 lần cho tới khi hết cảnh. KHÔNG rung khung. |
| 2 | 6,52 / 7,78 / 8,96 s | Giỏ tortilla, bát trứng, bó cỏ không còn hiện sẵn từ giây 0. Mỗi món hiện (scale 0,3→1 + mờ→rõ, 0,35 s, power2.out) đúng lúc đọc tên. Bó cỏ được bọc trong nhóm mới #s01-fodder. Bỏ nhịp nảy cũ của giỏ/bát (6,9 / 8,0 s). |
| 3 | 0–11,3 s | Camera cảnh 1: đẩy chậm vào người rao (tâm 830,620), scale 1→1,05 trong 0–6,4 s (đều), rồi 6,4–11,3 s scale 1,05→1,09 + lia trái 50 px về phía các món (sine.inOut). Thẻ "Tenochtitlan, November 1519" nằm ngoài lớp camera nên không bị cắt. |
| 4 | 10,3–19,3 s | Camera cảnh trong cung: đẩy chậm vào Moctezuma (tâm 760,560), scale 1→1,08, sine.inOut, 9,0 s. Thẻ "Palace of Axayacatl" và thẻ câu hỏi (từ 14,5 s) nằm ngoài lớp camera, không bị che/cắt. |

## Đã kiểm (hyperframes 0.8.75 snapshot)
Khung 0,45 · 0,5 · 1,2 · 2 · 5 · 7 · 8 · 9,2 · 10,5 · 12 · 16 · 19 · 20 · 30 · 45 · 57 s: không lỗi cú pháp, bố cục không vỡ, chữ không bị cắt, không máu. Các cảnh 20/30/45/57 s giống trước.
Ảnh: scratchpad/hookfix/ và scratchpad/hookfix2/ (contact-sheet).

## Mốc nên trích khung khi soát video render
0,45 (chớp lửa) · 1,2 · 2,0 (khói to) · 5,0 (chưa có món nào) · 6,9 (tortilla) · 8,1 (trứng) · 9,3 (cỏ) · 10,5 (chuyển cảnh) · 12 · 16 · 19 (camera đẩy vào Moctezuma, thẻ câu hỏi đủ chữ).
