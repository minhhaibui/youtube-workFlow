# QA r3 — sửa hình nhóm A (seg-04, seg-05)

Bản sao lưu trước khi sửa: `qa-r3-backup/seg-04.html`, `qa-r3-backup/seg-05.html`.
Chỉ sửa `hf/compositions/seg-04.html` và `seg-05.html`. Không đổi mốc thời gian, chuyển cảnh hay id animation cũ (chỉ thêm id mới cho lớp bản đồ ở lỗi 1).
Đã kiểm bằng `hyperframes@0.8.75 snapshot` tại 180, 181.5, 190, 242, 264.5, 275, 283.6, 284.5, 286, 287.6, 306 s: không lỗi cú pháp, bố cục không vỡ.

| # | Mốc | Seg | Đã sửa gì |
|---|-----|-----|-----------|
| 1 (MEDIUM) | 283.7–288 s | 05 | **ĐÃ SỬA.** Thêm lớp mới `#s5-hx34` trong beat 34: lúc 283.68 s (20.7 s trong seg) cận cảnh hoàng tử mờ dần sang (0.7 s) một bản đồ phác đơn giản: hồ Texcoco có Tenochtitlan, Texcoco ở bờ đông, dãy núi lửa phía đông, Tlaxcala, và **Huexotzinco** (chữ lớn). Một sợi dây vàng nối Tenochtitlan → Huexotzinco được vẽ ra (284.1–284.7 s), rồi khoảng 285.5 s dây đứt: có vết nứt đỏ, nửa phía Huexotzinco lệch ra và mờ đi, chấm Huexotzinco chuyển từ vàng sang đỏ. Thẻ "MEANWHILE · Huexotzinco breaks away" giữ nguyên vị trí và mốc, nay nằm trên bản đồ chứ không nằm trên hoàng tử. Lớp bản đồ tắt cùng beat 34 khi hoà sang cảnh người khuân cống vật (287.5–288.2 s). Không có số liệu nào, có ghi chú "rough sketch". |
| 2 | ~180 s | 04 | **ĐÃ SỬA.** Dấu "~" chuyển vào trong span số (`~40`, `~400`), nên "~400" hiện ra một lần, không còn "~" đứng lẻ. |
| 3 | 190 s | 04 | **ĐÃ SỬA.** Bỏ khối râu đặc (cạnh trên cong trông như miệng cười toe). Thay bằng râu mảnh dọc quai hàm, chòm râu cằm, ria mép và miệng là một nét ngang (trung tính). Hàng 6 cúc vàng đổi thành 5 cúc nhỏ màu tối. Mũ đổi thành mũ gorra mềm, bẹt, hơi xệ ra sau; bỏ vành/đai cứng phía trước. |
| 4 | 264.5 s | 05 | **ĐÃ SỬA.** Tư tế bên phải đứng gần vào (x 1262 → 1185). Tay đặt mũ miện gập khuỷu, ngắn (vai → khuỷu → bàn tay chạm mép mũ miện). Tay kia gập buông bên hông, không còn vắt chéo người như cái ống. |
| 5 | 240–245 s | 04 | **ĐÃ SỬA.** Miệng lãnh chúa Tlaxcala: bỏ khối môi đỏ sẫm dày (rx 42/ry 16, #5A2418). Nay là miệng mảnh (ry 7) màu da sẫm tự nhiên #7E4A2E, nét môi nâu mảnh. Animation nói `#s04-mouth` vẫn giữ. Nhân vật này không xuất hiện lại trong seg-04/05. |
| 6 | 270–280 s | 05 | **ĐÃ SỬA.** Hộp có dây đỏ buộc chữ thập trong đống cống vật đổi thành chồng 3 tấm áo choàng vải gấp có viền màu. Gói "sắc lệnh" người đưa tin cầm (`#s5-bundle`) cũng là hộp có dây chữ thập, nên đổi luôn thành bọc vải túm nút ở trên, có buộc dây nâu. |
| 7 | 305–307 s | 05 | **ĐÃ SỬA.** Vẽ lại `horse()` theo kiểu ngựa seg-07 vòng 2: lưng thẳng, cổ dày vươn lên, đầu dài chúi xuống, có tai, bờm và đuôi rủ. Bốn chân thon thõng xuống, có móng. Bỏ tấm chữ nhật trên lưng, thay bằng 2 đai vải đỡ bụng buộc dây vào móc cẩu. Đã phóng to ở 306 s: nhìn ra ngựa rõ. |

Mốc nên trích khung để kiểm: 181.5, 190, 242, 264.5, 275, 284.5, 286, 287.6, 306 s.

# Sửa hình vòng 3 — nhóm B (seg-06, seg-07, seg-09, seg-10)

Bản sao lưu trước khi sửa: `qa-r3-backup/seg-06.html, seg-07.html, seg-09.html, seg-10.html`.
Không đổi mốc thời gian, chuyển cảnh hay id animation. Không đụng file khác.

1. **560–568 s · seg-09 · 3 quan toà Audiencia — ĐÃ SỬA.** Bỏ khối râu lưỡi liềm (nhìn như cười toe). Thay bằng râu cằm nhỏ + ria rủ xuống 2 bên, miệng là nét thẳng trung tính, mày hơi nhíu (đầu trong thấp hơn) → nghiêm. Chỉ đổi nhánh mặt chính diện của hàm `person()` (chỉ 3 quan toà dùng).
2. **560–568 s · seg-09 · cửa sổ vòm — ĐÃ SỬA.** Bỏ song chữ thập/kính; giữ ô vòm mở nhìn ra trời đêm + trăng, thêm 2 cánh cửa gỗ mở sang 2 bên và bậu cửa, theo mẫu seg-04 190 s.
3. **560–568 s · seg-09 · thẻ địa danh — ĐÃ SỬA.** "Mexico City, c. 1531" / dòng phụ "Huexotzinco sues over tribute". Đã kiểm: vừa khung, không tràn.
4. **553–557 s · seg-09 · văn bản dấu đỏ — ĐÃ SỬA.** Trước đây văn bản trượt sang hẳn tay người Tlaxcala (tay đang duỗi về phía người Tây Ban Nha) nên khung tĩnh đọc như Tlaxcala trao. Nay văn bản nằm trong tay người Tây Ban Nha (chỉ nhích ra +24 px, lúc 553,4–554,8 s), người Tlaxcala duỗi tay ra đón → đọc là Tây Ban Nha ban đặc quyền cho Tlaxcala. Mốc, thời lượng animation giữ nguyên.
5. **567–570 s · seg-09 · hình trắng góc dưới phải — ĐÃ BỎ.** Đó là đạo cụ "găng tay" trên bàn bảo tàng, vẽ ra trông như móng/vương miện, không nhận ra được. Đã xoá (giữ kính lúp).
6. **446–455 s · seg-07 và ~625 s · seg-10 · người bệnh đậu mùa — ĐÃ SỬA.**
   - seg-07: hai người bệnh vẽ lại mặt đứng: mí mắt nhắm nặng, mày nhíu kiểu lo/đau (đầu trong nhô lên), miệng thẳng hơi trễ xuống; rải lại nốt đỏ cho khỏi đè lên nét mặt. Người chăm sóc phóng từ 0,8 lên 1,12 (1,4×), vẫn với tới mép chăn, không che mặt người bệnh.
   - seg-10: bỏ nét cong duy nhất (đọc như miệng cười); thay bằng 2 mí mắt nhắm, mày nhíu, miệng trễ cho cả 2 người bệnh.
7. **433 s · seg-07 · giáp ngực lính — ĐÃ SỬA.** Bỏ chấm + nét cong (giống mặt cười); thay bằng gờ giữa thẳng.
8. **388–390 s · seg-06 · Moctezuma — ĐÃ SỬA.** Khuyên ngọc xanh nhỏ lại và hạ xuống dái tai (cách xa dải đầu); dải mũ miện mảnh hơn và đổi màu xanh ngọc nhạt hơn (#6CC3C9, khác màu khuyên); rút ngắn sợi tóc bạc (trước đây là đường cong dài từ tai lên dải, góp phần tạo dáng tai nghe). Thay đổi dải dùng chung cho mọi cảnh có `diadem` trong seg-06.

Kiểm: `hyperframes@0.8.75 snapshot` tại 389, 433, 450, 553.5, 556, 562, 569, 625 (+ phóng to 389 đầu Moctezuma, 562 mặt quan toà, 450 mặt người bệnh) — không lỗi cú pháp, bố cục không vỡ, đúng như trên.
