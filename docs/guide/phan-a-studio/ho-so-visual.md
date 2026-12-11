<!-- Nguồn: https://guide.rxstudio.vn/phan-a-studio/ho-so-visual — tải bằng scripts/sync_guide.py, đừng sửa tay (sẽ bị ghi đè) -->

# Hồ sơ hình ảnh của kênh

Một video của bạn có **200-400 ảnh cảnh**. Người xem lướt qua từng cảnh trong vài phút — và họ phải cảm nhận **tất cả cùng một kênh**: cùng nét vẽ, cùng gam màu, cùng kiểu nhân vật. Nếu cảnh 12 là nhân vật đầy đặn còn cảnh 47 lại gầy như que, kênh trông rẻ tiền và người xem thoát ngay. **Hồ sơ hình ảnh** (visual profile — bộ khoá giữ hình ảnh nhất quán) là thứ ép cả 200-400 ảnh đó về cùng một kênh. Bạn **cài 1 lần cho mỗi kênh** ở **Cài đặt → Hình & Giọng → Phong cách hình**, rồi mọi video sau đều dựa vào nó.

> **Một câu để nhớ**
>
> Hồ sơ hình ảnh không phải để cho ảnh đẹp hơn. Nó để cho **mọi ảnh giống nhau** — đó mới là thứ làm nên một kênh.

Hồ sơ hình ảnh gồm 2 phần **tách biệt**, đừng lẫn:

1. **Kiểu dựng hình (van 🧍)** — quyết định **cấu trúc cơ thể** nhân vật.
2. **4 ô mô tả chất vẽ (craft — chất liệu tranh)** — chỉ tả **nét, màu, shading (đổ bóng), bố cục**.

Hiểu sai chỗ tách này là lỗi kinh điển khiến ảnh “trôi kiểu”. Ta đi từng phần.

---

## 1. Kiểu dựng hình (van 🧍) — nguồn sự thật về cơ thể

**Van 🧍** là ô bạn chọn **kiểu cơ thể** của nhân vật. Đây là **nguồn sự thật duy nhất** (single source of truth — nơi duy nhất khai báo) về cấu trúc cơ thể. Máy đọc van này rồi **ép mọi ảnh** theo đúng kiểu đó — dù bạn mô tả cảnh thế nào, cơ thể nhân vật vẫn khoá theo van.

Vì sao phải có một nơi duy nhất? Vì cấu trúc cơ thể là thứ **dễ trôi nhất**. Nếu để mỗi cảnh tự quyết cơ thể, máy sẽ lúc vẽ đầy lúc vẽ gầy. Khoá vào van = 200-400 ảnh cùng một dáng người.

### 6 kiểu dựng hình

| Kiểu | Mô tả ngắn | Chọn khi nào |
| --- | --- | --- |
| **Người que (stick)** | Nét que tối giản, không hình khối | **CHỈ** khi kênh **cố ý** vẽ người que làm phong cách |
| **Chibi** | Đầu to thân nhỏ, dễ thương | Kênh vui nhộn, trẻ trung, kể chuyện nhẹ nhàng |
| **Đầy đặn (full-body cartoon)** | Cartoon có hình khối, tỷ lệ ~1:5-6 | Đa số kênh faceless kể chuyện, giải thích |
| **Anime** | Phong cách hoạt hình Nhật | Kênh nhắm gu anime, nét mảnh, mắt to |
| **Tả thực (realistic)** | Gần ảnh thật, có khối và chi tiết | Kênh tài liệu, lịch sử, tông nghiêm túc |
| **Không cố định (none)** | Mỗi video một kiểu, không khoá | Kênh đang thử nghiệm, chưa chốt phong cách |

> **Chọn MODE là xong — đa số không cần đụng ô này**
>
> Mỗi **mode hình ảnh** đã mang sẵn một van: Người que → nét que · Chibi → chibi · Toon cổ điển → toon · Màu nước → đầy đặn · Tả thực → tả thực.
>
> Chọn mode ở [Mode hình ảnh & Brand kit](../phan-a-studio/mode-brand-kit.md) là van tự có. Ô van dưới đây chỉ dùng khi bạn muốn **đi lệch mode** — ví dụ giữ chất màu nước nhưng cho nhân vật kiểu chibi.

