<!-- Nguồn: https://guide.rxstudio.vn/phan-a-studio/lam-video — tải bằng scripts/sync_guide.py, đừng sửa tay (sẽ bị ghi đè) -->

# Làm một video

Mọi thứ bắt đầu ở tab **Xưởng → Làm video**. Bạn gõ **chủ đề** vào thanh soạn *Video kế tiếp*, bấm nút tròn **▶**, rồi máy đi qua **ray 9 ô** ở cột trái — từ chủ đề, kịch bản, hình ảnh, cho tới gói CapCut. Suốt đường đi, **một nút xanh duy nhất** nằm ở thanh đáy màn (gọi là *dock*): tới lượt bạn làm gì, nút đó ghi đúng việc đó.

Trang này không dạy bấm nút. Trang này giải nghĩa các **NÚM CHỈNH** bạn nên đặt **trước khi** bấm chạy — vì mỗi núm quyết định video của bạn nhanh hay chậm, đẹp hay xấu, tốn ít hay tốn nhiều.

> **Đọc trang này khi nào**
>
> Lần đầu làm video: đọc hết một lượt rồi để **mặc định**. Khi đã quen và muốn video dài hơn, đẹp hơn, hoặc chạy nhanh hơn — quay lại đây chỉnh từng núm.

---

## 1. Ray 9 ô — video đi qua đâu

```
① Chủ đề → ② Tiêu đề + Thumbnail → ③ Research → ④ Kịch bản → ⑤ Chia cảnh
→ ⑥ Nhân vật + bối cảnh → ⑦ Cảnh → ⑧ Giọng → ⑨ Đóng gói
```

Ray nằm ở **cột trái**, dưới thẻ *Làm video*; mỗi ô một dòng, ô đang tới tô xanh, ô xong có dấu ✓ và **một dòng số đo** (ví dụ *78/78 ảnh*). Ray nói **thứ tự người đi**, không phải thứ tự máy chạy. Ô nào có **cổng duyệt** thì dây chuyền dừng chờ bạn — xem [Các cổng duyệt](../phan-a-studio/cong-duyet.md). Ô ⑥⑦ là chỗ bạn ra khỏi Studio để dán prompt vào app G-Labs — xem [Vẽ ảnh cảnh](../phan-a-studio/nhom-3-ve-anh.md). Bấm vào một ô **đã xong** trên ray = mở hộp **xem lại** ô đó (đọc từ đĩa, có nút *Sửa tay* / *Chạy lại · mất gì*).

> **Tài liệu cũ nói '4 nhóm NGHĨ · VIẾT · TẠO HÌNH · RÁP'**
>
> Thanh 4 nhóm đó **đã gỡ khỏi màn từ 04/08/2026** — vì ray nói “bước 7/9” mà thanh nói “nhóm 3/4”, hai hệ đếm trên cùng một màn làm người dùng rối. Giờ chỉ còn ray 9 ô.

---

## 2. Chạy dây chuyền — ba thao tác

Màn *Làm video* khi chưa có video dở là một **thanh soạn** tên *Video kế tiếp*: một ô gõ chủ đề, một hàng chip (*5 phút · nhịp ~5s · giọng: nạp file của bạn · nâng cao*) và **nút tròn ▶** bên phải.

1. Gõ **Chủ đề** vào ô — ví dụ *“Vì sao đế chế La Mã sụp đổ”* — hoặc lấy một dòng từ **Lộ trình** (kho Tìm Niche tự đổ). Để **trống** thì máy tự **gợi ý** chủ đề từ kho của kênh (ô ① sẽ hỏi bạn chọn).
2. Bấm chip **5 phút** để đổi **thời lượng**; chip **nhịp ~5s** là nhịp hình (mục 3).
3. Bấm **▶**. Nếu bảng kiểm bên dưới còn mục **CHẶN**, nút mờ và ghi *“1 chặn — sửa rồi mới chạy”*.

Sau khi bấm, Studio chạy từng ô và **dừng ở từng cổng** để bạn duyệt. Bạn không mất kiểm soát — máy làm nặng, bạn gật đầu. Nút duyệt của mỗi cổng nằm ở **dock** (thanh đáy): *Bước N/9 · tới lượt bạn … · đã tiêu $X* rồi một nút xanh.

![Màn Làm video: thanh soạn Video kế tiếp với ô chủ đề, hàng chip, nút tròn chạy; bên dưới là bảng Kiểm trước khi chạy 7 mục](../shots/10-xuong-lam-video.png)

Xưởng → Làm video — thanh soạn Video kế tiếp (ô chủ đề · chip thời lượng, nhịp, giọng, nâng cao · nút tròn ▶) và bảng KIỂM TRƯỚC KHI CHẠY nằm ngay dưới, 3 mức OK · NHẮC · CHẶN.

### Kiểm trước khi chạy — 7 mục, 3 mức

