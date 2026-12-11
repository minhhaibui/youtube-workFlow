<!-- Nguồn: https://guide.rxstudio.vn/phan-a-studio/giong-doc-moc-gio — tải bằng scripts/sync_guide.py, đừng sửa tay (sẽ bị ghi đè) -->

# Giọng đọc & mốc thời gian

Trang này lo hai việc dính chặt vào nhau:

1. **Chọn giọng** — ai đọc kịch bản của bạn.
2. **Mốc thời gian** — làm sao ảnh xuất hiện đúng lúc giọng đọc tới câu đó.

Việc thứ hai ít người biết, nhưng nó quyết định video của bạn trông **chuyên nghiệp** hay **lệch pha**.

---

## 1. Hai nguồn giọng — chọn ở Cài đặt → Hình & Giọng

| Nguồn | Hợp với | Có mốc thật? |
| --- | --- | --- |
| **Nạp file của bạn** *(mặc định, đường chính)* | mọi kênh — tự thu, hoặc tạo ở ElevenLabs / LarVoice / công cụ nào cũng được rồi tải `.mp3` lên | ⚠️ **tải kèm `.srt`** — xem mục 3 |
| **ElevenLabs** *(Nâng cao, cần key)* | muốn Studio tự đọc từng cảnh bằng giọng ElevenLabs — Anh hoặc Việt | ✅ tự có |

> **Từ 16/09/2026 chỉ còn hai nguồn — một đường duy nhất cho người mới**
>
> Trước đó Studio từng có 5 nguồn (30/07 gọn còn 3: Tải giọng · Vimix · Để máy đọc thử). Đi bộ thật với người mới cho thấy ba nút vẫn là rối: chọn nhầm “máy đọc thử” là video ra giọng Gemini đọc từng cảnh, nghe như đọc danh sách. Nay **Vimix, LarVoice và máy đọc thử đã gỡ** khỏi Studio. Bạn tạo giọng ở đâu cũng được — chỉ cần **`.mp3` + `.srt`** rồi nộp vào **Tải giọng của bạn**. ElevenLabs là tuỳ chọn trong Nâng cao cho người đã có key.

> **Chọn nhanh cho người mới**
>
> - **Kênh Việt** → tạo giọng ở LarVoice / ElevenLabs (ngoài), tải `.mp3` + `.srt` → nguồn **Nạp file của bạn**, nạp ở ô ⑧.
> - **Kênh Anh** → tạo ở ElevenLabs (ngoài) rồi tải lên; hoặc dán key ElevenLabs ở Nâng cao để Studio tự đọc.
> - **Video 1 muốn thấy hình trước khi có giọng thật** → vẫn phải có file: tạo nhanh một bản ở ElevenLabs bản miễn phí là đủ.
>
> Nạp giọng lên **luôn kèm `.srt`** — không thì ảnh trôi (mục 2).

![Màn Giọng đọc trong Cài đặt: thẻ trạng thái giọng của video đang làm, nút Mở Xưởng và ngăn Nâng cao chọn nguồn](../shots/14-giong-doc.png)

Cài đặt → Hình & Giọng → Giọng đọc chỉ để xem trạng thái và chọn nguồn. Không có ô nạp file ở đây (từ 17/09/2026) — file nạp ở ô ⑧ trong Xưởng.

### Ô ⑧ trong lượt — chỗ bạn thật sự nạp file

Cài đặt chỉ **chọn nguồn**. File giọng của **từng video** nạp ở **ô ⑧ Giọng** trên ray: khi ảnh cảnh đủ, dây chuyền dừng, dock ghi *tới lượt bạn — Nạp file*. Ô ⑧ có ba động tác:

| Động tác | Trên màn |
| --- | --- |
| **Chép lời thoại** | nút trong thẻ — chép đúng phần đọc (không kèm ghi chú kỹ thuật), dán vào công cụ tạo giọng |
| **Nạp file** `.mp3` + `.srt` | hai ô chọn tệp; chọn `.srt` **trước hay sau** file giọng đều được — Studio nạp cùng một lần khi bấm **Nạp giọng** ở dock. Nạp xong hiện độ dài file đo thật và *kèm .srt N mốc* |
| **Sang Đóng gói** | nút xanh ở dock; *Nạp file khác* nếu muốn đổi (đổi file giọng thì `.srt` cũ tự gỡ — Studio nói rõ, nạp lại `.srt` mới) |

**Giọng máy (ElevenLabs)** nằm gập trong *Nâng cao* của ô ⑧ và **không tự chạy** — bạn phải bấm, có báo giá, tốn key của bạn. Người mới đi đường nạp file.

Quên `.srt` thì tới ô ⑨ Studio chặn nút tải bằng hộp đỏ **“Ảnh và phụ đề chưa khớp giọng”** (kèm số cảnh khớp) → bấm **Về ô 8 nạp .srt** → nạp → **Ráp lại**. Bấm ô ⑧ trên ray cũng mở lại được thẻ này khi video chưa Xong.

