<!-- Nguồn: https://guide.rxstudio.vn/1-tim-ngach — tải bằng scripts/sync_guide.py, đừng sửa tay (sẽ bị ghi đè) -->

# Tìm ngách trong 2 giờ

Trang này chỉ có **thứ tự và nút bấm** — không số liệu, không chứng minh. Muốn hiểu vì sao từng bước lại như vậy, bấm *Đào sâu* ở cuối mỗi bước để sang Phần C.

1 · TÌM NGÁCH2 giờ2 · DỰNG KÊNH1 ngày3 · LÀM 10 VIDEO6 tuần · 70% thời giansong song4 · ĐỌC SỐ & SỬAtừ video thứ 3CỬA20.000 viewcó video vượt5 · RA TIỀNtháng 3-66 · NHÂN BẢNkhi kênh 1 sốngchưa video nào vượt sau 10 video → về ô 1, lấy nhóm chủ đề số 2

Lộ trình đi theo bản đồ này. **Trang này là ô 1 — Tìm ngách.**

## Vì sao cách này hiệu quả

1. **Mượn thứ đã được chứng minh.** Bạn không đoán ngách. Bạn tìm một cách kể mà đã có kênh sống được bằng nó, rồi mượn cái **khuôn** đó.
2. **Chọn chỗ đông, đừng chọn chỗ trống.** Chỗ trống thường trống vì không ai tìm. Chủ đề nhiều kênh cùng làm ăn hơn chủ đề chỉ một kênh làm.
3. **Quy trình chỉ chặn sai, không chọn đúng.** Không có cách chọn nào chắc ăn. Nó chặn bạn khỏi mấy chỗ chết — vì vậy chỉ được **2 giờ**. Chọn kỹ hơn không mua thêm được gì.
4. **Đa số chết vì bỏ cuộc, không vì chọn sai.** Nên bước cuối — làm đủ 10 video — mới là bước quan trọng nhất.

Số đo đứng sau bốn câu này nằm ở [Gốc — đọc trước, 5 phút](phan-c-ngach/00-goc.md).

## Quy trình

```
1 kênh đang ăn  →  đọc KHUÔN tiêu đề  →  gõ khuôn, gom các kênh cùng khuôn
                                                        ↓
 làm 10 video  ←  gõ thử chủ đề  ←  chia nhóm, xếp hạng  ←  gộp thành KHO, đo BỘI SỐ
      ↓
 cửa 20.000 view
```

Bốn bước bên dưới là chuỗi này bung ra, mỗi mắt xích một prompt.

## Khái niệm cần biết

| Chữ | Nghĩa |
| --- | --- |
| **KHUÔN** | cách viết tiêu đề lặp đi lặp lại, có **một chỗ trống** — `The Entire History of ___` |
| **CHỦ ĐỀ** | thứ điền vào chỗ trống đó — *London · Ottoman · Tokyo* |
| **ANGLE** | lời hứa với người xem — câu hỏi mà **mọi video** của kênh đều trả lời |
| **KÊNH CHỈ ĐƯỜNG** | kênh chỉ cho bạn thấy một khuôn đáng thử. Được phép rất mới |
| **KÊNH LÀM THƯỚC** | kênh đủ già để **đo** — video của nó góp vào kho |
| **KHO** | toàn bộ video của các kênh làm thước, gộp lại |
| **BỘI SỐ** | view của một video chia cho **trung vị** của chính kênh đó — `×2` = ăn gấp đôi mức thường |
| **CỬA** | một phép đếm có mốc rõ. Qua thì đi tiếp, rớt thì dừng |

Bảng đủ 12 chữ ở [Bản đồ + Bước 0](phan-c-ngach/01-ban-do.md).

## Chuẩn bị

```
1  TÀI KHOẢN THEO DÕI   tài khoản YouTube riêng, đã sub kênh cùng lĩnh vực
                        — lập trước vài ngày cho feed chín
2  Claude               chạy 4 prompt bên dưới. Bản miễn phí dùng được
3  Apify                cào tiêu đề · view · ngày đăng (có 5 đô miễn phí)
4  Sheet TIM-NGACH      tải ở dưới, chỉ điền ô cam
```

