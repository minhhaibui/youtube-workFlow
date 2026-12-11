<!-- Nguồn: https://guide.rxstudio.vn/phan-a-studio/buoc-cuoi-capcut — tải bằng scripts/sync_guide.py, đừng sửa tay (sẽ bị ghi đè) -->

# Bước cuối: dự án CapCut

Tới đây Studio đã gom xong **mọi nguyên liệu**: ảnh từng cảnh, clip Veo (nếu có), giọng đọc, phụ đề, tiếng động, nhạc nền, thumbnail. Việc cuối là **đưa tất cả sang CapCut** để bạn ráp nốt rồi đăng.

> **Studio KHÔNG đưa bạn một đống file rời**
>
> Studio dựng hẳn một **dự án CapCut hoàn chỉnh** — timeline đã xếp sẵn: ảnh đúng thứ tự, đúng thời lượng, giọng đã khớp, phụ đề đã canh giờ, tiếng động đã đặt đúng chỗ. Bạn mở CapCut ra là thấy dự án nằm sẵn trong danh sách, không phải kéo thả gì cả.

---

## 1. Ô ⑨ Đóng gói — hai thẻ, một nút

Ô ⑨ có **hai thẻ** xếp dọc. Thẻ trên là **Nhạc nền** (mục 5). Thẻ dưới là **Gói CapCut** — Studio **khoe thành phẩm** để bạn biết mình sắp nhận gì:

| Dòng trên thẻ Gói CapCut | Nghĩa là |
| --- | --- |
| **Hình** · *78 cảnh xếp đúng thứ tự, đúng thời lượng · N chuyển cảnh* | Ảnh đã xếp; có clip Veo thì ghi thêm *N clip lằn 2* |
| **Tiếng** · *1 đoạn giọng cắt khớp từng cảnh · N tiếng động · N bỏ vì quá dày · N âm sinh mới* | Giọng đã khớp; tiếng động đặt đúng chỗ, chỗ dày quá thì máy tự bỏ |
| **Chữ** · *N dòng phụ đề · N chữ nhấn* | Phụ đề canh giờ. **Chữ nhấn mặc định TẮT** từ 17/09 — bật lại trong Cài đặt nếu kênh cần |
| **Nhạc** · *4 đoạn nghiêm → cú lật → căng → nghiêm · dưới giọng 8 LUFS* | Nhạc xếp theo cảm xúc từng đoạn, tự hạ khi có lời |
| **Kiểm** · *độ dài 6:15 · mốc ảnh ↔ giọng · đo thật từ mốc giọng* | Dòng quan trọng nhất — mục 2 giải thích |

Kèm **ảnh cảnh mở đầu** để bạn liếc chất hình, nút **Nghe thử 10 giây** (giọng + nhạc + tiếng đã trộn) và **Tự chấm video** (máy soi độ dài, mốc ảnh ↔ giọng, dấu vân tay AI). Góc phải thẻ: **Ráp lại** và huy hiệu *Đã xuất lúc …*. Muốn tải lại gói của **video cũ** (sau khi đã làm video khác): tab **Kênh → Lịch sử**, mở phiên đó → **Tải gói CapCut · lượt này** / **Tải bộ rời · lượt này**, kèm thumbnail + tiêu đề để nhận ra đúng video.

Nút xanh duy nhất ở dock: **Tải dự án CapCut · N MB**; cạnh nó là **Xong video này**. Ai không dùng CapCut mở dòng gập *Không dùng CapCut? Tải bộ nguyên liệu rời*.

Gói CapCut22 cảnh · 1:37 · 62 MB · timeline xếp sẵn · Ráp lại · Đã xuất lúc 17:45ảnh cảnh mở đầuHình · 22 cảnh đúng thứ tự, đúng thời lượng · 2 clip Veo lằn 2Tiếng · 1 đoạn giọng cắt khớp từng cảnh · 8 tiếng độngChữ · 22 dòng phụ đề · Nhạc · 4 đoạn theo cảm xúcKiểm · độ dài 1:37 · mốc ảnh ↔ giọng — đo thật từ mốc giọng2 việc nên biết3 tiếng động chưa có trong kho — những cảnh đó sẽ im lặngTải dự án CapCut · 77 MB← nút xanh ở dock, dung lượng ghi sẵn

Thẻ Gói CapCut ở ô ⑨ — khoe thành phẩm trước, cảnh báo sau, nút xanh ở dock.

> **Nếu dòng Kiểm hiện màu cam thay vì xanh**
>
> Nghĩa là đang canh bằng **nhẩm**, không phải đo thật — đọc tiếp mục 2.

---

## 2. Dòng “Kiểm · mốc ảnh ↔ giọng” — đọc kỹ dòng này

Đây là dòng quan trọng nhất màn hình, và là thứ **mới có từ 1/8/2026** (tài liệu cũ gọi là *⏱️ Ảnh khớp giọng*).

Ảnh trong video phải xuất hiện **đúng lúc giọng đọc tới câu đó**. Studio có hai cách biết câu nào ở giây thứ mấy:

