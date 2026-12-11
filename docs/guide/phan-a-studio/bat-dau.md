<!-- Nguồn: https://guide.rxstudio.vn/phan-a-studio/bat-dau — tải bằng scripts/sync_guide.py, đừng sửa tay (sẽ bị ghi đè) -->

# Bắt đầu

RX Studio là một **dây chuyền làm video faceless**: bạn duyệt từng trạm, máy làm phần nặng. Không phải một nút bấm ra video — bạn vẫn là đạo diễn.

## Cần chuẩn bị 3 thứ

|  | Thứ | Vì sao |
| --- | --- | --- |
| 1 | **Mã đăng nhập** | Mỗi học viên một mã riêng — kênh của bạn chỉ mình bạn thấy |
| 2 | **API Key của bạn** (BYOK) | Studio chạy bằng key của chính bạn — bạn kiểm soát chi phí. Xem [Key & Cài đặt](../phan-a-studio/key-cai-dat.md) |
| 3 | **App G-Labs** đã cài, đã đăng nhập Google | Đây là nơi vẽ ảnh cảnh **0 đồng**. Studio **không nối dây** vào app — bạn chép prompt từ Studio, dán vào app, rồi nạp ảnh về |

> **Không cần cài webhook, không cần URL hay API key của G-Labs**
>
> Tài liệu cũ (trước 31/07/2026) có bước *“mở app G-Labs → tab Webhook → Start → dán URL + key vào Studio”*. Bước đó **đã bỏ**. Vẽ ảnh 0 đồng giờ chỉ đi **một đường**: Studio xuất prompt → bạn dán vào app → app vẽ → bạn nạp ảnh về. Xem [Vẽ ảnh cảnh](../phan-a-studio/nhom-3-ve-anh.md).

## Trang chủ — 4 ô, đúng thứ tự việc

Mở Studio, trang chủ có **4 ô ảnh** dưới một dòng kim chỉ nam. Chúng xếp theo thứ tự bạn sẽ làm — trái sang phải, mỗi ô ghi sẵn *làm khi nào*:

| Ô | Làm khi nào | Làm gì |
| --- | --- | --- |
| **Tìm Niche** | **Trước tiên**, 1 lần | Studio cày hộ bước 1-3 của quy trình tìm ngách (gõ tìm, gom kho, tính bội số, chia nhóm). Bạn bấm cửa, máy không chọn hộ. Quy trình gốc ở [Phần C](../phan-c-ngach/00-goc.md). Nút xanh **Tìm Niche** ở thanh bên cũng mở màn này |
| **Dựng kênh mới** | **Làm 1 lần** cho mỗi kênh | chọn Angle + rút bản sắc + đặt tên. Từ Tìm Niche đi ra thì máy điền sẵn Niche, kênh mẫu, Angle. [Chi tiết](../phan-a-studio/tao-kenh-dinh-vi.md) |
| **Làm video** | **Mỗi video** | lộ trình chủ đề → sản xuất: mở một kênh bên dưới → tab Xưởng → đi ray 9 ô. Xem [Làm một video](../phan-a-studio/lam-video.md) |
| **Bảng điều khiển** | **Liên tục** | Đo view + học ngược từ video đã đăng (mở một kênh bên dưới). Xem [Quản lý kênh & lịch sử](../phan-a-studio/xuat-quan-ly.md) |

Dưới 4 ô là **Kênh của bạn** — mỗi kênh một thẻ: số video · chủ đề chờ · ý tưởng GO, và huy hiệu *giọng* / *Angle* / mode để biết kênh còn thiếu gì.

![Trang chủ RX Studio: dòng kim chỉ nam, 4 ô ảnh Tìm Niche · Dựng kênh mới · Làm video · Bảng điều khiển, bên dưới là các thẻ kênh](../shots/00-trang-chu.png)

Trang chủ — 4 ô ảnh xếp theo thứ tự việc, mỗi ô ghi Trước tiên · Làm 1 lần · Mỗi video · Liên tục. Ô Tìm Niche viền xanh vì là việc làm trước tiên.

![Màn Tìm Niche trong Studio với các bước sân, kênh chỉ đường, kênh làm thước và một nút xanh cho bước đang tới](../shots/03-tim-niche.png)

Màn Tìm Niche — Studio thay chỗ Apify + Google Sheets cho bước 0-3; luôn có đúng một nút xanh là bước đang tới, mọi cửa vẫn do bạn bấm.