> **Ba cái bẫy ở van**
>
> **Bẫy 1 — chọn van TRƯỚC rồi mới chọn mode.** Mode sẽ **ghi đè** van bạn vừa chọn. Ở lần chọn mode **đầu tiên** thì nó đè **không báo gì** (từ lần thứ hai trở đi mới có hỏi lại + hoàn tác). Luôn **mode trước, van sau**.
>
> **Bẫy 2 — chọn Người que khi kênh KHÔNG cố ý vẽ người que.** Máy sẽ ra nhân vật **gầy như que, rẻ tiền**, không phải cartoon có khối. Người que là lựa chọn có chủ đích, không phải mặc định.
>
> **Bẫy 3 — chưa chọn mode mà cũng để trống van.** Không có nguồn sự thật về cơ thể → mỗi cảnh máy tự đoán → **ảnh trôi kiểu** (lúc đầy lúc gầy). Chọn một mode là hết bẫy này.

---

## 2. Vì sao tách van khỏi “chất vẽ” (4 ô mô tả)

**4 ô mô tả chất vẽ** chỉ dùng để tả **chất liệu tranh** — nét, màu, shading, bố cục. Chúng **TUYỆT ĐỐI KHÔNG** được tả cấu trúc cơ thể. Cơ thể đã có van lo rồi.

| 4 ô mô tả | Tả cái gì | KHÔNG tả cái gì |
| --- | --- | --- |
| **Nét (line)** | Độ dày mảnh của viền, nét sạch hay xù | Người gầy hay đầy, cao hay thấp |
| **Màu (color)** | Bảng màu, độ tươi, gam nóng/lạnh | Kiểu dáng nhân vật |
| **Shading (đổ bóng)** | Phẳng (flat), có khối, gradient | Tỷ lệ đầu/thân |
| **Bố cục (composition)** | Cách sắp xếp trong khung, khoảng trống | Cấu trúc hình thể nhân vật |

> **Lỗi kinh điển: 2 lệnh trái nhau**
>
> Nếu van nói **“người que”** mà ô mô tả lại viết **“thân hình đầy đặn, vạm vỡ”** → máy nhận **2 lệnh trái ngược** → nó tự dàn xếp → **ảnh trôi kiểu**, lúc đầy lúc que trong cùng một video.
>
> **Quy tắc cứng:** cấu trúc cơ thể **chỉ** khai báo ở van 🧍. 4 ô mô tả chỉ nói về chất vẽ. Không bao giờ để chúng “cãi nhau”.

🧍 VAN — CẤU TRÚC CƠ THỂnguồn sự thật DUY NHẤTnơi duy nhất khai kiểu cơ thể→ ép mọi cảnh theo đúng dáng4 Ô CHẤT VẼnétmàushadingbố cụcchỉ tả chất liệu tranh — KHÔNG tả cơ thể2 việc TÁCH BIỆT — không được cãi nhau

Cấu trúc cơ thể chỉ khai ở Van; 4 ô chỉ tả chất vẽ — tách ra để ảnh không trôi kiểu.

---

## 3. Hồ sơ Visual 4 tầng — mỗi tầng dùng ở khâu nào

Studio không nhét tất cả mô tả vào một chỗ. Nó **tách visual thành 4 tầng**, mỗi khâu sản xuất (vẽ nhân vật / vẽ cảnh / làm thumbnail…) chỉ **đọc đúng tầng của nó**. Nhờ vậy khâu vẽ cảnh không bị nhiễu bởi mô tả dành cho thumbnail, và ngược lại.

**Nguyên tắc nền:** ô nào để trống, máy tự động dùng **“Mô tả cũ”** (mô tả tổng nền) làm nền dự phòng. Bạn không bắt buộc điền đủ 4 tầng — nhưng điền càng rõ, ảnh càng đúng ý.

