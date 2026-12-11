# PROMPT 2 · Lọc kênh làm thước + xuất KHO

> Nguyên văn từ [RX Studio Guide](../docs/guide/1-tim-ngach.md) · Bước 2 · ~50 phút

**Dán vào:** Claude chat (bản miễn phí dùng được), **mỗi prompt một chat mới**.

**Đầu vào:** Dữ liệu Apify của **3-6 kênh** cùng chạy khuôn (gõ chính cụm khuôn lên YouTube, bật lọc *Năm nay*).

**Kết quả đi đâu:** **BẢNG DÁN** 4 cột → tờ **2-KHO** trước; **BẢNG TỜ 1** 4 cột → ô **A16** tờ **1-KENH** (dừng ở cột D); rồi quay lại tờ 2 xem cột BỘI SỐ.

## Prompt — copy nguyên khối

```
XÁC NHẬN TRƯỚC: dữ liệu dưới đây gồm những kênh nào? Ghi tên + số dòng mỗi kênh.
Tôi khai các kênh tôi ĐANG DÁN là: [GÕ TÊN CÁC KÊNH VÀO ĐÂY]
Nếu dữ liệu không khớp danh sách đó, DỪNG và báo. Đừng phân tích tiếp.

Đây là tiêu đề + view + ngày đăng của nhiều kênh cùng chạy một khuôn.
KHUÔN của tôi là: [DÁN KHUÔN VÀO ĐÂY]

0. LỌC HAI LẦN trước khi tính bất cứ gì:
   a) BỎ mọi video có tiêu đề KHÔNG mang khuôn trên. Chỉ giữ video mang khuôn.
   b) BỎ mọi video đăng CHƯA QUÁ 90 NGÀY tính tới hôm nay.
   Ghi rõ đã bỏ bao nhiêu video ở mỗi lần lọc.
   ⚠️ Mọi phép tính sau CHỈ dùng đám video còn lại.

1. Với MỖI kênh: đếm bao nhiêu video còn lại sau khi lọc.
   Kênh nào có DƯỚI 5 video -> ghi "chưa đủ tuổi làm thước", BỎ khỏi mọi phép
   tính sau. Đừng cố cứu nó.

2. Với MỖI kênh còn lại: trung vị view của đám video đó.
   Kênh nào trung vị dưới 20.000 -> LOẠI.

3. Với mỗi video của các kênh CÒN LẠI:
   bội số = view ÷ trung vị của CHÍNH KÊNH ĐÓ. Làm tròn 2 số lẻ.

4. Xuất BẢNG DÁN — đúng 4 cột, mỗi video một dòng, phân tách bằng dấu tab:
   KÊNH | phần tiêu đề SAU khuôn | VIEW | NGÀY ĐĂNG
   ⚠️ ĐÚNG 4 CỘT. ĐỪNG thêm cột bội số vào bảng này — sheet tự tính bội số,
      dán đè vào là hỏng công thức.
   ⚠️ VIEW viết LIỀN, KHÔNG dấu phân cách nghìn:  976000  (đừng viết 976,000)
   ⚠️ NGÀY ĐĂNG dạng YYYY-MM-DD:  2025-06-15
   ⚠️ Sắp theo KÊNH rồi theo TÊN CHỦ ĐỀ (A-Z). ĐỪNG sắp theo bội số.
      Bước sau tôi phải chia nhóm mà KHÔNG được nhìn thứ hạng.

5. Xuất BẢNG TỜ 1 — ĐÚNG 4 CỘT, tab, mỗi kênh MỘT dòng, tính cho MỌI kênh
   tôi dán kể cả kênh đã bị loại ở mục 1 và 2:
   TÊN KÊNH | cụm mở đầu lặp | lặp mấy | trên tổng
   ⚠️ ĐÚNG 4 CỘT. ĐỪNG thêm cột số video hay trung vị vào bảng này —
      hai số đó sheet tự tính, dán đè lên là hỏng công thức.

   - "cụm mở đầu lặp": nhìn 20 TIÊU ĐỀ MỚI NHẤT của riêng kênh đó, đếm trên
     TOÀN BỘ tiêu đề của kênh — KHÔNG phải trên đám đã lọc ở mục 0.
     TRONG SỐ các cụm chữ mở đầu lặp được QUÁ NỬA số tiêu đề đó, lấy cụm
     DÀI NHẤT. Bỏ mạo từ the / a / an.
     ⚠️ "Dài nhất" chỉ xét trong đám ĐÃ quá nửa. Một cụm dài hơn nhưng chỉ lặp
        2/12 thì KHÔNG được chọn — phải lùi về cụm ngắn hơn mà quá nửa.
     ⚠️ CỤM ĐÓ PHẢI CHỨA KHUÔN CỦA TÔI. Nếu kênh lặp một cụm khác — ví dụ
        tên ban nhạc, tên chuyên mục, tên kênh dán vào tiêu đề — thì ghi
        "khuôn KHÁC: <cụm nó lặp>" chứ ĐỪNG ghi cụm đó vào cột này. Kênh
        chạy khuôn khác phải bị loại, dù nó to và view đẹp.
     ⚠️ Nếu KHÔNG cụm nào quá nửa, ghi thẳng "không có khuôn". Đừng chế ra.
   - "trên tổng" là số tiêu đề thực đếm, KHÔNG mặc định là 20.

6. Xuất RIÊNG hai số để tôi đối chiếu — KHÔNG dán vào sheet, chỉ để đọc:
   mỗi kênh: số video quá 90 ngày · trung vị view
   Cuối cùng ghi: "tổng N video vào kho".

⛔ KHÔNG gộp view thô của nhiều kênh.
⛔ KHÔNG tính video chưa quá 90 ngày, kể cả khi nó có view rất cao.
⛔ KHÔNG tính video không mang khuôn, kể cả khi nó là video ăn nhất kênh.
⛔ Chỉ đọc dữ liệu dưới đây.

[dán dữ liệu]
```

## Lưu ý (từ guide)

- Google Sheets: **Tệp → Cài đặt → Ngôn ngữ khu vực → United States** TRƯỚC khi dán, nếu không số và ngày vỡ im lặng.
- Chỉ dán **khối để dán**, không dán khối để đọc. Lỡ dán → Ctrl+Z.
- Mọi dòng cột *Cụm mở đầu lặp* ở tờ 1 phải **chứa khuôn của bạn** — kênh ca nhạc/khuôn khác lọt vào sẽ nuốt cả kho.
- Đọc dòng **SHEET TỰ SOI** ở tờ 1 để biết lỗi thao tác.
