<!-- Nguồn: https://guide.rxstudio.vn/phan-a-studio/cong-duyet — tải bằng scripts/sync_guide.py, đừng sửa tay (sẽ bị ghi đè) -->

# Các cổng duyệt

RX Studio là một **dây chuyền**. Máy làm phần nặng — nghĩ ý tưởng, tra dữ kiện, viết kịch bản, chia cảnh, lồng tiếng. Nhưng máy **không tự chạy một mạch** từ đầu tới cuối. Ở mỗi khúc quan trọng, dây chuyền **dừng lại chờ bạn**. Chỗ dừng đó gọi là **cổng duyệt**.

Bạn là **đạo diễn**. Ở mỗi cổng, bạn có đúng hai lựa chọn:

- **Duyệt “được”** → dây chuyền đi tiếp sang ô sau.
- **Duyệt “làm lại”** → máy đẻ lại phần đó, bạn duyệt lại.

Từ bản 17/09/2026, mọi nút duyệt nằm ở **một chỗ**: thanh đáy màn (*dock*) — *Bước N/9 · tới lượt bạn duyệt · đã tiêu $X* rồi **một nút xanh** (và nút đỏ KILL / làm lại nếu cổng đó có). Nội dung cổng là một thẻ ở giữa màn; bạn đọc thẻ, bấm dock. Ô **đã qua** thì bấm lại trên ray = hộp **xem lại** (đọc từ đĩa) với *Sửa tay* và *Chạy lại · mất gì* — sửa tay không gọi AI, không mất gì.

Vì sao phải có cổng? Vì mỗi ô sau **đắt hơn** ô trước. Nếu để vẽ cả 200 cảnh rồi mới phát hiện tiêu đề dở, bạn đã đốt công cho **một loạt cảnh sai**. Cổng duyệt là chốt chặn: **bắt lỗi sớm, khi còn rẻ.**

> **Nguyên tắc chung của mọi cổng**
>
> Cổng đứng **trước** ô tốn kém, không phải sau. Bạn duyệt cái **rẻ** (một dòng tiêu đề, một bảng dữ kiện) để chặn cái **đắt** (dán 300 prompt, dựng cả video). Duyệt kỹ ở cổng = tiết kiệm ở ô sau.

## Bảy cổng trên ray 9 ô

① Chủ đề⏸② Tiêu đề+ Thumbnail⏸③ Research⏸④ Kịch bản⏸⑤ Chia cảnh⏸⑥ Nhân vật+ bối cảnh⏸ 🎨⑦ Cảnh⏸ 🎨⑧ Giọng⑨ Đóng gói⏸ = dừng chờ bạn · 🎨 = bạn ra app G-Labs vẽ rồi thả ảnh về · ⑧⑨ máy chạy một mạch+ 1 cổng LÀN ẢNH hỏi 1 lần cho cả kênh (trước ⑥), không hỏi lại mỗi video

Ray 9 ô — 7 ô có cổng ⏸. Hai ô ⑥⑦ là chỗ bạn ra ngoài vẽ ở app G-Labs rồi thả ảnh về.

> **Tài liệu cũ nói 'đúng 5 cổng, không hơn không kém' — nay là 7**
>
> Từ 04/08/2026 ray có thêm ô **③ Research** (cổng Dữ kiện, trước Kịch bản) và ô ⑦ Cảnh thành một cổng riêng (bạn thả ảnh về rồi bấm tiếp). Câu *“sau cổng Tham chiếu máy chạy một mạch”* không còn đúng: sau ⑥ còn ⑦, và cả hai là chỗ **bạn** làm việc, không phải máy.

Dưới đây là từng cổng, theo đúng **thứ tự** ray.

---

## ① Cổng Ý tưởng — chọn cái đáng làm

Cổng **đầu tiên**, và cũng là cổng quyết định **cái trần** của video.

Máy đưa ra một loạt ý tưởng từ kho của kênh (hoặc từ chủ đề bạn gõ), mỗi ý có điểm **/50** và Angle. Việc của bạn: **chọn một**.

> **Đây là chỗ quyết cái TRẦN — không sửa lại được ở ô sau**
>
> Một video *“cách đun sôi nước”* có trần vài nghìn người xem, làm hay tới đâu cũng không vượt. Một ý tưởng có trần triệu view thì đóng gói dở vẫn còn cứu được.
>
> Đóng gói quyết bạn lấy được **bao nhiêu phần trăm** của cái trần. Nhưng **ý tưởng quyết cái trần đó cao hay thấp**. Chọn chủ đề **đông người tìm** — cùng khuôn, cùng kênh, chủ đề đông người tìm ra view gấp nhiều lần chủ đề vắng. Xem [Phần C — bước 3](../phan-c-ngach/04-buoc-3.md).

