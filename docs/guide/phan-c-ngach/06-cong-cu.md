<!-- Nguồn: https://guide.rxstudio.vn/phan-c-ngach/06-cong-cu — tải bằng scripts/sync_guide.py, đừng sửa tay (sẽ bị ghi đè) -->

# Bộ công cụ

**Hỏi:** tôi cần cài sẵn những gì trước khi chạy năm bước?

**Mất:** ~30 phút · **Cửa:** không có · **Prompt:** không có

Bốn thứ, không cần gì thêm.

```
1  TÀI KHOẢN THEO DÕI     kênh YouTube riêng, sub sẵn các kênh trong lĩnh vực
                          bạn quan tâm.  ⏰ LẬP TRƯỚC VÀI NGÀY — feed cần thời
                          gian mới chín. Bước 1 lấy kênh ra từ đây.
2  Claude chat            chạy 4 prompt. Bản miễn phí dùng được.
3  Apify                  cào dữ liệu kênh. Có 5 đô miễn phí.
4  Sheet TIM-NGACH        ô cam = bắt buộc điền số
```

## Làm gì — theo thứ tự

```
1. Lập tài khoản Apify
2. Cào 1 kênh — điền 4 ô ở màn Input
3. Sang tab Output, chạy 3 phép kiểm
4. Copy từ tab Table (không export JSON)
5. Dán dữ liệu đó vào prompt của bước tương ứng — mỗi prompt một chat MỚI
6. Chép kết quả prompt trả về vào sheet
```

Xong bước này bạn có: **tài khoản Apify chạy được · dữ liệu 1 kênh đã qua 3 phép kiểm · sheet TIM-NGACH mở sẵn.**

---

## Apify — cào dữ liệu kênh

Bạn cần ba trường cho mỗi video — `tiêu đề · view · ngày đăng`. Chép tay bằng `Ctrl+A` trên tab Video không cho ra **ngày đăng chính xác**, mà bước 2 phải có ngày mới tính được video đã đủ 3 tháng chưa.

### Giá

```
1 kênh  ≈  4 xu       ($0,038 cho 29 video)
5 đô miễn phí  ≈  130 lượt cào
```

### Các bước

```
1.  Lập tài khoản Apify (miễn phí, có sẵn 5 đô)
2.  Tìm actor cào kênh YouTube
3.  Màn Input — điền 4 ô, xem bên dưới
4.  Bấm Start, đợi vài giây
5.  Sang tab Output, kiểm dữ liệu, rồi Export
```

### Màn Input — bốn ô

```
Direct URLs                       dán URL kênh, dạng youtube.com/@tenkenh
Maximum videos per search term    100
Maximum shorts per search term      0     ⛔ để 0
Maximum streams per search term     0     ⛔ để 0
```

> **Shorts và Streams đều để 0**
>
> Trộn Shorts vào thì mọi trung vị lệch và bạn chấm sai mọi cửa — Shorts có luật chơi khác hẳn video dài.

### Màn Output — ba phép kiểm

Bảng hiện ra có các cột: `Title · Video URL · Views · Date · Type · Duration · Channel Name · Subscribers`.

**Nhìn hàng tiêu đề cột. Mọi cột phải `100%`.** Cột nào không hiện 100% nghĩa là có dòng thiếu đúng trường đó — soi và loại dòng đó trước khi tính bất cứ gì.

> **Loại dòng view rác trước khi tính**
>
> Tổng view các dòng cào không thể lớn hơn tổng view cả kênh. Nếu lớn hơn thì có dòng rác — loại nó trước, nếu không đỉnh bị thổi phồng và mọi so sánh sau đều lệch theo.

**Ba phép kiểm, đều miễn phí:**

```
1  cột nào dưới 100%                        →  có dòng thiếu dữ liệu, soi và loại
2  tổng view các dòng > tổng view cả kênh   →  chắc chắn có dòng rác
3  số dòng cào  vs  số video kênh có        →  lệch vì bị cắt, hay vì Shorts?
```

