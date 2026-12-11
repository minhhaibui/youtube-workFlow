<!-- Nguồn: https://guide.rxstudio.vn/phan-a-studio/khai-niem — tải bằng scripts/sync_guide.py, đừng sửa tay (sẽ bị ghi đè) -->

# Cách RX Studio nghĩ

Trước khi bấm nút nào, hiểu ba ý này thì cả studio sẽ “sáng” ra. RX Studio không phải một cái máy in video hàng loạt — nó là **một dây chuyền có trạm**, và bạn ngồi ghế đạo diễn. Ba ý dưới đây là cách studio suy nghĩ. Nắm được, bạn dùng phần nào cũng thấy quen tay.

> **Đọc trước cái này**
>
> Nếu bạn chưa xem [Bắt đầu](../phan-a-studio/bat-dau.md), quay lại đó trước — trang này giả định bạn đã biết studio là một dây chuyền duyệt-từng-ô.

---

## 1. Mỗi kênh là một “công ty” có phòng ban

Hình dung mỗi kênh YouTube trong studio là **một công ty nhỏ**. Công ty đó có nhiều phòng ban. Mỗi phòng ban là một **agent** — một nhân viên máy, làm đúng một việc và làm giỏi việc đó.

Bạn không phải làm thay các phòng ban. Bạn là **giám đốc**: máy làm phần nặng, bạn đứng ở từng cửa để duyệt “được” hay “làm lại”.

Cái giữ cả công ty ăn khớp là **RX Brain** — một “sổ tay công ty” ghi lại bản sắc của kênh: giọng kể (voice), Angle (góc nhìn riêng), cách vẽ hình, nhân vật cố định. Mọi phòng ban đọc chung sổ tay này. Nhờ vậy 100 video ra đều cùng một chất — không phải mỗi video một kiểu.

| Phòng ban (agent) | Làm gì | Kết quả giao ra |
| --- | --- | --- |
| **Phòng ý tưởng** | Săn chủ đề, chấm Niche, đóng gói tiêu đề + thumbnail | Một ý tưởng đã chốt góc |
| **Phòng dữ kiện** | Tra cứu chủ đề: dòng thời gian, con số, chi tiết, người trong cuộc | Bảng dữ kiện đã duyệt |
| **Phòng kịch bản** | Viết lời kể theo giọng trong sổ tay, chỉ dùng số trong bảng dữ kiện | Bản kịch bản thô |
| **Phòng kiểm tra (QC)** | Soi kịch bản: có bịa số không, có giống giọng AI không | Kịch bản đạt chuẩn |
| **Phòng phân cảnh** | Cắt kịch bản thành từng cảnh (storyboard) | Danh sách cảnh + mô tả hình |
| **Phòng dựng hình** | Casting nhân vật, viết prompt ảnh gốc + từng cảnh (bạn vẽ ở app G-Labs) | Bộ ảnh cả video |
| **Phòng lồng tiếng** | Đọc kịch bản thành giọng nói | File tiếng |
| **Phòng đóng gói** | Ghép ảnh + tiếng, dựng dự án CapCut + viết mô tả + tag | Dự án CapCut + metadata |

> **Sổ tay công ty = tài sản của bạn**
>
> Càng dùng, RX Brain càng dày. Một kênh chạy lâu là một sổ tay đã được tinh chỉnh — đó là thứ khó sao chép nhất, và là lý do kênh của bạn không giống ai. Xem [Tạo & định vị kênh](../phan-a-studio/tao-kenh-dinh-vi.md) để biết cách khai sinh sổ tay này.

RX Brainsổ tay chungÝ tưởngKịch bảnDựng hìnhLồng tiếngĐóng gói

Mỗi phòng ban (agent) đọc chung sổ tay RX Brain → video ra đồng nhất.

---

## 2. Ray 9 ô — một video đi qua đâu

Các phòng ban ở trên không chạy lộn xộn. Chúng xếp thành **9 ô nối đuôi nhau** trên một cái ray. Đây là xương sống của cả studio:

