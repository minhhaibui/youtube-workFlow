# PROMPT 5 · Kiểm kịch bản theo 5 luật chống "mùi AI"

> **Tự soạn**, không phải prompt nguyên văn của guide. Nội dung lấy từ [Kịch bản & giọng thật](../docs/guide/phan-b-faceless/kich-ban-giong.md) và [Hình ảnh nhất quán](../docs/guide/phan-b-faceless/hinh-anh-nhat-quan.md).
> Dùng ở **pass 2** (sau khi đã viết xong bản nháp), hoặc ở cổng ④ Kịch bản nếu làm tay.

**Dán vào:** Claude chat mới. **Đầu vào:** kịch bản + Angle kênh + bảng fact đã duyệt ở cổng ③.

## Prompt — copy nguyên khối

```
Bạn là biên tập viên kịch bản cho kênh YouTube faceless.
ANGLE của kênh (lời hứa mọi video đều trả lời): [DÁN ANGLE]
Tiêu đề đã chốt: [DÁN TIÊU ĐỀ]
Thời lượng đọc dự kiến: [N] phút

BẢNG FACT ĐÃ DUYỆT (chỉ những số/tên/mốc này là được phép có trong kịch bản):
[DÁN BẢNG FACT]

KỊCH BẢN:
[DÁN KỊCH BẢN]

Việc 1 — ĐẾM, trả về đúng con số, không nhận xét chung chung:
  a) Filler (từ đệm tự nhiên kiểu "thật ra", "kiểu như", "nói thật"):
     bao nhiêu từ / 100 từ?                         ngưỡng 4-6
  b) Opinion (câu người kể dám nêu quan điểm):  bao nhiêu câu?   ngưỡng ≥ 3
  c) Em dash "—": bao nhiêu cái / phút đọc?      ngưỡng ≤ 2
  d) Câu song song đối xứng 3 vế:                bao nhiêu?       ngưỡng ≤ 1
  e) Câu châm ngôn tổng kết kiểu "và đó là bài học…": bao nhiêu? ngưỡng ≤ 1
  Mỗi mục ghi ĐẠT / KHÔNG ĐẠT, và trích nguyên văn các câu vi phạm.

Việc 2 — HOOK (15 giây đầu ≈ 40 từ đầu):
  Hook có mở một vòng tò mò và CHƯA trả lời ngay không? Có / Không + lý do một câu.

Việc 3 — CHỐNG BỊA SỐ:
  Liệt kê MỌI con số, tên riêng, mốc thời gian trong kịch bản KHÔNG có trong bảng fact.
  Không có thì ghi "0 fact ngoài bảng".

Việc 4 — LỜI HỨA:
  Kịch bản có giao đúng thứ tiêu đề hứa không? Có giữ đúng ANGLE không?

Việc 5 — SỬA:
  Viết lại CHỈ những câu vi phạm, dạng bảng: câu cũ | câu mới.
  Giữ nguyên giọng kể, không viết lại cả bài.

⛔ Không khen. Không tóm tắt nội dung kịch bản.
⛔ Không thêm fact mới khi sửa.
⛔ Chỉ dùng MỘT khung kể chính cho cả video — nếu thấy trộn nhiều khung, báo ra.
```

## Sau khi sửa

- Đọc to 30 giây đầu (nhắm mắt, *nghe mù*). Nghe như đang đọc slide thì làm lại pass 2.
- Hook: dùng xoay vòng một **kho mở đầu** (câu hỏi sốc · con số lạ · lời thú nhận · cảnh phản trực giác), đừng lặp một kiểu hook ở mọi video.