Làm cả ba **ngay trên tab Output của Apify, trước khi copy**. Dữ liệu rác lọt vào sheet
rồi thì mọi con số phía sau đều lệch theo, mà nhìn vào không biết là nó lệch.

### Export

Lấy **CSV** hoặc copy thẳng từ tab **Table**.

> **Tiếng Việt hay bị lỗi phông khi export JSON**
>
> ```
> file hiện ra :  NgÃ nh NghỠBÃ­ áº¨n
> thật ra là   :  Ngành Nghề Bí Ẩn
> ```
>
> Claude đọc chữ lỗi sẽ hiểu sai nội dung. **Cách tránh:** copy từ tab **Table** trên màn hình Apify — chỗ đó hiện tiếng Việt đúng.

---

## Sheet — TIM-NGACH.xlsx

Một tờ, **không công thức**. Việc ở đây là đếm bằng tay — thêm hàm là thêm chỗ hỏng.

### Tải về

```
📥 BẢN TRỐNG — bản bạn dùng để làm
   /sheet/TIM-NGACH.xlsx

📥 BẢN MẪU ĐÃ ĐIỀN — một lượt đã chạy xong ở thị trường Mỹ, xem trước cho dễ hình dung
   /sheet/TIM-NGACH-MAU-US.xlsx
```

[**⬇ Tải bản trống**](../sheet/TIM-NGACH.xlsx) · [**⬇ Tải bản mẫu đã điền (thị trường Mỹ)**](../sheet/TIM-NGACH-MAU-US.xlsx)

> **Mở bản mẫu ra xem trước khi làm**
>
> Bản mẫu là một lượt đã chạy trọn ở thị trường Mỹ với khuôn `"The Entire History of ___"` —
> **59 video vào kho, 4 kênh làm thước** — và nó ra **XANH**: chốt được nhóm *ĐẾ CHẾ · TRIỀU ĐẠI*,
> ba chủ đề mở màn là Byzantine · Mughal · Aztec.
>
> Đọc theo thứ tự ba tờ, và chú ý bốn chỗ — cả bốn đều là chỗ người mới hay chọn sai:
>
> - **Tờ 1:** kênh **1.390.000 sub** bị loại, kênh **9.640 sub** được giữ.
> - **Tờ 1:** một kênh có khuôn **hoàn hảo 20/20** vẫn rớt — chưa có video nào đủ 3 tháng.
> - **Tờ 1:** chính **kênh chỉ đường** cũng rớt khỏi kho. Hai vai là hai thứ khác nhau.
> - **Tờ 3:** nhóm **đứng đầu bảng** (×5,26) bị loại vì chỉ có **1 video của 1 kênh**.

### Ba màu ô — nói LOẠI nội dung

```
🟨 VÀNG   điền một lần rồi KHOÁ           thị trường · KHUÔN · ANGLE
🟩 XANH   điền chữ                        tên kênh · tiêu đề · nhận xét
🟧 CAM    BẮT BUỘC điền SỐ                mọi cửa đếm
```

### Ba tờ, tên trùng tên bước trong guide

```
TỜ 1 · 1-KENH    bước 0 · 1 · 2      thị trường · kênh chỉ đường · kênh làm thước
TỜ 2 · 2-KHO     bước 2              dán 4 cột thô, sheet tự tính bội số
TỜ 3 · 3-NHOM    bước 3              tự đếm, tự chấm, chỉ điền điểm cửa gõ
```

Đọc guide tới bước nào thì mở đúng tờ đó — không phải dịch qua lại.

### Bạn chỉ phải điền 21 ô

Bản trước bắt điền 45 ô. Bản này **21** — phần còn lại sheet tự tính.

