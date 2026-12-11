<!-- Nguồn: https://guide.rxstudio.vn/phan-a-studio/key-cai-dat — tải bằng scripts/sync_guide.py, đừng sửa tay (sẽ bị ghi đè) -->

# Key & Cài đặt kênh

Studio chạy bằng **key của chính bạn** (BYOK — bring your own key). Không có key thì cả dây chuyền đứng im — nên đây là việc **làm trước tiên**, trước cả khi tạo kênh.

Chỉ có **một chỗ nhập key**: nút **API Key của bạn** ở thanh bên. Key dùng chung cho cả Studio.

> **Không còn ô key nào cho G-Labs**
>
> Tài liệu cũ có mục *“Kết nối G-Labs — dán URL + API key webhook, bấm Kiểm tra kết nối tới đèn xanh”*. Khối đó **đã gỡ khỏi Studio từ 31/07/2026**. Vẽ ảnh 0 đồng không cần nối dây: bạn chép prompt từ Studio, dán vào app G-Labs trên máy, rồi nạp ảnh về. Xem [Vẽ ảnh cảnh](../phan-a-studio/nhom-3-ve-anh.md).

---

## 1. API Key của bạn — 4 ô

Bấm **API Key của bạn** ở thanh bên. Có 4 ô — dán key vào rồi bấm Lưu:

| Key | Khi nào cần | Lấy ở đâu |
| --- | --- | --- |
| **Claude** | **Bắt buộc** — viết kịch bản, phân tích, vẽ thumbnail | api.shopaikey.com |
| **Claude chính hãng — khâu NHÌN ẢNH** | **Bắt buộc** — lúc dựng kênh máy nhìn thumbnail 3 kênh thước để rút **luật thumbnail** cho kênh bạn; mỗi thumbnail vẽ xong máy đọc lại chữ. ~721đ/lần nhìn | console.anthropic.com/settings/keys |
| **Apify** | Khi rút bản sắc kênh mẫu | console.apify.com |
| **YouTube Data API** | Trạm **Tìm Niche** + lấy thumbnail kênh thước | console.cloud.google.com — **miễn phí**, không cần thẻ |

Ô Vimix đã gỡ (16/09/2026) — giọng đọc không cần chìa: bạn tạo mp3 ở đâu cũng được, rồi thả vào CapCut → phụ đề tự động → xuất `.srt`, nạp cả hai ở ô ⑧ — xem [Giọng đọc & mốc thời gian](../phan-a-studio/giong-doc-moc-gio.md).

![Trang API Key của bạn với các ô key](../shots/15-api-key.png)

API Key của bạn — mỗi ô ghi rõ cần khi nào và lấy ở đâu; ô YouTube Data API ghi thẳng “miễn phí”.

> **Hai ô Claude là HAI key khác nhau — đừng dán trùng**
>
> Nhìn thì giống nhau nhưng lấy ở hai nơi khác nhau và làm hai việc khác nhau:
>
> - **Ô 1 — Claude (api.shopaikey.com):** lo phần chữ và vẽ ảnh. Đây là cổng bán lẻ, rẻ hơn.
> - **Ô 2 — Claude chính hãng (console.anthropic.com):** lo việc **nhìn ảnh** — (1) lúc dựng kênh, nhìn thumbnail 3 kênh thước để rút **luật thumbnail** cho kênh bạn; (2) nhìn lại tấm thumbnail vừa vẽ và đọc chữ trên đó, xem có sai chính tả hay bị cắt cụt ở mép không. Cổng bán lẻ không làm được việc này: nó không gửi được ảnh đi.
>
> **Tốn bao nhiêu?** Đo thật: khoảng **721đ mỗi lần soi 1 thumbnail**. Làm 100 video (mỗi video 3 thumbnail) hết khoảng **8 đô**. Rất nhẹ — đừng vì sợ tốn mà bỏ trống ô này.
>
> **Bỏ trống thì sao?** Kênh vẫn dựng xong nhưng **không có luật thumbnail riêng** (cổng 2 vẽ theo luật chung, kênh nào cũng như kênh nào) và máy **không soi hộ phần chữ**. Dán chìa rồi vào **Cài đặt → Động cơ → thẻ Khuôn thumbnail**, dán link kênh thước và bấm **Học khuôn** là bù được.

> **YouTube Data API — chìa duy nhất thật sự miễn phí**
>
> Google cho **10.000 lượt đo mỗi ngày**, tự đầy lại lúc ~14h00 giờ Việt Nam, không cần thẻ tín dụng, không hết hạn. Một lượt Tìm Niche đi trọn tốn ~1.600 lượt → khoảng **6 lượt trọn mỗi ngày**.
>
> Lấy chìa: vào link ở ô đó bấm **ENABLE**, rồi *Credentials → Create credentials → API key*. Ở mục *Application restrictions* chọn **None** — nếu không Google từ chối (lỗi 403).