### Bài dài hơn trần thì sao? (ElevenLabs)

ElevenLabs nhận một lượt đọc có trần ký tự. Bài 30-40 phút vượt trần.

Studio **tự xử**: cắt bài thành 2-3 khúc **đúng ranh giới cảnh**, gọi từng khúc, rồi **ghép lại thành một file giọng liền**. Bạn không phải làm gì.

> **Cắt khúc nhưng giọng vẫn liền mạch**
>
> Chỉ cắt 2-3 chỗ, và cắt đúng chỗ vốn đã có nhịp nghỉ giữa hai cảnh — tai không bắt được mối nối.
>
> Đây khác hẳn kiểu **đọc từng cảnh** (300+ khúc): đọc từng cảnh thì mỗi cảnh giọng reset về trung tính, nghe như đọc danh sách.

Riêng một trường hợp Studio **không tự xử** mà báo lỗi: khi **một cảnh đơn lẻ** dài hơn cả trần. Lúc đó nó nói rõ cảnh số mấy — bạn vào cổng Phân cảnh tách cảnh đó ra rồi chạy lại. Studio cố tình **không tự cắt giữa câu**, vì cắt giữa câu thì giọng gãy mà bạn không hiểu vì sao.

## 2. Mốc thời gian — vì sao ảnh trôi trước giọng

Ảnh phải xuất hiện **đúng lúc giọng đọc tới câu đó**. Studio có hai cách biết câu nào ở giây thứ mấy:

|  | Cách | Giống như |
| --- | --- | --- |
| ✅ **Đo** | Có bảng mốc: câu 1 từ 0,00s đến 3,42s… | Cân từng ký thịt |
| ⚠️ **Nhẩm** | Đếm chữ mỗi câu rồi chia đều theo tốc độ trung bình | Nhìn miếng thịt rồi *đoán* “chắc 1 ký” |

**Vấn đề của cách nhẩm: sai số CỘNG DỒN.**

Người đọc không đọc đều — gặp con số, tên riêng, dấu chấm lửng thì chậm hẳn. Mỗi câu lệch nửa giây, 300 câu cộng lại thành nhiều giây.

Đo thật trên một video 29,7 phút (bằng thước ĐẾM TỪ cũ — nay đã đổi, xem ô dưới):

| Mốc video | Ảnh đi trước giọng |
| --- | --- |
| 10% | +0,4 giây |
| 33% | +1,2 giây ← bắt đầu thấy được |
| 50% | +2,0 giây |
| 90% | **+3,1 giây** |

> **Phụ đề, tiếng động, chữ nhấn cũng lệch y hệt**
>
> Tất cả cùng đọc **một bảng giờ**. Bảng sai thì sai hết — kể cả file phụ đề bạn nhập vào CapCut.

---

## 3. Khi bạn tự tải file giọng lên

Đây là trường hợp **duy nhất** Studio không tự có mốc — vì file giọng đến từ ngoài, không phải máy đọc.

Studio thử **ba cách, rẻ trước**:

|  | Cách | Giá | Bạn cần làm gì |
| --- | --- | --- | --- |
| ① | **Bạn tải kèm file phụ đề `.srt`** | **0 đồng** | Tải lên cùng file giọng (ô **Kèm .srt** ở ô ⑧) — **đường chuẩn**, lấy `.srt` từ CapCut (xem khung dưới) |
| ② | **Mốc đã dò lần trước** | **0 đồng** | Không cần làm gì — Studio nhớ |
| ③ | **Máy nghe lại file rồi dò mốc** | ~$0,006/phút | Chỉ có ở **bản chạy trên máy** khi tự cài `STT_API_KEY` vào `.env`. Bản web **không có** — không cần, vì cách ① đã chính xác hơn |

Thiếu `.srt` → Studio **vẫn chạy**, canh bằng nhẩm và **báo rõ trên màn hình** (xem mục 4). Ô ⑧ ghi sẵn hai đường này ngay dưới ô thả file.

> **Cách ① — đường 0 đồng, làm bằng CapCut**
>
> **ElevenLabs Text-to-Speech không xuất `.srt`** (chỉ Scribe — Speech to Text — trong cùng tài khoản mới có). Đường 0 đồng chắc ăn:
>
> 1. Tạo giọng ở ElevenLabs → tải **mp3**.
> 2. Mở CapCut → kéo mp3 vào → **Phụ đề tự động** (Auto captions) → xong bấm **xuất phụ đề → .srt**.
> 3. Ở ô ⑧: thả mp3 vào **Thả file giọng**, thả `.srt` vào **Kèm .srt** → ô đổi xanh *“đã nạp .srt · N mốc”*, nhãn thẻ thành **Có giọng + phụ đề**.
>
> Studio khớp `.srt` với kịch bản theo **vị trí ký tự** của cả bài (chấp nhận lệch tổng ≤20%, tự neo lại mỗi 14 ký tự trong cửa sổ 120) — nên `.srt` của CapCut cắt câu ngắn thế nào cũng dùng tốt, càng mịn càng hay.