```
① Chủ đề → ② Tiêu đề + Thumbnail → ③ Research → ④ Kịch bản → ⑤ Chia cảnh
→ ⑥ Nhân vật + bối cảnh → ⑦ Cảnh → ⑧ Giọng → ⑨ Đóng gói
```

Mỗi ô nhận đầu ra của ô trước, thêm giá trị, rồi giao cho ô sau. Ray nói **thứ tự người đi**, không phải thứ tự máy chạy — máy có thể đọc giọng sớm ở nền, nhưng trên ray nó đứng ở ô ⑧.

| Ô | Làm ra gì | Điểm cần biết |
| --- | --- | --- |
| **① Chủ đề** | Một ý tưởng đã chọn từ kho | Quyết **cái trần** của video |
| **② Tiêu đề + Thumbnail** | Bao bì đã chốt, TRƯỚC khi viết | **Điểm đòn bẩy cao nhất** — xem ghi chú dưới |
| **③ Research** | Bảng dữ kiện: dòng thời gian · con số · chi tiết · nhân vật · góc kể | Cổng chống bịa số |
| **④ Kịch bản** | Lời kể đạt kiểm tra giọng + QC | Sửa chữ ở đây rẻ nhất |
| **⑤ Chia cảnh** | Kịch bản cắt thành cảnh, mỗi cảnh có mô tả hình | Tách / gộp cảnh ở đây |
| **⑥ Nhân vật + bối cảnh** | Ảnh gốc — vẽ 1 lần, dùng lại mọi cảnh | Bạn ra app G-Labs vẽ, thả về |
| **⑦ Cảnh** | 200-400 ảnh cảnh | Bạn ra app G-Labs vẽ, thả về |
| **⑧ Giọng** | File tiếng + mốc thời gian | Nạp file của bạn, hoặc ElevenLabs đọc thay |
| **⑨ Đóng gói** | Dự án CapCut + tiêu đề/mô tả/tag | Máy tự chạy |

> **Tài liệu cũ nói '4 nhóm NGHĨ · VIẾT · TẠO HÌNH · RÁP'**
>
> Thanh 4 nhóm đó **đã gỡ khỏi màn từ 04/08/2026**: ray nói “bước 7/9” mà thanh nói “nhóm 3/4” — hai hệ đếm trên cùng một màn. Giờ chỉ còn ray 9 ô. Nếu bạn muốn nghĩ theo cụm: ①② là *nghĩ*, ③④⑤ là *viết*, ⑥⑦ là *vẽ*, ⑧⑨ là *ráp* — nhưng trên màn không có chữ nào như vậy.

> **Đóng gói TRƯỚC khi sản xuất**
>
> **Packaging (đóng gói)** = chốt **tiêu đề + thumbnail** ngay ở ô ②, TRƯỚC khi viết một chữ kịch bản nào. Vì sao? Người ta quyết bấm vào video dựa trên tiêu đề + thumbnail — nội dung hay tới đâu mà bao bì chán thì không ai xem. Sửa bao bì ở ô ② tốn 5 phút; làm xong cả video mới sửa thì phải làm lại gần hết. Đây là chỗ một quyết định nhỏ đổi cả kết quả — nên studio bắt bạn chốt nó sớm.

Trong lúc chạy, studio tuân đúng một luật hiển thị:

> **Việc đang làm mở to · việc xong gấp lại · việc chưa tới thì mờ.**

Nhờ luật này bạn **luôn biết mình đang ở đâu** trên dây chuyền, không bao giờ lạc. Và khi một trạm **hỏng**, studio không bắt bạn chạy lại từ đầu — nó chỉ đúng chỗ hỏng và đưa nút **Thử lại từ đây**. Sửa đúng một mắt xích, phần đã xong giữ nguyên.