|  | Cách | Kết quả |
| --- | --- | --- |
| ✅ | **Đo thật** — có bảng mốc thời gian của giọng | Ảnh khớp giọng suốt video |
| ⚠️ | **Nhẩm** — đếm chữ rồi chia đều | **Ảnh trôi dần**, càng về cuối càng lệch |

Nếu Studio đang **nhẩm**, dòng Kiểm chuyển cam kèm nút **“Vì sao?”**:

> **Ảnh có thể không khớp giọng** — đang canh bằng nhẩm theo số chữ

> **Vì sao 'nhẩm' lại hỏng**
>
> Người đọc không đọc đều — gặp con số, tên riêng, dấu chấm lửng thì chậm hẳn. Sai số **cộng dồn**, nên càng về cuối càng rõ: video 30 phút lệch khoảng **1 giây** ở đoạn cuối.
>
> Với video kể chuyện, mức đó **thường không ai nhận ra**. Muốn khớp hẳn thì tải kèm file phụ đề — xem [Giọng đọc & mốc thời gian](../phan-a-studio/giong-doc-moc-gio.md).
>
> Phụ đề, tiếng động và chữ nhấn **cũng lệch y hệt** — vì tất cả cùng đọc một bảng giờ.

**Cách để luôn được “đo thật”:**

| Bạn dùng giọng gì | Có mốc thật không |
| --- | --- |
| Studio tự đọc (ElevenLabs — Nâng cao) | ✅ **Tự động có** — nhà cung cấp trả kèm bảng mốc |
| Bạn tự tải file giọng lên | Cần **tải kèm file phụ đề `.srt`**, hoặc bật tính năng dò mốc |

Chi tiết ở [Giọng đọc & mốc thời gian](../phan-a-studio/giong-doc-moc-gio.md).

---

## 3. Tải và cài — 3 bước

Bấm nút xanh **Tải dự án CapCut · N MB** ở dock. Dung lượng ghi sẵn (thường vài chục tới hơn trăm MB) để bạn biết trước.

Tải xong, làm đúng 3 bước:

```
1. Giải nén thư mục vừa tải        (ra Desktop cũng được)
2. ĐÓNG HẲN CapCut nếu đang mở     ← bước hay bị quên nhất
3. Bấm đúp  CAI-VAO-CAPCUT.bat     → mở CapCut là thấy dự án
```

> **Bước 2 quan trọng — đóng hẳn CapCut**
>
> CapCut đang mở thì nó **giữ file** danh sách dự án. Cài lúc đó, dự án mới có thể không hiện ra, hoặc hiện rồi biến mất khi bạn tắt CapCut. Đóng hẳn (không phải thu nhỏ) rồi mới bấm file cài.

> **Windows hiện bảng xanh 'Windows protected your PC'?**
>
> Bình thường — Windows cảnh báo với mọi file `.bat` tải từ mạng, không phải vì file có vấn đề.
>
> Bấm **More info** → **Run anyway**.
>
> File cài này **chỉ chép thư mục dự án vào chỗ CapCut đọc**, không đụng gì khác trên máy bạn.

Cài xong, **thư mục giải nén xoá được** — ảnh và tiếng đã nằm trong dự án CapCut rồi.

### Nếu bạn dùng Mac

Chưa có file cài tự động. Chép tay cả thư mục (trừ 2 file `.bat` và `.txt`) vào:

```
~/Movies/CapCut/User Data/Projects/com.lveditor.draft/
```

Rồi mở `draft_content.json` bằng trình soạn thảo, thay đoạn đánh dấu đường dẫn media bằng đường dẫn thật tới thư mục `media/`. Hướng dẫn chi tiết nằm trong file `HUONG-DAN.txt` kèm theo gói.

---

## 4. Nếu bạn chạy Studio trên máy mình

Bản chạy trên máy (không phải bản web) thì **không cần tải gì cả** — Studio ghi thẳng vào ổ dự án CapCut. Nút xanh sẽ đổi thành **Mở trong CapCut**.

> **Ghi đè là mất việc**
>
> Nếu dự án đã có trong CapCut và bạn **đã sửa tay** (cắt bớt cảnh, chỉnh chữ, thêm nhạc), xuất lại là **xoá sạch phần sửa đó**. Studio có hỏi lại trước khi ghi đè — đọc kỹ câu hỏi, đừng bấm cho nhanh.

Bản trên máy còn có thêm một đường nữa: **dựng thẳng ra file `.mp4` hoàn chỉnh** (đã bake chữ nổi + giọng + tiếng động), đăng luôn không cần CapCut. Nút đó nằm ở dạng link nhỏ dưới nút xanh. Bản web không làm được việc này vì quá nặng cho máy chủ dùng chung.

---

## 5. Thẻ Nhạc nền + khối cảnh báo

