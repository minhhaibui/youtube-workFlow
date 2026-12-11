<!-- Nguồn: https://guide.rxstudio.vn/phan-a-studio/khi-gap-loi — tải bằng scripts/sync_guide.py, đừng sửa tay (sẽ bị ghi đè) -->

# Khi gặp lỗi

Dây chuyền dừng giữa chừng, màn hình đỏ, bạn không biết chuyện gì xảy ra. Trang này chỉ bạn xử trong **ba bước**, và bạn **không cần hiểu kỹ thuật**.

---

## Bước 1 — Tìm mã sự cố

Khi một lượt chạy chết, Studio hiện một hộp đỏ. **Dòng đầu tiên** trong hộp đó là thứ bạn cần:

⚠️ Dây chuyền dừng ở trạm: Vẽ ảnh🎫 Mã sự cốK7X2M9📋 Copy— gửi mã này cho Hiếu là đủ, không cần mô tả lỗiMáy báo lỗi:App G-Labs không sẵn sàng (health khác ok)Thiếu điều kiện:❌ App G-Labs KHÔNG chạy — mở app G-Labs trên máy bạnThử lại từ đây🛠 Sửa ngay← chạy tiếp từ đúng trạm hỏng, không làm lại từ đầu

Hộp lỗi — mã sự cố đứng ĐẦU, trên cả dòng lỗi kỹ thuật. Bạn chỉ cần 6 ký tự đó.

Sáu ký tự đó là **vé tra cứu** của đúng lần chạy vừa hỏng. Từ mã này, Studio tra ra được: kênh nào, lượt nào, chết ở trạm nào, dòng lỗi thật là gì, đang chạy bản Studio nào.

> **Bạn không cần mô tả lỗi**
>
> Đây là điểm quan trọng nhất của trang này. Bạn **không phải** kể lại “nó bị lỗi ở chỗ tạo ảnh, tôi bấm nút rồi nó đứng”. Chỉ cần **đọc 6 ký tự**.
>
> Mã cố tình không có các ký tự dễ nhầm — không có số 0 và chữ O, không có số 1 và chữ I hay L — để bạn đọc qua điện thoại cho người khác nghe cũng không sai.

---

## Bước 2 — Hỏi trợ lý ❓, rồi gửi mã cho Hiếu

Bấm nút **❓ Hỏi trợ lý** ở góc phải-dưới màn hình. Trợ lý đọc guide và trả lời **câu hỏi cách dùng** — *“cổng này duyệt cái gì?”*, *“vì sao phải nạp .srt?”*, *“key này lấy ở đâu?”* — ngắn, kèm link chương để đọc sâu.

Trợ lý **không nhìn thấy lượt của bạn** và **không tra được mã sự cố**. Mã 6 ký tự là để **người** tra: dán mã vào ô hỏi, trợ lý sẽ nói *“chưa chắc”* và hiện nút **📨 Hỏi thẳng Hiếu câu này** — bấm là mã + câu hỏi đi thẳng tới Hiếu, không cần mô tả gì thêm.

> **Trợ lý không biết thì nó nói không biết**
>
> Gặp câu ngoài guide, trợ lý nói thẳng *“chưa chắc”* và mời bạn gửi cho Hiếu — **chứ không đoán bừa**.
>
> Đây là chủ ý: một câu trả lời sai làm bạn làm theo rồi hỏng thêm, còn tệ hơn là không có câu trả lời nào.

---

## Bước 3 — Thử lại từ đúng chỗ hỏng

Trong hộp đỏ có nút **Thử lại từ đây**.

Nút này **không làm lại từ đầu** — nó chạy tiếp từ đúng trạm bị lỗi. Ý tưởng đã chọn, tiêu đề đã duyệt, kịch bản đã viết, ảnh đã vẽ: **giữ nguyên hết**.

> **Đừng bấm thử lại nhiều lần liên tiếp**
>
> Nếu thử lại 2 lần vẫn hỏng, **dừng lại đọc lỗi**. Có những lỗi thử lại bao nhiêu cũng vậy — ví dụ chưa cài key, hoặc app G-Labs đang tắt. Bấm thêm chỉ mất thời gian.

---

## Bốn lỗi hay gặp nhất — tự xử được

| Studio báo | Nghĩa là | Bạn làm gì |
| --- | --- | --- |
| **Chưa có key…** | Thiếu khoá API | Vào **API Key của bạn**, dán key còn thiếu → [Key & Cài đặt](../phan-a-studio/key-cai-dat.md) |
| **Thiếu N ảnh** ở ô ⑥/⑦ | Bạn chưa dán prompt vào app G-Labs, hoặc chưa thả ảnh về | Xem [Vẽ ảnh](../phan-a-studio/nhom-3-ve-anh.md) — Studio không tự vẽ ở làn 0 đồng |
| **Hết lượt / hết quota** | Tài khoản Google hết hạn mức, hoặc bị đăng xuất | Đăng nhập lại, hoặc thêm tài khoản, hoặc chờ sang ngày |
| **Vi phạm chính sách** | Máy vẽ từ chối prompt (thường vì cảnh bạo lực/máu me) | **Sửa mô tả cảnh** rồi vẽ lại — thử lại y nguyên sẽ lỗi tiếp |
| **Mất kết nối tới cổng AI giữa chừng** | Mạng hoặc cổng API rớt một nhịp (Studio đã tự gửi lại một lần) | Bấm **Thử lại** ngay cạnh câu báo — máy chạy tiếp từ chỗ dở, phần đã cào không mất. Ở Dựng kênh mà rớt lúc *Rút bản sắc* thì kênh vẫn hiện trong thanh bên: trang Kênh sẽ báo **Bản sắc kênh chưa rút xong** kèm nút **Rút lại bản sắc** |

> **Đọc LOẠI lỗi trước, đừng bấm thử lại mù**
>
> Bốn lỗi trên chiếm phần lớn số ca, và **cả bốn đều tự xử được trong một phút**. Đọc đúng loại rồi làm đúng việc, nhanh hơn nhiều so với bấm thử lại 10 lần.

---

## Khi nào báo cho Hiếu

Báo khi: đã thử lại 2 lần, đã kiểm 4 lỗi ở trên, mà vẫn hỏng.

Nhắn kèm **mã sự cố** là đủ — không cần chụp màn hình, không cần kể dài. Từ mã đó tra ra được toàn bộ.

> **Lỗi của bạn giúp Studio tốt lên**
>
> Mọi sự cố đều được ghi lại và gom theo nhóm. Mỗi tuần Studio tự tổng kết: lỗi nào nhiều nhất, người dùng kẹt ở bước nào. Những chỗ nhiều người vướng sẽ được sửa trước.
>
> Nên đừng ngại báo — mỗi lần báo là một lần Studio bớt đi một cái bẫy cho người sau.

---

## Một loại “lỗi” không hiện lỗi

Có trường hợp dây chuyền chạy xong bình thường nhưng kết quả không như ý — ví dụ **ảnh không khớp giọng**. Đó không phải lỗi máy, mà là Studio thiếu dữ liệu để canh giờ.

Chuyện này Studio **có báo**, nhưng báo ở màn hình cuối chứ không phải hộp đỏ. Xem [Giọng đọc & mốc thời gian](../phan-a-studio/giong-doc-moc-gio.md).

---

*Cập nhật: 2026-09-18*

Cập nhật lần cuối: 2026-09-18