Bảng **KIỂM TRƯỚC KHI CHẠY** luôn hiện dưới thanh soạn (không phải chỉ khi thiếu). Góc phải đếm *N OK · N NHẮC · N CHẶN*. Chỉ **CHẶN** mới giữ nút ▶ lại; **NHẮC** là cho biết, vẫn chạy được. Mỗi dòng thiếu có nút sửa ngay tại chỗ.

| Mục | Ý nghĩa | Mức khi thiếu | Sửa ở đâu |
| --- | --- | --- | --- |
| **Hồ sơ kênh** (Giọng · Angle · Chất vẽ) | Kênh đã dựng xong chưa | CHẶN | [Tạo & định vị kênh](../phan-a-studio/tao-kenh-dinh-vi.md) |
| **Nhân vật dẫn chuyện** | Chưa có thì kênh vẫn chạy, nhưng mỗi video máy tự nghĩ người dẫn mới | NHẮC | nút *Thêm nhân vật* — [Nhân vật & Mascot](../phan-a-studio/nhan-vat-mascot.md) |
| **Font thương hiệu** | Font chữ cho thumbnail + chữ nhấn | NHẮC | Cài đặt → Hình & Giọng → Brand kit |
| **Giọng đọc** | *File bạn nạp (mp3 + srt)* — dây chuyền sẽ dừng ở ô ⑧ chờ bạn nạp | OK | Cài đặt → Hình & Giọng → Giọng |
| **Cách tạo ảnh** | Làn vẽ ảnh — *G-Labs 0 đồng* (bạn dán prompt vào app, thả ảnh về) | CHẶN nếu chưa chọn | Cổng chọn làn — hỏi 1 lần cho cả kênh |
| **Vẽ ảnh 0 đồng** | Nhắc: tới bước ảnh Studio xuất prompt → bạn dán vào app G-Labs → nạp ảnh về. Không cần bật app từ bây giờ | OK | — |
| **Kho chủ đề** | Trống thì gõ chủ đề vào ô trên, hoặc **Mở Lộ trình** (kho Tìm Niche tự đổ, bấm Chốt). Kênh chưa qua Tìm Niche thì *Thêm chủ đề tay* | CHẶN nếu trống *và* ô chủ đề trống | Tab Xưởng → Chiến lược (Lộ trình) |

### Chọn giọng đọc trước

Vào **Cài đặt → Hình & Giọng → Giọng** chọn nguồn **trước khi** chạy. Có **2 nguồn**:

| Nguồn | Hợp với | Ghi chú |
| --- | --- | --- |
| **Nạp file của bạn** *(mặc định — đường chính)* | mọi kênh | Tự thu, hoặc tạo ở ElevenLabs / LarVoice rồi nạp `.mp3` + `.srt` ở **ô ⑧** của lượt |
| **ElevenLabs** *(gập trong Nâng cao)* | muốn Studio tự đọc | Cần key ElevenLabs. Vimix và “máy đọc thử” đã gỡ 16/09/2026 |

> **Nạp file của bạn — nhớ nạp kèm file phụ đề**
>
> Khi bạn tự tải file giọng lên, Studio **không biết câu nào ở giây thứ mấy** nên phải ước theo độ dài câu. Video 30 phút lệch khoảng **1 giây** ở đoạn cuối — với video kể chuyện thì thường chấp nhận được.
>
> Cách chữa **0 đồng**: tải kèm **file phụ đề `.srt`** của giọng đó. Studio sẽ canh theo mốc thật. Chi tiết ở [Giọng đọc & mốc thời gian](../phan-a-studio/giong-doc-moc-gio.md).

---

## 3. Nhịp hình — núm chính điều khiển số cảnh

**Nhịp hình** là núm quan trọng nhất. Nó là **số giây tối đa cho mỗi cảnh**.

Cơ chế: khi một đoạn thoại đọc **dài hơn** ngưỡng nhịp hình, máy **tự tách** đoạn đó thành **nhiều cảnh** — **cùng bối cảnh** nhưng **khác góc máy**. Nhờ vậy video luôn có hình mới, mắt người xem không chán. Đây là cách chống **hiệu ứng slideshow** (một ảnh đứng yên đọc mãi như trình chiếu).

Số cảnh: để **trống** = máy **tự tính** theo nhịp hình. Nhịp hình mới là núm bạn chỉnh, còn số cảnh là **kết quả**. Một video dài có **200–400 cảnh** là chuyện bình thường, không phải lỗi.

| Núm | Ý nghĩa | Mẹo đặt |
| --- | --- | --- |
| **Nhịp hình** | Số giây tối đa mỗi cảnh | Nhỏ (3–5 giây) = đổi hình nhanh, sống động, nhiều ảnh phải vẽ. Lớn (8–10 giây) = ít cảnh, đỡ công dán, nhưng dễ trôi chậm. |
| **Số cảnh** *(trong Nâng cao)* | Tổng số cảnh của video | **Để trống** — cứ để máy tính từ nhịp hình. Chỉ điền tay khi bạn có lý do rõ ràng. |