Thẻ **Nhạc nền** (thẻ trên của ô ⑨): máy đọc cảm xúc từng đoạn của kịch bản (*nghiêm → cú lật → căng → nghiêm*), xếp bài theo đoạn, đặt **−24 dB dưới giọng, tự hạ khi có lời**. Ba đường lấy nhạc:

| Đường | Làm gì | Tiền |
| --- | --- | --- |
| **Nạp nhạc riêng** | `.mp3 · .wav · .m4a` — nhạc bạn tự tạo (Suno) hoặc nhạc CC0 | 0 đồng |
| **Để bài máy gợi ý cho Suno** | Studio viết sẵn mô tả từng loại nhạc, bạn dán vào Suno của bạn | 0 đồng (tài khoản Suno riêng) |
| **Sinh thêm** | máy sinh bài cho một cảm xúc còn thiếu | ~0,8 USD/mood — có báo giá |

Mỗi bài có ô chọn cảm xúc và **Dùng cho cả video**; muốn video không nhạc thì **Tắt nhạc**.

Dưới thẻ Gói CapCut, Studio liệt kê những thứ **nên biết trước khi dựng**. Mỗi dòng kèm một nút xử ngay:

| Cảnh báo | Nghĩa là | Làm gì |
| --- | --- | --- |
| **Ảnh có thể không khớp giọng** | Đang canh bằng nhẩm | Bấm “Vì sao?” — xem mục 2 |
| **N tiếng động chưa có trong kho** | Những cảnh đó sẽ im lặng | Xem danh sách; im lặng còn hơn thay bừa |
| **N clip Veo mới — Ráp lại** | Bạn nạp clip sau lần xuất gói | Bấm **Ráp lại** → huy hiệu *Xuất lại · N clip mới* |
| **Chưa có nhạc nền** | Video sẽ hơi trống | Thẻ Nhạc nền ở ngay trên |

> **Nhạc nạp riêng phải là nhạc bạn có quyền dùng**
>
> Nhạc tự tạo bằng Suno (tài khoản của bạn) thì yên tâm. Nhạc tải từ mạng chỉ dùng loại **CC0** (miễn phí hoàn toàn, cho phép phát tán lại). Pixabay đã bỏ CC0 từ 2019 và **cấm phát tán lại file** — không dùng được. Dùng nhạc sai giấy phép là ăn bản quyền, mất tiền quảng cáo của cả video.

---

## 6. Ráp nốt trong CapCut — phần của bạn

Studio giao cho bạn một timeline đã xếp đúng. Việc còn lại là **thêm chất riêng**:

| Nên làm | Vì sao |
| --- | --- |
| Nghe lại **30 giây đầu** | Đây là chỗ quyết định người xem ở lại hay bỏ đi |
| Chỉnh **nhịp cắt** vài chỗ | Máy cắt đều tay; tai người thích có chỗ nhanh chỗ chậm |
| Nghe lại **nhạc nền** ở chỗ đổi cảm xúc | Máy xếp theo đoạn, nhưng chỗ chuyển tai người nghe tinh hơn |
| Bật **tiếng clip Veo** ở cảnh nào cần | Mặc định clip tắt tiếng để giọng đọc là trục chính |
| Xem lướt **toàn bộ ảnh** | Bắt cảnh lạc tông mà máy soi sót |

> **Vì sao khâu cuối để bạn tự làm**
>
> Studio lo hết phần nặng và xếp sẵn timeline đúng giờ — bạn đã xong khoảng 90% việc. Phần 10% còn lại là chỗ **giá trị người thêm vào**: nhịp, nhạc, cảm xúc. Đó cũng chính là thứ YouTube phân biệt giữa video có hồn và video sản xuất hàng loạt. Đọc [Cuộc chơi faceless 2026](../phan-b-faceless/cuoc-choi-2026.md).

---

## Khi gặp trục trặc

| Hiện tượng | Nguyên nhân hay gặp |
| --- | --- |
| Bấm file cài xong, CapCut không thấy dự án | CapCut chưa đóng hẳn lúc cài → đóng CapCut, chạy lại file cài |
| Dự án mở ra nhưng **ảnh trắng / thiếu hình** | Đã xoá thư mục giải nén **trước khi** chạy file cài |
| Ảnh chạy trước giọng | Đang canh bằng nhẩm — xem mục 2 |
| Bấm nút mà báo “Chưa có gói video” | Chưa chạy tới ô ⑨ Đóng gói — nhìn ray xem đang kẹt ô nào |
| Nạp thêm clip Veo mà gói không có | Chưa **Ráp lại** — bấm nút ở thẻ Gói CapCut rồi tải lại |

Còn vướng thì màn hình lỗi sẽ hiện một **mã sự cố 6 ký tự** — gửi mã đó cho Hiếu qua nút ❓ → **Hỏi thẳng Hiếu câu này** là đủ, không cần mô tả lỗi. Xem [Khi gặp lỗi](../phan-a-studio/khi-gap-loi.md).

---

*Cập nhật: 2026-09-18*

Cập nhật lần cuối: 2026-09-18