| Tầng | Nội dung | Dùng ở khâu nào |
| --- | --- | --- |
| **Mô tả cũ (nền)** | Mô tả tổng của kênh, làm nền chung | Nền dự phòng cho mọi tầng để trống |
| **Nhân vật** | Chất vẽ nhân vật: nét, màu da, trang phục | Khâu vẽ nhân vật, khoá mặt |
| **Cảnh** | Chất vẽ bối cảnh: không gian, ánh sáng, tông nền | Khâu vẽ 200-400 ảnh cảnh |
| **Thumbnail** | Chất vẽ ảnh bìa: tương phản mạnh, điểm nhấn | Khâu làm thumbnail, overlay |

> **Không cần điền hết ngay**
>
> Mới bắt đầu, chỉ cần điền **Mô tả cũ (nền)** cho tốt. Máy sẽ dùng nó cho cả 3 tầng còn lại. Khi kênh chạy ổn, bạn mới tách riêng tầng Cảnh và Thumbnail để tinh chỉnh.

---

## 4. Vì sao KHÔNG còn “pin ảnh chuẩn style”

Nếu bạn từng nghe về việc **pin 3 ảnh mẫu** để máy nhìn mà học nét vẽ — cách đó **đã bỏ** từ 24/07/2026. Studio hiện **không còn khung đó** trên màn hình.

> **Vì sao bỏ — bài học trả giá thật**
>
> Đính ảnh của kênh khác vào mọi cảnh thì máy **học luôn cả NỘI DUNG**, không chỉ nét vẽ.
>
> Đo thật: một kênh dán 3 ảnh mẫu vào mọi lượt vẽ, kết quả ra **“phố cổ châu Âu”** trong một video chẳng liên quan gì tới châu Âu. Máy nhìn ảnh mẫu rồi bê cả bối cảnh trong đó sang.
>
> Nói cách khác: **ảnh mạnh hơn chữ** — mạnh tới mức nó lấn át cả đề bài của bạn.

Hai thứ **thay thế**, và cả hai đều tốt hơn:

|  | Cách mới | Được gì |
| --- | --- | --- |
| **Chữ** | Bảng tả chất vẽ (mục 2, 3) + câu khoá phong cách (mục 5) | Tả đúng **cách vẽ** mà không kéo theo nội dung của ai |
| **Mode** | Chọn một **mode hình ảnh** có sẵn trong kho | Chất vẽ chuẩn, không mượn ảnh của kênh nào |

Kho mode là cách nhanh nhất để khoá chất vẽ cho kênh mới — xem [Mode hình ảnh & Brand kit](../phan-a-studio/mode-brand-kit.md).

> **Cái gì vẫn còn dùng ảnh?**
>
> **Nhân vật** và **bối cảnh** của chính kênh bạn vẫn dùng ảnh gốc để khoá nhất quán — đó là ảnh **của bạn**, không phải mượn kênh khác. Xem [Nhân vật & Mascot](../phan-a-studio/nhan-vat-mascot.md).

---

## 5. Aesthetic lock (thần chú style)

**Aesthetic lock** (câu khoá phong cách — “thần chú style”) là **một câu ~40 từ** tả gọn phong cách kênh. Máy **chèn nguyên văn câu này vào MỌI cảnh** — như một câu thần chú lặp lại, giữ 200-400 ảnh đồng nhất tông.

Ví dụ một aesthetic lock:

```
Flat cartoon 2D, nét viền sạch vừa phải, gam màu ấm pastel,
đổ bóng phẳng, ánh sáng dịu, bố cục thoáng, không gradient
gắt, cảm giác ấm áp gần gũi, tông màu nhất quán mọi cảnh.
```

**Để trống** ô này → máy **tự sinh** aesthetic lock từ hồ sơ visual đã có. Bạn có thể để máy sinh trước, rồi chỉnh lại cho vừa ý.

> **Mẹo viết aesthetic lock**
>
> Chỉ tả **chất vẽ** (nét/màu/shading/tông), đừng tả cơ thể — cơ thể đã có van lo. Câu này lặp lại 200-400 lần nên phải **ngắn, chắc, không mâu thuẫn** với van.

---

## 6. Brand kit (nhận diện thương hiệu)

