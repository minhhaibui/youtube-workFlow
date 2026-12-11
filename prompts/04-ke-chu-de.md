# PROMPT 4 · Kê chủ đề chưa ai làm (đo "đất còn lại")

> Nguyên văn từ [RX Studio Guide](../docs/guide/1-tim-ngach.md) · Bước 3 · sau khi tờ 3-NHOM đã chấm xong

**Dán vào:** Claude chat (bản miễn phí dùng được), **mỗi prompt một chat mới**.

**Đầu vào:** Khuôn + tên nhóm thắng + **TOÀN BỘ** cột B tờ 2-KHO (cả kho, không riêng nhóm mình).

**Kết quả đi đâu:** Ghi nhóm chọn + 3 chủ đề mở màn vào tờ 3-NHOM và `kenh/<tên-kênh>/01-ket-qua-tim-ngach.md`.

## Prompt — copy nguyên khối

```
Tôi đang làm kênh YouTube theo khuôn: [DÁN KHUÔN]
Tôi chọn nhóm chủ đề: [TÊN NHÓM]

Đây là TOÀN BỘ chủ đề mà các kênh mẫu ĐÃ LÀM RỒI — cả kho, không riêng
nhóm tôi chọn:
[dán TOÀN BỘ cột B của tờ 2-KHO — cả 59 dòng]

Tôi cần biết ĐẤT CÒN LẠI của nhóm này, nên hãy kê chủ đề CHƯA có trong
danh sách trên. Trùng một phần cũng tính là đã có (danh sách có "Egypt"
thì "Ancient Egypt" là đã có; có "Russia" thì "The Russian Empire" là đã có).
Cuối cùng ghi rõ: "kê được N chủ đề chưa ai làm".

1. Kê cho tôi 20 chủ đề KHÁC cùng thuộc nhóm này, mà danh sách trên CHƯA có.
2. Xếp theo mức độ NHIỀU NGƯỜI BIẾT, đông nhất lên đầu.
   ⚠️ Đông người biết, KHÔNG phải lạ và độc.
3. Với mỗi chủ đề, ghi kèm một câu ngắn: vì sao nó thuộc nhóm này.

⛔ ĐỪNG bịa chủ đề không có thật.
⛔ ĐỪNG đề xuất chủ đề quá hẹp mà gõ lên YouTube không ai làm.
⛔ Nếu kê không nổi 20 cái có thật, NÓI THẲNG kê được bao nhiêu. Đừng độn cho đủ.
```

## Lưu ý (từ guide)

- **Kê được 20+** → thoải mái · **15-19** → sát · **dưới 15** → nhóm cạn, lấy nhóm số 2.
- Danh sách để **đo đất**, không phải lệnh cấm trùng — chủ đề nhiều kênh làm 89% vượt mức thường, 1 kênh làm chỉ 46%.
- **AI được KÊ, không được QUYẾT**: gõ thử lần 2 cho 3 chủ đề đầu bảng (≥ 11/20). Gõ ở mức vừa, đừng gõ nguyên tiêu đề.
- Hết 2 giờ là **DỪNG CHỌN**.