[**⬇ Tải sheet (bản trống)**](sheet/TIM-NGACH.xlsx) · [**⬇ Bản mẫu đã điền**](sheet/TIM-NGACH-MAU-US.xlsx)

⏱ **Bấm đồng hồ 2 giờ.** Hết giờ là dừng chọn — chốt nhóm tốt nhất đang có.

---

## Bước 0 · Khai sân — 1 phút

**Làm:** ghi một dòng vào ô đầu tiên của tờ **1-KENH**: *nước nào + tiếng gì*.

**Ra:** thị trường đã chốt. Mọi số đo sau đều đo trong sân này.

> **Làm sân Việt (hay sân nào không phải Mỹ)?**
>
> Bước 1 vẫn làm **ở sân Mỹ trước**: tìm khuôn ở đó → dịch khuôn sang tiếng mình → gõ thử ở sân mình xem đã có ai làm chưa. Từ bước 2 mới về sân mình. Sân nhỏ ít kênh đóng khuôn, gõ mãi không ra.

**Đào sâu →** [Bước 0 · Chọn thị trường](phan-c-ngach/01-ban-do.md#b%C6%B0%E1%BB%9Bc-0--ch%E1%BB%8Dn-th%E1%BB%8B-tr%C6%B0%E1%BB%9Dng)

---

## Bước 1 · Tìm khuôn — 30 phút

**Làm:** mở tài khoản theo dõi, chọn **một** kênh đáng soi trong feed. Cào dữ liệu kênh đó bằng Apify. Dán vào PROMPT 1.

**Ra:** **KHUÔN** (một câu tiêu đề lặp lại, có một chỗ trống) và **ANGLE** (câu hỏi mọi video đều trả lời). Chép 5 câu trả lời vào tờ 1-KENH — ba cửa tự chấm.

```
XÁC NHẬN TRƯỚC KHI PHÂN TÍCH:
   dữ liệu dưới đây thuộc kênh nào? Ghi rõ tên và số dòng.
   Tôi khai kênh tôi ĐANG DÁN là: [GÕ TÊN KÊNH VÀO ĐÂY]
   Nếu dữ liệu không phải kênh đó, DỪNG LẠI và báo cho tôi. Đừng phân tích tiếp.

Đây là toàn bộ tiêu đề + view + ngày đăng của một kênh YouTube.

0. Có dòng nào THIẾU DỮ LIỆU hoặc view vô lý không?
   Có dòng hỏng -> LOẠI ra, ghi rõ đã loại dòng nào, rồi mới tính.

1. Nhìn 20 TIÊU ĐỀ MỚI NHẤT (nếu kênh ít hơn 20 video thì lấy hết).
   Cụm chữ MỞ ĐẦU DÀI NHẤT nào lặp được QUÁ NỬA số tiêu đề đó?
   Bỏ qua mạo từ the / a / an — chúng không phải khuôn.
   Trả lời dạng:  cụm "____"  lặp __/__ tiêu đề.
   ⚠️ Loại video không phải nội dung (thông báo, trailer, dưới 2 phút) khỏi phép đếm.
   ⚠️ Nếu KHÔNG có cụm nào lặp quá nửa, NÓI THẲNG "kênh này không có khuôn gõ được".
      Đó là câu trả lời hợp lệ. ĐỪNG chế ra một khuôn.

2. Video có view CAO NHẤT của kênh là bao nhiêu?

3. Ngày đăng của video CŨ NHẤT trong dữ liệu là ngày nào?
   Tính ra bao nhiêu tháng tính tới hôm nay.
   ⚠️ Đếm xem dữ liệu có bao nhiêu dòng. Nếu đúng bằng 100 (hoặc bằng giới hạn
      tôi đặt lúc cào) thì bản cào ĐÃ BỊ CẮT — video cũ nhất trong file KHÔNG phải
      video cũ nhất của kênh. Trường hợp đó NÓI THẲNG "dữ liệu bị cắt, phải tự xem
      trên YouTube", ĐỪNG đưa ra con số tháng.

4. Viết KHUÔN ra, dạng có [chỗ trống]. Khuôn này có MẤY chỗ trống?

5. Câu hỏi mà MỌI video của kênh đều trả lời là gì?  (đây là ANGLE)

⛔ KHÔNG đoán sub hay tuổi kênh.
⛔ KHÔNG viết thêm tiêu đề mới.
⛔ Chỉ đọc dữ liệu dưới đây, không dùng trí nhớ.

[dán dữ liệu]
```

```
KHUÔN   khoá suốt 10 video đầu
ANGLE   khoá vĩnh viễn
```

**Đào sâu →** [Bước 1 · Kênh chỉ đường](phan-c-ngach/02-buoc-1.md)

---

## Bước 2 · Kênh làm thước — 50 phút

**Làm:** gõ **chính cụm chữ của khuôn** lên YouTube, bật lọc *Năm nay*. Nhặt các kênh cũng đang chạy khuôn đó — cần ít nhất 3. Cào từng kênh, dán tất cả vào PROMPT 2.

**Ra:** **KHO** — mọi video mang khuôn của các kênh đủ tư cách làm thước. Dán bảng 4 cột vào tờ **2-KHO**, bảng tờ 1 vào ô A16 tờ **1-KENH**; sheet tự đổi view thành **bội số**.

```
XÁC NHẬN TRƯỚC: dữ liệu dưới đây gồm những kênh nào? Ghi tên + số dòng mỗi kênh.
Tôi khai các kênh tôi ĐANG DÁN là: [GÕ TÊN CÁC KÊNH VÀO ĐÂY]
Nếu dữ liệu không khớp danh sách đó, DỪNG và báo. Đừng phân tích tiếp.

Đây là tiêu đề + view + ngày đăng của nhiều kênh cùng chạy một khuôn.
KHUÔN của tôi là: [DÁN KHUÔN VÀO ĐÂY]

0. LỌC HAI LẦN trước khi tính bất cứ gì:
   a) BỎ mọi video có tiêu đề KHÔNG mang khuôn trên. Chỉ giữ video mang khuôn.
   b) BỎ mọi video đăng CHƯA QUÁ 90 NGÀY tính tới hôm nay.
   Ghi rõ đã bỏ bao nhiêu video ở mỗi lần lọc.
   ⚠️ Mọi phép tính sau CHỈ dùng đám video còn lại.

1. Với MỖI kênh: đếm bao nhiêu video còn lại sau khi lọc.
   Kênh nào có DƯỚI 5 video -> ghi "chưa đủ tuổi làm thước", BỎ khỏi mọi phép
   tính sau. Đừng cố cứu nó.

2. Với MỖI kênh còn lại: trung vị view của đám video đó.
   Kênh nào trung vị dưới 20.000 -> LOẠI.

3. Với mỗi video của các kênh CÒN LẠI:
   bội số = view ÷ trung vị của CHÍNH KÊNH ĐÓ. Làm tròn 2 số lẻ.

4. Xuất BẢNG DÁN — đúng 4 cột, mỗi video một dòng, phân tách bằng dấu tab:
   KÊNH | phần tiêu đề SAU khuôn | VIEW | NGÀY ĐĂNG
   ⚠️ ĐÚNG 4 CỘT. ĐỪNG thêm cột bội số vào bảng này — sheet tự tính bội số,
      dán đè vào là hỏng công thức.
   ⚠️ VIEW viết LIỀN, KHÔNG dấu phân cách nghìn:  976000  (đừng viết 976,000)
   ⚠️ NGÀY ĐĂNG dạng YYYY-MM-DD:  2025-06-15
   ⚠️ Sắp theo KÊNH rồi theo TÊN CHỦ ĐỀ (A-Z). ĐỪNG sắp theo bội số.
      Bước sau tôi phải chia nhóm mà KHÔNG được nhìn thứ hạng.

5. Xuất BẢNG TỜ 1 — ĐÚNG 4 CỘT, tab, mỗi kênh MỘT dòng, tính cho MỌI kênh
   tôi dán kể cả kênh đã bị loại ở mục 1 và 2:
   TÊN KÊNH | cụm mở đầu lặp | lặp mấy | trên tổng
   ⚠️ ĐÚNG 4 CỘT. ĐỪNG thêm cột số video hay trung vị vào bảng này —
      hai số đó sheet tự tính, dán đè lên là hỏng công thức.

   - "cụm mở đầu lặp": nhìn 20 TIÊU ĐỀ MỚI NHẤT của riêng kênh đó, đếm trên
     TOÀN BỘ tiêu đề của kênh — KHÔNG phải trên đám đã lọc ở mục 0.
     TRONG SỐ các cụm chữ mở đầu lặp được QUÁ NỬA số tiêu đề đó, lấy cụm
     DÀI NHẤT. Bỏ mạo từ the / a / an.
     ⚠️ "Dài nhất" chỉ xét trong đám ĐÃ quá nửa. Một cụm dài hơn nhưng chỉ lặp
        2/12 thì KHÔNG được chọn — phải lùi về cụm ngắn hơn mà quá nửa.
     ⚠️ CỤM ĐÓ PHẢI CHỨA KHUÔN CỦA TÔI. Nếu kênh lặp một cụm khác — ví dụ
        tên ban nhạc, tên chuyên mục, tên kênh dán vào tiêu đề — thì ghi
        "khuôn KHÁC: <cụm nó lặp>" chứ ĐỪNG ghi cụm đó vào cột này. Kênh
        chạy khuôn khác phải bị loại, dù nó to và view đẹp.
     ⚠️ Nếu KHÔNG cụm nào quá nửa, ghi thẳng "không có khuôn". Đừng chế ra.
   - "trên tổng" là số tiêu đề thực đếm, KHÔNG mặc định là 20.

6. Xuất RIÊNG hai số để tôi đối chiếu — KHÔNG dán vào sheet, chỉ để đọc:
   mỗi kênh: số video quá 90 ngày · trung vị view
   Cuối cùng ghi: "tổng N video vào kho".

⛔ KHÔNG gộp view thô của nhiều kênh.
⛔ KHÔNG tính video chưa quá 90 ngày, kể cả khi nó có view rất cao.
⛔ KHÔNG tính video không mang khuôn, kể cả khi nó là video ăn nhất kênh.
⛔ Chỉ đọc dữ liệu dưới đây.

[dán dữ liệu]
```

> **Đổi ngôn ngữ Google Sheets sang United States trước khi dán**
>
> Tệp → Cài đặt → Ngôn ngữ khu vực → United States. Không đổi thì số và ngày vỡ mà không báo lỗi.

**Đào sâu →** [Bước 2 · Kênh làm thước + Kho gộp](phan-c-ngach/03-buoc-2.md)

---

## Bước 3 · Chia nhóm và gõ thử — 30 phút

**Làm:** chép **cột chủ đề** của tờ 2-KHO (chỉ tên, không số) vào PROMPT 3 → dán cột NHÓM vào ô G7 tờ 2-KHO → gõ tên các nhóm vào tờ **3-NHOM**. Sheet tự xếp hạng.

**Ra:** nhóm nào đang ăn, nhóm nào chỉ là may của một kênh.

```
Dưới đây là danh sách chủ đề của các video YouTube, mỗi dòng một chủ đề.
Khuôn của tôi là: [DÁN KHUÔN]

1. Xếp chúng vào 4 đến 7 NHÓM, theo LOẠI của chủ đề.
   Ví dụ loại: thành phố · quốc gia · đế chế · người cụ thể · chiến tranh · công ty.
   Tên nhóm đặt bằng tiếng Việt, VIẾT HOA.

2. Mỗi chủ đề chỉ vào ĐÚNG MỘT nhóm.

3. Xuất BẢNG ĐỂ ĐỌC — 2 cột, tab, GIỮ NGUYÊN THỨ TỰ tôi đưa vào:
   CHỦ ĐỀ | NHÓM
   Bảng này chỉ để tôi soát bằng mắt. TÔI KHÔNG DÁN NÓ.

4. Rồi xuất BẢNG ĐỂ DÁN, trong một khối riêng — ĐÚNG MỘT CỘT, chỉ tên
   nhóm, mỗi dòng một cái, cùng thứ tự với bảng trên. Không kèm chủ đề,
   không đánh số, không gạch đầu dòng.

5. Số dòng ra phải BẰNG ĐÚNG số dòng vào, ở CẢ HAI bảng. Chủ đề trùng
   nhau thì giữ nguyên từng dòng một, ĐỪNG gộp lại. Cuối cùng ghi:
   "đã xếp N dòng" — N là số dòng bạn xuất ra.

⛔ ĐỪNG đổi thứ tự dòng — tôi dán cột NHÓM theo VỊ TRÍ, không theo tên.
⛔ ĐỪNG gộp hai bảng làm một. Ô trong sheet chỉ chứa được MỘT cột;
   dán kèm chủ đề là nó tràn sang cột bên và hỏng cả tờ.
⛔ ĐỪNG bỏ bớt hay gộp dòng trùng — lệch một dòng là cả cột dán xuống dưới sai hết.
⛔ ĐỪNG chia thành 2-3 nhóm quá to, cũng đừng chia thành 10 nhóm vụn.
⛔ ĐỪNG tạo nhóm chỉ có 1 chủ đề. Không hợp nhóm nào thì cho vào nhóm gần nhất.
⛔ ĐỪNG bình luận chủ đề nào hay hơn chủ đề nào. Chỉ xếp loại.

[dán cột CHỦ ĐỀ ở đây]
```

**Gõ thử lần 1:** lấy 3 chủ đề có sẵn của 2 nhóm đứng đầu, gõ lên YouTube, đếm trong 20 kết quả đầu có bao nhiêu video vượt 20.000 view. Từ 11/20 là có cầu. Điền vào tờ 3-NHOM.

**Kê chủ đề:** chọn nhóm rồi dán **cả cột chủ đề** (toàn bộ kho, không riêng nhóm mình) vào PROMPT 4.

```
Tôi đang làm kênh YouTube theo khuôn: [DÁN KHUÔN]
Tôi chọn nhóm chủ đề: [TÊN NHÓM]

Đây là TOÀN BỘ chủ đề mà các kênh mẫu ĐÃ LÀM RỒI — cả kho, không riêng
nhóm tôi chọn:
[dán TOÀN BỘ cột B của tờ 2-KHO — cả 59 dòng]

Tôi cần biết ĐẤT CÒN LẠI của nhóm này, nên hãy kê chủ đề CHƯA có trong
danh sách trên. Trùng một phần cũng tính là đã có (danh sách có "Egypt"
thì "Ancient Egypt" là đã có; có "Russia" thì "The Russian Empire" là đã có).
Cuối cùng ghi rõ: "kê được N chủ đề chưa ai làm".

1. Kê cho tôi 20 chủ đề KHÁC cùng thuộc nhóm này, mà danh sách trên CHƯA có.
2. Xếp theo mức độ NHIỀU NGƯỜI BIẾT, đông nhất lên đầu.
   ⚠️ Đông người biết, KHÔNG phải lạ và độc.
3. Với mỗi chủ đề, ghi kèm một câu ngắn: vì sao nó thuộc nhóm này.

⛔ ĐỪNG bịa chủ đề không có thật.
⛔ ĐỪNG đề xuất chủ đề quá hẹp mà gõ lên YouTube không ai làm.
⛔ Nếu kê không nổi 20 cái có thật, NÓI THẲNG kê được bao nhiêu. Đừng độn cho đủ.
```

**Gõ thử lần 2:** gõ 3 chủ đề đầu bảng vừa kê. Qua thì chốt.

```
NHÓM CHỌN        ______________________
3 CHỦ ĐỀ MỞ MÀN  ______________________
```

**Đào sâu →** [Bước 3 · Nhóm & cửa gõ](phan-c-ngach/04-buoc-3.md)

---

## Bước 4 · Làm 10 video — 6 tuần

Đồng hồ 2 giờ đã hết. Từ đây không chọn nữa.

```
10 video · cùng KHUÔN · 20+ phút · đăng đều · không đổi ANGLE
sau 10 video: có video nào vượt 20.000 view chưa?
   có   →  đi tiếp (ô 5 trên bản đồ)
   chưa →  về bước 3, lấy nhóm số 2
```

**Đào sâu →** [Bước 4 · Làm 10 video](phan-c-ngach/05-buoc-4.md)

---

## Kết quả sau 2 giờ

|  |  |
| --- | --- |
| **Thị trường** | một dòng |
| **KHUÔN** | một câu tiêu đề có một chỗ trống |
| **ANGLE** | câu hỏi mọi video đều trả lời |
| **Nhóm chủ đề** | một nhóm đã qua cửa |
| **3 chủ đề mở màn** | đã gõ thử |

Cập nhật lần cuối: 2026-09-12