Chưa ưng ý nào thì săn thêm ở tab **Xưởng → Lộ trình** (mục *Nâng cao*) — rẻ hơn nhiều so với phát hiện ở ô ⑦.

---

## ② Cổng Tiêu đề + Thumbnail — điểm đòn bẩy cao nhất

Đây là cổng **quan trọng nhất** trong cả dây chuyền. Tư duy đằng sau nó là **packaging** (đóng gói) = **tiêu đề + thumbnail** — hai thứ khán giả thấy TRƯỚC khi bấm vào video.

Nguyên tắc: **đóng gói TRƯỚC** — chốt tiêu đề và thumbnail mạnh nhất **trước khi** viết một chữ kịch bản. Sửa một dòng tiêu đề tốn 5 giây nhưng thay đổi được cả lượt xem. Không ô nào khác có tỷ lệ “công bỏ ra / kết quả nhận về” cao bằng.

### Cách duyệt cổng này

| Bước | Hành động |
| --- | --- |
| 1 | Đọc các phương án tiêu đề, chọn 1 (hoặc **sửa tay** trong ô). Máy đánh dấu sẵn phương án **khuyên dùng** |
| 2 | Chọn / sửa một **concept thumbnail** |
| 3 | Nhập **chữ trên thumbnail** (3-6 từ) |
| 4 | Bấm **Chốt tiêu đề · đề xuất thumbnail** → xem ảnh máy vẽ |
| 5 | Ở dock: ưng → **GO** · chưa ưng → **KILL** (đẻ lại bộ tiêu đề + thumbnail khác) |

### Phân biệt: concept vs chữ trên thumbnail

| Khái niệm | Là gì | Lấy từ đâu |
| --- | --- | --- |
| **Concept** | KIỂU BỐ CỤC thumbnail — hình ảnh, element, cảm xúc, cách sắp xếp | Máy gợi ý hướng |
| **Chữ trên thumbnail** | Mấy từ in trên ảnh | Lấy từ **TIÊU ĐỀ đã chốt**, KHÔNG phải từ concept |

Chữ trên thumbnail nên **3-6 từ** — một **cú đấm cảm xúc**, không chép nguyên tiêu đề. Tiêu đề *“Vì sao AI sẽ khiến 50% dân văn phòng mất việc trong 3 năm”* thì chữ thumbnail chỉ nên là **“AI CƯỚP VIỆC?”**.

> **KILL 2 lần vẫn chưa đạt?**
>
> Đừng KILL lần thứ ba. Vấn đề không nằm ở đóng gói — mà ở **ý tưởng gốc** hoặc **khung tiêu đề của kênh** (Cài đặt → Động cơ). Quay lại đó rồi thử lại.

---

## ③ Cổng Dữ kiện — đọc & sửa trước khi máy viết

Sau GO, máy **tra cứu** chủ đề và dừng ở cổng này. Đây là **nguyên liệu** của video: không có con số sốc, chi tiết giác quan hay nghịch lý thì kịch bản viết ra sẽ nhạt — dù cây bút giỏi tới đâu.

Cổng hiện 4 khối, bạn đọc và **sửa thẳng** được: **Dòng thời gian** · **Con số** · **Chi tiết giác quan** · **Nhân vật**. Thấy máy bịa hoặc lệch thì xoá dòng đó, thêm dòng bạn biết chắc.

Rồi **Chọn GÓC KỂ** — trục của cả video. Cùng một chủ đề có nhiều cách kể khác hẳn nhau; máy gợi ý vài góc, bạn chọn một. Cần thêm nguyên liệu thì bấm **Đào bình luận 3 video top** — máy đọc bình luận để tìm *người ta hỏi gì mà chưa ai trả lời, chê gì*.

Xong bấm **Duyệt dữ kiện · viết kịch bản** ở dock.

> **Đây là cổng chống bịa số**
>
> Kịch bản sau này chỉ dùng số trong bảng này. Bạn xoá số sai ở đây = không bao giờ phải cắt cảnh vì số sai ở CapCut.

---

## ④ Cổng Kịch bản

Viết xong, dây chuyền dừng để bạn duyệt. Việc của bạn:

- **Đọc kỹ** toàn bộ kịch bản.
- **Sửa tay** — muốn đổi câu nào, gõ đè lên câu đó.
- Hoặc **Sửa theo góp ý** — gõ *“hook ngắn hơn, xưng hô gần gũi hơn, thêm 1 ví dụ ở đoạn giữa”* → máy viết lại, bạn đọc lại.

Ưng rồi bấm **Duyệt & tiếp tục** ở dock.

> **Sửa ở đây là rẻ nhất**
>
> Kịch bản là **chữ**. Mỗi câu về sau thành cảnh, thành ảnh, thành giọng. Một câu dở ở đây kéo theo cả một cảnh phải vẽ lại. Đọc kỹ **một lần** ở cổng này, đỡ dán lại **mười prompt** ở ô ⑦.

