# PROMPT 1 · Đọc KHUÔN + ANGLE từ kênh chỉ đường

> Nguyên văn từ [RX Studio Guide](../docs/guide/1-tim-ngach.md) · Bước 1 · ~30 phút

**Dán vào:** Claude chat (bản miễn phí dùng được), **mỗi prompt một chat mới**.

**Đầu vào:** Dữ liệu Apify (tiêu đề · view · ngày đăng) của **đúng MỘT** kênh chỉ đường.

**Kết quả đi đâu:** Chép 5 câu trả lời vào tờ **1-KENH**, phần BƯỚC 1 (lặp mấy · có video >20.000 · video cũ nhất mấy tháng · KHUÔN · ANGLE).

## Prompt — copy nguyên khối

```
XÁC NHẬN TRƯỚC KHI PHÂN TÍCH:
   dữ liệu dưới đây thuộc kênh nào? Ghi rõ tên và số dòng.
   Tôi khai kênh tôi ĐANG DÁN là: [GÕ TÊN KÊNH VÀO ĐÂY]
   Nếu dữ liệu không phải kênh đó, DỪNG LẠI và báo cho tôi. Đừng phân tích tiếp.

Đây là toàn bộ tiêu đề + view + ngày đăng của một kênh YouTube.

0. Có dòng nào THIẾU DỮ LIỆU hoặc view vô lý không?
   Có dòng hỏng -> LOẠI ra, ghi rõ đã loại dòng nào, rồi mới tính.

1. Nhìn 20 TIÊU ĐỀ MỚI NHẤT (nếu kênh ít hơn 20 video thì lấy hết).
   Cụm chữ MỞ ĐẦU DÀI NHẤT nào lặp được QUÁ NỬA số tiêu đề đó?
   Bỏ qua mạo từ the / a / an — chúng không phải khuôn.
   Trả lời dạng:  cụm "____"  lặp __/__ tiêu đề.
   ⚠️ Loại video không phải nội dung (thông báo, trailer, dưới 2 phút) khỏi phép đếm.
   ⚠️ Nếu KHÔNG có cụm nào lặp quá nửa, NÓI THẲNG "kênh này không có khuôn gõ được".
      Đó là câu trả lời hợp lệ. ĐỪNG chế ra một khuôn.

2. Video có view CAO NHẤT của kênh là bao nhiêu?

3. Ngày đăng của video CŨ NHẤT trong dữ liệu là ngày nào?
   Tính ra bao nhiêu tháng tính tới hôm nay.
   ⚠️ Đếm xem dữ liệu có bao nhiêu dòng. Nếu đúng bằng 100 (hoặc bằng giới hạn
      tôi đặt lúc cào) thì bản cào ĐÃ BỊ CẮT — video cũ nhất trong file KHÔNG phải
      video cũ nhất của kênh. Trường hợp đó NÓI THẲNG "dữ liệu bị cắt, phải tự xem
      trên YouTube", ĐỪNG đưa ra con số tháng.

4. Viết KHUÔN ra, dạng có [chỗ trống]. Khuôn này có MẤY chỗ trống?

5. Câu hỏi mà MỌI video của kênh đều trả lời là gì?  (đây là ANGLE)

⛔ KHÔNG đoán sub hay tuổi kênh.
⛔ KHÔNG viết thêm tiêu đề mới.
⛔ Chỉ đọc dữ liệu dưới đây, không dùng trí nhớ.

[dán dữ liệu]
```

## Lưu ý (từ guide)

- Mở **chat MỚI** — chat cũ nhớ kênh trước và trộn số mà không báo.
- Đừng để trống `[GÕ TÊN KÊNH VÀO ĐÂY]` — đó là chốt chặn dán nhầm kênh.
- Trả về 2 chỗ trống (vd. `... of [X] in [N] Minutes`) → cắt còn **1 chỗ trống**, giữ phần đầu lặp chắc chắn.
- Cửa 3 (tuổi kênh) luôn đọc **thẳng trên YouTube** nếu kênh > 100 video — bản cào bị cắt ở 100.
- Gõ 8-10 câu mà không kênh nào có khuôn → **đổi lĩnh vực**, đừng gõ tiếp.