> **Nhịp hình nhỏ = nhiều cảnh = nhiều ảnh phải dán**
>
> Đặt nhịp hình càng nhỏ, video càng sống động nhưng số ảnh phải vẽ càng nhiều → dán prompt lâu hơn. Với người mới, cứ để **mặc định** rồi xem kết quả trước khi vặn.

---

## 4. Nâng cao — người mới không đụng

Chip **nâng cao** trên thanh soạn mở khối gấp: Số cảnh · Auto (tự qua cổng) · Render `.mp4` · Số luồng song song. Bộ mặc định đã đúng cho video đầu. Chỉ mở khi bạn biết mình muốn đổi gì.

> **Số luồng không còn quyết định tốc độ vẽ ảnh**
>
> Tài liệu cũ dành cả mục cho *“Số luồng song song — trần webhook 6-10”*. Đường webhook đã bỏ; ảnh cảnh vẽ bằng cách **dán prompt vào app G-Labs** và app tự bung ~100 luồng (mỗi tài khoản Google ≈ 10). Núm này giờ chỉ còn ý nghĩa với làn API trả tiền — người mới bỏ qua.

---

## 5. Soi ảnh hỏng — bằng mắt, 0 đồng

Ở làn G-Labs, Studio **không** tự soi ảnh (ảnh vẽ ngoài app, máy không nhìn từng tấm). Việc soi là của bạn, và nó rẻ: ô ⑦ hiện **từng cảnh một dòng** — ảnh nhỏ · câu lời · bối cảnh · độ dài. Lướt một lượt là bắt được ảnh hỏng nặng (mặt méo, chữ sai, lạc chất vẽ).

Ảnh hỏng thì **không vẽ lại cả lượt**: bấm biểu tượng ở cuối dòng cảnh đó → *nạp ảnh khác* hoặc *vẽ lại cảnh lẻ* (copy đúng prompt cảnh đó, dán vào app, thả về). Nhìn cả bộ mà **mặt nhân vật mỗi cảnh một kiểu** thì lỗi không ở cảnh — là bộ ảnh gốc chưa nạp vào app (xem [Vẽ ảnh cảnh](../phan-a-studio/nhom-3-ve-anh.md)).

> **Tài liệu cũ có mục 'QC ảnh — Soi nhanh / Soi kỹ'**
>
> Hai nút đó thuộc **làn API** (máy vẽ hộ rồi tự soi bằng key Claude nhìn ảnh). Làn G-Labs không có bước này — và đó là làn mặc định cho người mới.

---

## 6. Đầu ra — dự án CapCut xếp sẵn

Ô ⑨ Đóng gói: Studio dựng hẳn một **dự án CapCut hoàn chỉnh** — timeline đã xếp sẵn ảnh đúng thứ tự, giọng đã khớp, phụ đề canh giờ, tiếng động đúng chỗ, clip Veo (nếu có) nằm lằn 2. Nút xanh ở dock ghi **Tải dự án CapCut · N MB**; tải về, bấm đúp một file cài, mở CapCut là thấy dự án nằm trong danh sách.

Toàn bộ bước này — kèm cách xử khi trục trặc — nằm ở trang riêng: [**Bước cuối: dự án CapCut**](../phan-a-studio/buoc-cuoi-capcut.md).

---

## Bộ núm khuyên dùng cho người mới

> **Cứ đặt như thế này cho video đầu tiên**
>
> - **Thời lượng:** 8-10 phút cho video đầu — đủ để thấy trọn 9 ô, chưa đủ để nản ở khâu dán ảnh
> - **Nhịp hình:** để **mặc định**
> - **Nâng cao:** không mở
> - **Giọng:** **Nạp file của bạn** (`.mp3` + `.srt`) — video đầu cũng vậy (tạo nhanh một bản ở ElevenLabs miễn phí là đủ); nạp ở ô ⑧ khi dây chuyền dừng chờ
> - **Cách tạo ảnh:** làn **G-Labs (0đ)** — chọn 1 lần ở cổng, cả kênh dùng
> - **Clip Veo:** video đầu **chưa làm** — ảnh tĩnh + zoom chậm là đủ; Veo là lớp thêm ở ô ⑦ cho video sau
> - **Soi ảnh:** tự nhìn danh sách cảnh ở ô ⑦
> - **Đầu ra:** tải **dự án CapCut** rồi bấm đúp file cài
>
> Chạy xong một lượt, xem kết quả, rồi mới vặn từng núm một. Đổi **một** thứ mỗi lần để biết núm nào ảnh hưởng gì.

---

*Cập nhật: 2026-09-18*

Cập nhật lần cuối: 2026-09-18