---

## ⑤ Cổng Phân cảnh (storyboard)

Máy chia kịch bản thành từng **cảnh** và báo ba con số: **N cảnh** · **tổng thời lượng** · **nhịp trung bình**.

### Sửa từng cảnh

- Cảnh **dài quá ngưỡng** bị tô **VÀNG** → **Tách đôi** (máy chia tại điểm ngắt tự nhiên trong lời).
- Hai cảnh vụn → **Gộp với cảnh dưới** (giữ ảnh cảnh trên, 0 đồng).
- Cảnh nào mô tả hình dở → sửa thẳng mô tả — đây là chỗ sửa để prompt ở ô ⑦ ra đúng.

### Khi máy kiểm duyệt chấm “CẦN SỬA”

Trước cổng này, máy tự chấm kịch bản (**/40 điểm**). Chấm hỏng thì cổng **nói ra** bằng hộp vàng *“Kiểm duyệt chấm kịch bản 22/40 — CẦN SỬA”* kèm nút **Xem bản kiểm duyệt**. Hộp này **nhắc, không chặn** — bạn đọc lý do, quyết quay lại ô ④ sửa hay đi tiếp.

Xong bấm **Duyệt phân cảnh** ở dock.

---

## Cổng Làn ảnh — hỏi 1 lần cho cả kênh

Trước khi tới ô ⑥, kênh **chưa chọn làn** thì dây chuyền dừng: **⏸ Cổng LÀN ẢNH — chọn máy vẽ ảnh (chọn 1 lần cho cả kênh)**.

| Thẻ | Cách chạy | Chi phí |
| --- | --- | --- |
| **G-Labs (0đ)** *(thẻ xanh — làn nên dùng)* | Bạn dán prompt vào app G-Labs, nạp ảnh về | **0 đồng** |
| **API** *(thẻ đỏ)* | Studio tự gọi API vẽ, trả tiền theo ảnh | **~$0,60/ảnh** — video dài **hơn 1 triệu đồng** |

Chọn xong, cả kênh đi làn đó; dây chuyền chỉ còn **một** nút vẽ ảnh, không còn hai nút cạnh nhau để bấm nhầm. Đổi lại được ở bước Vẽ ảnh. Studio **không bao giờ** tự mặc định API — chưa chọn thì nó dừng hỏi, không tự đốt tiền.

> **Thẻ đỏ = TỐN TIỀN THẬT**
>
> Mọi nút đi đường API đều có **báo giá trước** và hỏi lại. Nhưng đừng để tới lúc đó — chọn G-Labs từ đầu.

---

## ⑥ Cổng Dàn diễn viên & bối cảnh

Ray tới ô ⑥, dây chuyền dừng. Sai ở đây là sai cả loạt cảnh phía sau.

Ô ⑥ là **một màn, hai pha**, cùng một bộ ô: thẻ **Nhân vật + bối cảnh** ghi ngay ở đầu *N nhân vật · M bối cảnh ref · K vẽ khi dựng* và huy hiệu pha đang đứng.

**Pha CHỐT** (chưa tốn gì): ô nào cũng trống, ghi tên + số cảnh + *dùng lại 0đ / vẽ mới*. Bấm một ô → hộp chi tiết: sửa tên, sửa mô tả ngoại hình, **Xoá** (vẽ theo prompt cảnh), **Gộp với ô khác…** (bấm tiếp ô thứ hai, Studio hỏi rồi mới gộp). Bối cảnh có thêm **Hạ xuống vẽ khi dựng** / **Tạo ref**. Xong bấm **Chốt danh sách · chép prompt** ở dock.

**Pha ẢNH** (sau chốt): vẫn bộ ô đó, nay có ảnh — ô viền đỏ là còn thiếu, ⭐ giữ ảnh cho video sau. Dải ba bước **Chép N prompt** → vẽ ở G-Labs → **Nạp ảnh về**, rồi **Tải bộ ảnh gốc (.zip)**. Xem [Vẽ ảnh](../phan-a-studio/nhom-3-ve-anh.md). Muốn thêm bớt danh sách: **Sửa danh sách — về pha chốt**.

### ref vs vẽ-khi-dựng — ngưỡng cố định, in ngay tiêu đề nhóm

| Nhóm | Có ảnh gốc (ref) khi | Dưới ngưỡng |
| --- | --- | --- |
| **Nhân vật** | xuất hiện **≥ 2 cảnh** | 1 cảnh → vẽ trong cảnh, không ref |
| **Bối cảnh** | xuất hiện **≥ 4 cảnh** | gập *“K bối cảnh vẽ khi dựng”* — số to, mở ra thấy từng cái, cái nào >1 cảnh thì **Tạo ref** để nâng |