> **Key nằm ở máy bạn, không lên máy chủ chung**
>
> Key bạn nhập được cất riêng cho tài khoản của bạn. Studio **không bao giờ** dùng key của người khác, và người khác không thấy key của bạn. Bạn trả tiền theo đúng những gì mình chạy.

> **Dán đủ 4 ô một lần rồi đi Tìm Niche**
>
> Đường người mới đi qua cả 4 ngay từ đầu: YouTube Data API cho Tìm Niche (việc 2), Apify + Claude cho dựng kênh (việc 3), Claude chính hãng để máy học luật thumbnail lúc dựng xong. Thiếu ô nào máy dừng đúng chỗ và gọi tên ô đó.
>
> **Giọng đọc:** không cần key nào — bạn **tải giọng của bạn** lên (mặc định: tự thu, hoặc tạo bằng ElevenLabs / LarVoice / công cụ nào cũng được, rồi tải `.mp3` + `.srt`). Muốn Studio tự đọc bằng ElevenLabs thì dán key ở **Nâng cao** của khối Giọng. Xem [Giọng đọc & mốc thời gian](../phan-a-studio/giong-doc-moc-gio.md).
>
> Muốn **đổi** key thì dán key mới đè lên rồi bấm Lưu. Muốn **bỏ hẳn** một key thì nhắn hỗ trợ — hiện chưa tự xoá được từ màn hình này.

---

## 2. Cài đặt kênh — nhóm 4 tab

Mỗi kênh có nhóm **Cài đặt** với 4 tab con. Cài **một lần** cho kênh, mọi video sau bám theo:

| Tab | Gồm gì | Trang hướng dẫn |
| --- | --- | --- |
| **Nhận diện** | Niche kênh · Format kênh (Kể chuyện · Mascot / Host · Element brand) · Link kênh YouTube của bạn | [Tạo & định vị kênh](../phan-a-studio/tao-kenh-dinh-vi.md) |
| **Động cơ** | Angle · Khuôn tiêu đề · Khuôn thumbnail · Khuôn hook | [Tạo & định vị kênh](../phan-a-studio/tao-kenh-dinh-vi.md) · [Lộ trình 30 video](../phan-a-studio/chien-luoc-y-tuong.md) |
| **Hình & Giọng** | Bối cảnh · Phong cách hình (mode, van, 4 ô chất vẽ, brand kit) · Nhân vật · Giọng | [Hồ sơ hình ảnh](../phan-a-studio/ho-so-visual.md) · [Mode & Brand kit](../phan-a-studio/mode-brand-kit.md) · [Nhân vật & Mascot](../phan-a-studio/nhan-vat-mascot.md) · [Giọng đọc](../phan-a-studio/giong-doc-moc-gio.md) |
| **Kỹ thuật** | Cập nhật gu kênh + nhật ký học · Đổi tên · Sạch hoàn toàn · Xoá kênh này | [Quản lý kênh & lịch sử](../phan-a-studio/xuat-quan-ly.md) |

![Nhóm Cài đặt với 4 tab con Nhận diện · Động cơ · Hình & Giọng · Kỹ thuật](../shots/15-cai-dat.png)

Cài đặt — 4 tab con. Mở mặc định là Nhận diện: Niche kênh · Format · Link kênh YouTube · Cổng chống clone.

### Dọn kênh vs Xoá kênh — ở tab Kỹ thuật

Hai nút này **khác nhau**, đừng bấm nhầm:

- **Sạch hoàn toàn** (thẻ *Dọn kênh — làm lại từ số 0*): xoá kho ý tưởng + nhân vật cảnh + phân cảnh của kênh (chuyển vào thùng rác, **khôi phục được**), giữ lại nhân vật đã pin + hồ sơ kênh + lịch sử. Chỉ dùng khi muốn **đổi hẳn hướng kênh**.
- **Xoá kênh này** *(nút đỏ, cùng thẻ)*: gỡ cả kênh khỏi Studio. Dữ liệu chuyển vào thùng rác `_trash/` — khôi phục được, **không** xoá vĩnh viễn. Không xoá được khi kênh đang chạy một lượt.

> **Làm video mới thì đừng dọn kênh**
>
> Muốn làm video mới bình thường thì bấm **Làm video mới** ở góc phải trên — nó **giữ nguyên** kho nhân vật/bối cảnh để tái dùng (0 đồng). Dọn kênh là để làm lại từ trắng, không phải để ra video mới.

---

*Cập nhật: 2026-09-18*

Cập nhật lần cuối: 2026-09-18