```
TỜ 1    thị trường (1)  ·  kênh chỉ đường (3)  ·  5 kênh làm thước × 1  ·  KHUÔN + ANGLE (2)
TỜ 2    KHÔNG có ô cam nào — chỉ dán 4 cột thô rồi gõ tên nhóm
TỜ 3    điểm cửa gõ × 8 dòng  ·  quyết định (2)
```

> **Cái sheet tự làm giúp bạn**
>
> ```
> tuổi video           tự tính từ ngày đăng, tự loại video chưa đủ 3 tháng
> số video đủ 3 tháng  tự đếm từ tờ KHO
> trung vị mỗi kênh    tự tính
> BỘI SỐ mỗi video     tự chia
> mấy video / mấy kênh mỗi nhóm    tự đếm
> bội trung vị mỗi nhóm            tự tính
> mọi ô XANH / ĐỎ                  tự chấm
> ```

> **AI được KÊ, không được QUYẾT**
>
> Prompt 4 cho AI kê ra 20 chủ đề. Đó là **danh sách ứng viên**, không phải câu trả lời.
>
> **Việc gõ thử thì bạn phải làm thật.** AI luôn kê được một cái tên nghe hợp lý — kể
> cả thứ không ai đi tìm bao giờ. Chỉ có gõ lên YouTube và đếm mới biết.
>
> ```
> AI kê       →  ứng viên
> bạn gõ thử  →  quyết định
> ```

---

## Claude chat — bốn prompt

```
prompt 1   bước 1   đếm cụm mở đầu · đọc KHUÔN và ANGLE
prompt 2   bước 2   lọc video · đổi ra bội số · xuất bảng kho
prompt 3   bước 3   chia 4-7 nhóm — CHỈ đưa tên chủ đề, không đưa view
prompt 4   bước 3   kê 20 chủ đề trong nhóm mà chưa ai làm

Bước 0 và bước 4 KHÔNG có prompt — bạn tự làm.
```

> **Chỗ nào có prompt thì chạy prompt**, đừng tự viết tay cho nhanh. Prompt được
> viết để chặn đúng mấy chỗ người làm hay tự cho qua.

Mỗi prompt nằm ngay trong trang của bước đó. Copy nguyên khối, dán vào **Claude chat mới**.

> **Mỗi prompt một chat mới.** Chat cũ còn nhớ kênh trước và sẽ trộn số hai kênh
> mà không báo. Mở chat mới mất 2 giây.

---

## Ba lỗi hay gặp

### 1. Dán nhầm file

Apify đặt tên file theo **ngày giờ**, nên tên file hai lượt cào chỉ khác nhau ở ngày giờ — dán nhầm là chia nhóm trên sai kênh mà không hề biết.

**Cách chặn:** mọi prompt ăn dữ liệu cào đều mở đầu bằng dòng *“xác nhận dữ liệu này thuộc kênh nào”*. Đọc câu trả lời đó **trước** khi đọc phần còn lại.

### 2. Chấm cửa bằng cảm nhận thay vì đếm

Chấm bằng cảm nhận luôn cho điểm cao hơn số đếm thật. **Chỉ con số đếm được mới tính.**

**Cách chặn:** ô cam trong sheet. Không có số thì không đánh dấu qua.

### 3. Tin thẳng danh sách AI kê mà không gõ thử

AI luôn kê được cái tên nghe hợp lý — kể cả chủ đề không ai đi tìm bao giờ. Lấy thẳng danh sách đó đem đi làm video là bỏ luôn cửa gõ.

**Cách chặn:** gõ thật 3 chủ đề đầu bảng. Không tự viết được câu tiếng nước ngoài thì dùng **gợi ý tự động của YouTube** — đó là thứ người ta đang gõ thật.

---

Quay lại: [Gốc](../phan-c-ngach/00-goc.md) · [Bản đồ năm bước](../phan-c-ngach/01-ban-do.md)

Cập nhật lần cuối: 2026-09-09
