# Thử đổi nét vẽ sinh động — 26/10/2026 (KHÔNG dùng cho video 4)

User xem rồi chốt: video 4 giữ nguyên; kiểu sinh động làm từ VIDEO 5.

- `seg-01-sinh-dong.html`: đoạn 0–58 s của video 4 đã đổi nét vẽ (chỉ để tham khảo). `so-sanh-doan-1.jpg`: so sánh trước/sau. `khung-sau.jpg`: các khung hình của bản đã đổi.
- Kết quả: màu sáng rực + viền đen dày thì đạt. Nhưng cảnh vẫn rộng, mặt nhân vật nhỏ (~15 px) nên biểu cảm khó thấy trên điện thoại.
- => Video 5 phải THÊM CẢNH CẬN MẶT (mặt chiếm khoảng nửa khung hình) ở các lúc quan trọng ngay từ bước chia cảnh, chứ không chỉ đổi màu.

## Mẹo/bẫy (agent rút ra)
1. Font thẻ chữ: chỉ có Cinzel 700, Playfair 600 italic/800. Dùng Cinzel 800 thì chữ rơi về font khác.
2. Bỏ nền giấy cũ vẫn phải gọi rnd() đủ số lần như cũ, nếu không mọi bố cục ngẫu nhiên có seed phía sau sẽ đổi chỗ.
3. Phóng to nhân vật: bọc thêm `<g transform="translate(neo) scale(k) translate(-neo)">` bên ngoài, đừng đặt transform lên chính element GSAP đang tween. Neo ở chân để nhân vật không lệch khỏi bệ.
4. Lông mày đen nằm trên tóc đen là vô hình: nâng mép tóc mái lên 10–20 px.
5. Thay màu hàng loạt bằng script, mỗi lần kiểm count==1.
6. Render nhanh 1 đoạn để xem: tạm sửa data-duration gốc trong index.html (bản sao) thành độ dài đoạn, render khoảng 1 phút.