**Brand kit** (bộ nhận diện) là **màu chữ + màu viền + font riêng** dùng cho thumbnail và overlay (chữ chèn lên video). Đây là thứ làm thumbnail của kênh **luôn cùng một bộ mặt** — người xem nhận ra ngay khi lướt.

| Thành phần | Nội dung | Ví dụ |
| --- | --- | --- |
| **Màu chữ** | Mã màu chữ chính trên thumbnail | hex `#E8B423` (vàng) |
| **Màu viền** | Màu viền quanh chữ để nổi trên nền | hex `#0C7A52` (xanh) |
| **Font** | Kiểu chữ riêng của kênh | Đậm, dễ đọc ở cỡ nhỏ |

**Để trống** → máy dùng **mặc định màu vàng**. Kênh mới có thể để mặc định, sau này chốt màu riêng rồi điền vào.

---

## 7. Rút visual từ kênh tham chiếu (tự động điền)

Không muốn điền tay 4 ô mô tả? Dùng nút **“Rút visual”** (trích xuất tự động). Máy **nhìn 6-12 thumbnail + vài frame** của một kênh mẫu bạn chỉ định → **tự điền 4 ô mô tả chất vẽ** + **gợi ý van** phù hợp.

Quy trình:

```
Dán kênh mẫu  →  Bấm "Rút visual"  →  Máy nhìn 6-12 thumbnail + frame
     →  Máy điền sẵn 4 ô mô tả + gợi ý van  →  BẠN DUYỆT  →  Lưu
```

> **Luôn duyệt trước khi lưu**
>
> Máy chỉ **điền sẵn** — bạn là người **duyệt** trước khi lưu. Kiểm tra van có hợp không, 4 ô mô tả có tả nhầm cơ thể không (xem lại mục 2). Có nút **“Xem thử style (~6K/lần — có tính phí)”** để máy gen thử một ảnh mẫu trước khi bạn chốt.

---

## Nhân vật — người dẫn cố định

Hồ sơ hình ảnh lo **chất vẽ** cả kênh. Khối **Nhân vật** (cùng tab Hình & Giọng, bấm vào là mở trạm riêng) lo một thứ: **người dẫn (narrator)** — gương mặt lặp lại xuyên các video. Đầu tiên chọn **chế độ**:

- **Nhân vật cố định** — có mascot/người dẫn xuyên kênh; máy **khoá mặt** người này ở cảnh người dẫn + thumbnail.
- **Không nhân vật cố định** — mỗi video nhân vật riêng theo phong cách kênh; máy không ép người dẫn lặp lại.

Nếu chọn cố định, máy giữ một **“khoá nhận dạng”** (mô tả tuổi · tóc · trang phục…) và có 4 cách chỉnh: sửa bằng lời (AI viết lại), sửa trực tiếp mô tả, upload ảnh tự làm, hoặc chốt phong cách vẽ riêng cho nhân vật.

![Trạm Nhân vật với chế độ và các cách chỉnh narrator](../shots/13-nhan-vat.png)

Trạm Nhân vật (Cài đặt → Hình & Giọng → Nhân vật) — chế độ nhân vật do Format kênh quyết: kênh Kể chuyện chỉ khoá phong cách vẽ (van + chất vẽ), kênh Mascot / Host có thêm khối nhân vật cố định + khoá nhận dạng.

---

## Tóm tắt — thứ tự cài hồ sơ hình ảnh

> **Cài theo đúng thứ tự này**
>
> 1. **Chọn van 🧍** — nguồn sự thật về cơ thể (làm trước tiên, đừng để trống).
> 2. **(Tuỳ chọn) Rút visual** — để máy tự điền 4 ô mô tả, bạn duyệt lại.
> 3. **Chọn mode hình ảnh** — cách nhanh nhất để khoá chất vẽ (thay cho pin ảnh mẫu, đã bỏ).
> 4. **Aesthetic lock** — câu ~40 từ, hoặc để máy tự sinh.
> 5. **Brand kit** — màu chữ/viền/font, hoặc để mặc định vàng.
>
> Cài 1 lần cho mỗi kênh. Xong bước này, mọi video sau đều tự khoá về đúng một kênh.

---

*Cập nhật: 2026-09-14*

Cập nhật lần cuối: 2026-09-18