> **Bạn đang ở ô nào của bản đồ?**
>
> 4 thẻ này khớp với [Bản đồ 6 ô](../lo-trinh.md): Tìm Niche = ô 1 · Dựng kênh = ô 2 · Làm video = ô 3 · Bảng điều khiển = ô 4. Chưa biết mình ở đâu thì mở bản đồ trước.

> **Đừng bấm Dựng kênh khi chưa tìm Niche**
>
> Dựng kênh hỏi bạn: *Niche là gì? KHUÔN là gì? ANGLE là gì? Kênh nào làm THƯỚC?* — cả 4 câu đều là **kết quả của Tìm Niche**. Chưa có thì form trống, máy đoán bừa, kênh sai từ gốc. Tìm Niche mất **2 giờ**, làm trước.

## Một video đi qua ray 9 ô

Trong tab Xưởng của mỗi kênh, một video đi qua **9 ô** theo đúng thứ tự:

```
① Chủ đề → ② Tiêu đề + Thumbnail → ③ Research → ④ Kịch bản → ⑤ Chia cảnh
→ ⑥ Nhân vật + bối cảnh → ⑦ Cảnh → ⑧ Giọng → ⑨ Đóng gói
```

Ray nói **thứ tự người đi**, không phải thứ tự máy chạy — máy có thể đọc giọng sớm ở nền, nhưng trên ray nó đứng ở ô ⑧. Bạn luôn thấy mình đang ở ô mấy, và ô nào có **cổng duyệt** đang chờ.

Ray nằm ở **cột trái**; tới lượt bạn làm gì thì **một nút xanh ở thanh đáy** (dock) ghi đúng việc đó. Không phải tìm nút.

![Tab Xưởng → Làm video với ray 9 ô ở cột trái, thanh soạn Video kế tiếp và bảng kiểm trước khi chạy](../shots/10-xuong-lam-video.png)

Xưởng → Làm video — ray 9 ô ở cột trái, thanh soạn Video kế tiếp (chủ đề · chip thời lượng, nhịp, giọng · nút tròn chạy) và bảng KIỂM TRƯỚC KHI CHẠY bên phải.

## Ba nhóm tab của một kênh

Mở một kênh, bạn thấy **3 nhóm tab** trên cùng. Mỗi nhóm có vài tab con:

| Nhóm | Tab con | Dùng khi |
| --- | --- | --- |
| **Kênh** | Tổng quan · Video · Lịch sử | Xem kênh đang ở đâu (la bàn 7 ô: Chọn Angle → Nhân vật + chất vẽ → Giọng → Lộ trình → Video đầu → Đọc số → Nhân bản — nút *Làm bước này* dẫn đúng màn), video đã làm, lượt cũ |
| **Xưởng** | Làm video · Lộ trình | Làm video (ray 9 ô) · lộ trình 30 video — quyết làm video gì |
| **Cài đặt** | Nhận diện · Động cơ · Hình & Giọng · Kỹ thuật | Cài 1 lần cho kênh: Niche/format/link kênh · Angle + khung tiêu đề/thumbnail/hook · chất vẽ, bối cảnh, nhân vật, giọng · gu kênh, đổi tên, dọn/xoá |

Trong mỗi nhóm, các mục con nằm ở **ray trái** cùng chỗ với ray 9 ô của Xưởng — một cột, một cách đọc. Tên tab **không có biểu tượng cảm xúc** (từ 16/09/2026 Studio bỏ emoji, dùng biểu tượng nét); tài liệu cũ ghi *Xưởng*, *Cài đặt* — cùng một chỗ.

Tài liệu cũ gọi *“tab Hồ sơ kênh”*, *“tab Nhân vật”*, *“tab Giọng đọc”*, *“tab Lịch sử sản xuất”* — các tên đó không còn. Chúng nằm trong 3 nhóm trên: Nhân vật và Giọng mở từ **Cài đặt → Hình & Giọng**, Lịch sử ở **Kênh → Lịch sử**.

## Bước tiếp

Chưa có ngách: [Phần C — Tìm ngách](../phan-c-ngach/00-goc.md) (2 giờ, làm tay hoặc để trạm Tìm Niche cày hộ).
Có ngách rồi: [Tạo & định vị kênh](../phan-a-studio/tao-kenh-dinh-vi.md).

---

*Cập nhật: 2026-09-18*

Cập nhật lần cuối: 2026-09-18