> **Bạn duyệt ở mỗi cửa**
>
> Cuối mỗi nhóm có một cửa để bạn gật đầu hoặc bắt làm lại. Máy đề xuất, bạn quyết. Đó là ranh giới giữa “studio tự làm” và “studio thay bạn làm” — nó không bao giờ tự đi qua cửa khi chưa được duyệt.

---

## 3. Lấy CÔNG THỨC, không chép nội dung

Đây là ý dễ hiểu sai nhất, nên nói thật rõ. Khi studio cho bạn xem video của người khác — nhất là **video đột phá (outlier**, video ăn view vượt trội so với kênh của người ta\*\*)\*\* — bạn học **công thức**, KHÔNG bê **nội dung**.

Phân biệt hai thứ:

|  | **Công thức (format)** — CHÉP ĐƯỢC | **Nội dung** — chép là chết |
| --- | --- | --- |
| Là gì | Cách làm, khuôn | Cái cụ thể trong video |
| Ví dụ | Kiểu đặt tiêu đề, hook (câu mở 10 giây đầu), bố cục thumbnail, góc nhìn thắng | Chủ đề cụ thể, ví dụ, số liệu, câu chữ |
| Vì sao | Khuôn hay thì ai xài cũng lợi, không ai “sở hữu” | Bê nguyên là ăn cắp — YouTube phạt, khán giả nhận ra ngay |

Studio nhắc câu **“lấy công thức, không chép nội dung”** ở nhiều chỗ: khi bạn soi video đột phá, khi rút ra kho công thức thắng. Mục đích luôn là một — nạp khuôn tốt vào kênh bạn, nhưng **giữ bản sắc riêng** của kênh.

> **Ví dụ: Quân làm kênh kể chuyện lịch sử**
>
> Quân thấy một video Mỹ triệu view tựa *“The War That Everyone Forgot”*, thumbnail nền tối, một khuôn mặt lính cận cảnh, chữ vàng to. Quân **lấy công thức**: kiểu tiêu đề “cuộc chiến ai cũng quên”, bố cục thumbnail nền tối + mặt cận + chữ vàng. Quân **KHÔNG lấy nội dung**: anh không kể lại đúng cuộc chiến đó, mà áp khuôn này lên một trận đánh trong sử Việt mà anh rành. Cùng công thức thắng — nội dung của riêng anh.

Đây cũng là lý do studio tách rạch ròi hai thứ trong sổ tay công ty: **Bản sắc kênh** (giọng, Angle, cách vẽ — chép khuôn được) và **nhiên liệu** (chủ đề cụ thể — phải tự săn). Muốn đào sâu chuyện này, đọc [Khung 4 nguồn](../phan-b-faceless/khung-4-nguon.md) — nơi giải thích lấy gì từ đâu để không bao giờ thành bản sao của kênh khác.

> **Thử lại một câu**
>
> Trước khi bắt chước bất cứ gì từ một video, hỏi: *“Cái này là khuôn hay là ruột?”* Khuôn thì lấy. Ruột thì tự làm.

---

## Tóm ba ý để nhớ

| Ý | Một câu |
| --- | --- |
| ① Kênh = công ty | Mỗi agent là một phòng ban, RX Brain là sổ tay chung, bạn là giám đốc duyệt cửa |
| ② Ray 9 ô | Chủ đề → Đóng gói, 7 ô có cổng; đóng gói chốt ở ô ②; hỏng thì thử lại từ đúng ô |
| ③ Công thức ≠ nội dung | Chép khuôn (tiêu đề, hook, thumbnail); tự làm ruột (chủ đề, số liệu) |

Nắm ba ý này rồi, bước tiếp là bắt tay dựng sổ tay cho kênh đầu tiên: [Tạo & định vị kênh](../phan-a-studio/tao-kenh-dinh-vi.md), rồi [Hồ sơ hình ảnh](../phan-a-studio/ho-so-visual.md) để khóa cách vẽ.

---

*Cập nhật: 2026-09-18*

Cập nhật lần cuối: 2026-09-18