Ngưỡng không có núm chỉnh — nâng/hạ **từng ô** là đủ. Mặt người lệch giữa hai cảnh ai cũng thấy; bối cảnh lệch nhẹ gần như không ai để ý, nên ngưỡng bối cảnh cao hơn.

### Máy nghi hai ô là cùng một người

Ô mang dấu **?** = Studio thấy hai mô tả giống nhau. Bấm ô, hộp chi tiết nói *“cùng một người với X”* kèm nút **Đồng ý gộp**. Không gộp thì máy vẽ **2 khuôn mặt** cho một nhân vật — lộ ngay là AI. Máy gợi ý, bạn quyết.

---

## ⑦ Cổng Vẽ ảnh cảnh

Ô ⑥ đủ ảnh thì ô ⑦ tự mở và dock báo: **tới lượt bạn vẽ ảnh**. Ba bước y hệt — **Xuất prompt · N thiếu** → vẽ ở G-Labs → **Nạp ảnh về**. Đầu màn đếm *đã về / còn thiếu*, chip **Còn thiếu** lọc ra đúng những dòng trống. Đủ rồi dock đổi thành **Sang Giọng** → ô ⑧ dừng chờ bạn **nạp file giọng** (mp3 + srt), rồi ⑨ đóng gói. Ô ⑦ còn lớp 2 tuỳ chọn — clip Veo — xem [Vẽ ảnh](../phan-a-studio/nhom-3-ve-anh.md).

> **Trước khi dán prompt đợt 2: tải bộ ảnh gốc về máy, nạp vào app**
>
> Studio cảnh báo thẳng: *“Chưa tải bộ ảnh gốc về máy — vẽ luôn thì mặt nhân vật sẽ đổi mỗi cảnh.”* Đây là lỗi im lặng nặng nhất của xưởng — vẽ đủ 100 cảnh rồi mới thấy mặt mỗi cảnh một kiểu.

---

## Nhớ trình tự

> **Đi qua cổng theo đúng thứ tự này**
>
> **① Ý tưởng → ② Tiêu đề + Thumbnail → ③ Dữ kiện → ④ Kịch bản → ⑤ Phân cảnh → (Làn ảnh, 1 lần/kênh) → ⑥ Dàn diễn viên → ⑦ Vẽ ảnh cảnh** — rồi ⑧ Giọng dừng một nhịp chờ bạn nạp file, ⑨ Đóng gói máy tự chạy.
>
> Càng chặn sớm càng rẻ: sửa một dòng tiêu đề ở ② tốn vài giây; để lọt tới ⑦ mới phát hiện thì dán lại cả loạt. Duyệt kỹ ở từng cổng — đó là toàn bộ vai trò đạo diễn của bạn.

### 🚧 Kẹt ở cổng nào thì làm gì

| Cổng | Dấu hiệu kẹt | Làm gì |
| --- | --- | --- |
| **② Tiêu đề** | KILL 2 lần vẫn không ưng | Đừng KILL lần 3. Sửa **ý tưởng** hoặc **khung tiêu đề** ở Cài đặt → Động cơ |
| **③ Dữ kiện** | Bảng toàn số chung chung, không có gì sốc | Chủ đề nhạt — **giết chủ đề**, về ①. Tiết kiệm cả buổi |
| **④ Kịch bản** | Đọc thấy nhạt mà không biết sửa gì | Đừng sửa từng câu. **Sửa theo góp ý** bằng một câu yêu cầu |
| **⑤ Phân cảnh** | Hộp vàng CẦN SỬA | Bấm Xem bản kiểm duyệt, đọc lý do, rồi quyết — đừng lờ |
| **⑥⑦ Vẽ ảnh** | Ảnh về không giống nhân vật | Chưa nạp bộ ảnh gốc vào app, hoặc đổi tên file — làm lại bước tải bộ gốc |
| **⑦ Vẽ ảnh** | Băng vàng *N nhân vật chưa có ảnh gốc* | Cảnh vẫn vẽ được; muốn mặt khớp thì **Về ô 6 nạp ảnh** rồi vẽ lại đúng những cảnh đó |
| **⑧ Giọng** | Dock đứng ở *Nạp giọng · chọn file trước* | Không phải lỗi — máy chờ bạn nạp `.mp3` + `.srt` (chọn `.srt` trước hay sau đều được, nạp cùng một lần). Quên `.srt` thì ô ⑨ chặn tải bằng hộp *Ảnh và phụ đề chưa khớp giọng* → **Về ô 8 nạp .srt** → Ráp lại |
| **Bất kỳ ô nào** | Muốn sửa nhỏ mà sợ chạy lại tốn | Bấm ô đó trên ray → **Sửa tay** (0 đồng). *Chạy lại* luôn ghi rõ **mất gì** trước khi bạn gật |

---

*Cập nhật: 2026-09-18*

Cập nhật lần cuối: 2026-09-18