### Cách ② — chống tính tiền hai lần

Nếu đã dò mốc cho một file giọng rồi, **chạy lại lượt sẽ không tính tiền lần nữa**. Studio nhận ra đúng file đó và dùng lại mốc cũ.

Nó nhận diện bằng **kích thước + độ dài** của chính file giọng, không phải theo ngày giờ sửa file — nên copy file sang chỗ khác, tải lại lên, vẫn nhận ra.

### Cách ③ — máy nghe lại chính xác tới đâu

**Không 100%** — nhưng quan trọng hơn là **lệch kiểu gì**:

|  | Ước theo độ dài câu | Máy dò mốc |
| --- | --- | --- |
| **Có cộng dồn không** | **CÓ** — càng cuối càng lệch | **KHÔNG** — câu nào sai câu đó |
| Cuối video 30 phút | khoảng **1 giây** | vẫn ~**0,2 giây** |

> **Không có .srt thì lệch bao nhiêu — con số thật**
>
> Studio đo độ dài câu bằng **số chữ cái**, không phải số từ. Nghe nhỏ nhưng khác nhiều: với tiếng Anh, `a` và `extraordinarily` đều là **một từ** dù chênh chục lần thời gian đọc.
>
> Đo trên video thật: đổi cách đo này làm độ lệch cuối bài **giảm 66%** — từ ~3 giây xuống còn khoảng **1 giây** cho video 30 phút.
>
> Một giây với video kể chuyện thì **gần như không ai nhận ra**. Nên: có `.srt` thì tốt nhất, không có cũng dùng được.

Với video faceless (không cần khớp khẩu hình), mắt người bắt đầu thấy lệch ở khoảng **0,5-1 giây** — nên 0,2 giây nằm **dưới ngưỡng nhìn thấy**.

Lý do máy dò chính xác hơn bạn tưởng: nó **không đoán mò** — nó đã có sẵn kịch bản, việc của nó chỉ là căn chữ đã biết vào tiếng đã có. Giống như có sẵn lời bài hát trong tay, chỉ cần bấm đồng hồ.

> **Ba chỗ máy dò kém đi**
>
> | Tình huống | Hậu quả |
> | --- | --- |
> | File giọng **đã trộn nhạc nền** | dò kém hẳn — hãy tải file giọng khô |
> | **Sửa kịch bản sau khi thu** (đọc một đằng, chữ một nẻo) | Studio **từ chối** ghép và quay về nhẩm, có báo |
> | Giọng nuốt chữ, đọc quá nhanh | mốc rung ±0,5 giây |

---

## 4. Studio luôn nói cho bạn biết nó đang dùng cách nào

Ở màn hình cuối ([Bước cuối: dự án CapCut](../phan-a-studio/buoc-cuoi-capcut.md)) có một dòng:

| Dòng **Kiểm** ở thẻ Gói CapCut | Nghĩa là |
| --- | --- |
| **mốc ảnh ↔ giọng · đo thật từ mốc giọng** (xanh) | ✅ Yên tâm |
| **mốc ảnh ↔ giọng · đo thật từng file giọng** (xanh) | ✅ Yên tâm |
| **Ảnh có thể không khớp giọng — đang canh bằng nhẩm** (cam) | Xem lại mục 3 |
| …**có mốc nhưng không khớp kịch bản** (cam) | Kịch bản đã sửa sau khi thu → thu lại hoặc tải đúng bản |

> **Vì sao Studio phải khai chuyện này ra**
>
> Trước ngày 01/08/2026, Studio **biết** mình đang nhẩm nhưng **không màn nào nói**. Kết quả: người dùng dựng xong cả video 30 phút mới phát hiện ảnh trôi — lúc đó đã mất công cả buổi.
>
> Nguyên tắc: **máy biết thì máy phải khai.** Lỗi âm thầm nguy hơn lỗi ồn ào, vì lỗi ồn thì bạn sửa được ngay.

---

## Tóm tắt

> **Ba câu để nhớ**
>
> 1. Mặc định là **Nạp file của bạn** — tạo giọng ở đâu cũng được (ElevenLabs, LarVoice…), miễn có `.mp3` + `.srt`. Trong Studio chỉ còn hai nguồn: Nạp file của bạn · ElevenLabs (Nâng cao).
> 2. Tự tải giọng lên thì **tải kèm file `.srt`** — 0 đồng mà chính xác nhất.
> 3. Trước khi tải dự án CapCut, **liếc dòng Kiểm · mốc ảnh ↔ giọng** ở thẻ Gói CapCut. Thấy màu cam thì xử trước, đừng dựng xong mới phát hiện.

---

*Cập nhật: 2026-09-18*

Cập nhật lần cuối: 2026-09-18
