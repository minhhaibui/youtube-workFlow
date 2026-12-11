# PROMPT 3 · Chia 4-7 nhóm chủ đề

> Nguyên văn từ [RX Studio Guide](../docs/guide/1-tim-ngach.md) · Bước 3 · ~30 phút

**Dán vào:** Claude chat (bản miễn phí dùng được), **mỗi prompt một chat mới**.

**Đầu vào:** Cột **CHỦ ĐỀ** (cột B tờ 2-KHO) — **chỉ tên, KHÔNG view, KHÔNG bội số**.

**Kết quả đi đâu:** Dán **khối MỘT CỘT** vào ô **G7** tờ 2-KHO → gõ tên các nhóm vào cột A tờ **3-NHOM**.

## Prompt — copy nguyên khối

```
Dưới đây là danh sách chủ đề của các video YouTube, mỗi dòng một chủ đề.
Khuôn của tôi là: [DÁN KHUÔN]

1. Xếp chúng vào 4 đến 7 NHÓM, theo LOẠI của chủ đề.
   Ví dụ loại: thành phố · quốc gia · đế chế · người cụ thể · chiến tranh · công ty.
   Tên nhóm đặt bằng tiếng Việt, VIẾT HOA.

2. Mỗi chủ đề chỉ vào ĐÚNG MỘT nhóm.

3. Xuất BẢNG ĐỂ ĐỌC — 2 cột, tab, GIỮ NGUYÊN THỨ TỰ tôi đưa vào:
   CHỦ ĐỀ | NHÓM
   Bảng này chỉ để tôi soát bằng mắt. TÔI KHÔNG DÁN NÓ.

4. Rồi xuất BẢNG ĐỂ DÁN, trong một khối riêng — ĐÚNG MỘT CỘT, chỉ tên
   nhóm, mỗi dòng một cái, cùng thứ tự với bảng trên. Không kèm chủ đề,
   không đánh số, không gạch đầu dòng.

5. Số dòng ra phải BẰNG ĐÚNG số dòng vào, ở CẢ HAI bảng. Chủ đề trùng
   nhau thì giữ nguyên từng dòng một, ĐỪNG gộp lại. Cuối cùng ghi:
   "đã xếp N dòng" — N là số dòng bạn xuất ra.

⛔ ĐỪNG đổi thứ tự dòng — tôi dán cột NHÓM theo VỊ TRÍ, không theo tên.
⛔ ĐỪNG gộp hai bảng làm một. Ô trong sheet chỉ chứa được MỘT cột;
   dán kèm chủ đề là nó tràn sang cột bên và hỏng cả tờ.
⛔ ĐỪNG bỏ bớt hay gộp dòng trùng — lệch một dòng là cả cột dán xuống dưới sai hết.
⛔ ĐỪNG chia thành 2-3 nhóm quá to, cũng đừng chia thành 10 nhóm vụn.
⛔ ĐỪNG tạo nhóm chỉ có 1 chủ đề. Không hợp nhóm nào thì cho vào nhóm gần nhất.
⛔ ĐỪNG bình luận chủ đề nào hay hơn chủ đề nào. Chỉ xếp loại.

[dán cột CHỦ ĐỀ ở đây]
```

## Lưu ý (từ guide)

- **Đếm dòng trước khi dán**: số dòng ra phải bằng số dòng vào. Lệch 1 dòng → bảo máy làm lại, đừng chèn tay.
- Soát bằng mắt (vd. *Tokyo* bị xếp vào QUỐC GIA).
- Xem dòng **KIỂM TỔNG** dưới bảng tờ 3 — phải là `N / N DU`.
- Gõ thử lần 1: 3 chủ đề **có sẵn trong kho** của 2 nhóm đứng đầu, đếm 20 kết quả đầu có mấy video > 20.000 view. **≥ 11/20 = có cầu.** Lấy điểm ở giữa.
