<!-- Nguồn: https://guide.rxstudio.vn/phan-c-ngach/03-buoc-2 — tải bằng scripts/sync_guide.py, đừng sửa tay (sẽ bị ghi đè) -->

# Bước 2 · Kênh làm thước + Kho gộp

**Hỏi:** ai đủ tư cách **làm thước** cho tôi đo chủ đề?

**Mất:** ~50 phút · **Cửa:** 2 · **Prompt:** 1

## Làm gì — theo thứ tự

```
1. Gõ chính cụm chữ ở bước 1 lên YouTube → ra thêm 3-6 kênh
2. Chấm 2 cửa cho từng kênh → kênh nào VÀO KHO
3. Dán video của các kênh vào kho → sheet tự đổi ra BỘI SỐ
```

> **Bật bộ lọc 'Năm nay / 1 năm qua' khi gõ**
>
> YouTube có nút **Bộ lọc → Ngày tải lên**. Bật nó lên.
>
> **Vì sao:** không lọc thì kết quả bị mấy kênh giáo dục lớn cũ chiếm chỗ — họ có
> đúng một video mang cụm đó từ 2016, 2019, và **không hề chạy khuôn như một hệ
> thống**. Nhặt nhầm mấy kênh đó là hỏng cả bước 2.
>
> Đo trên bản mẫu: bật lọc thì **10/11 kênh vẫn hiện**, cả 4 kênh làm thước đều còn.
>
> ```
> Mặc định        bật lọc
> Ra dưới 3 kênh  →  TẮT lọc, gõ lại
> ```
>
> Đủ 3-6 kênh mới là cái quan trọng nhất. Thiếu số thì bỏ lọc.

> **Nhặt theo TIÊU ĐỀ, không theo thứ tự YouTube xếp**
>
> YouTube sẽ trả về cả video cùng chủ đề nhưng **không mang cụm chữ** của bạn. Bỏ qua
> chúng, dù chúng đứng đầu và nhiều view. Bạn đang đi tìm **kênh chạy khuôn**, không
> đi tìm video hay.

---

## Hai luật của bước này

```
1  PHẢI ĐỦ 3 KÊNH TRỞ LÊN
   Một kênh là n=1 — số rút ra có thể chỉ là thói quen của một người.

2  CÙNG KHUÔN, KHÁC CHỦ ĐỀ
   cùng khuôn khác chủ đề  →  thấy chỗ nào đông, chỗ nào trống   ✅
   cùng một chủ đề         →  chỉ thấy MỘT ô, không so được gì   ⛔
```

---

## Hai cửa — chấm cho TỪNG kênh

### Cửa 1 — có chạy đúng khuôn đó không

**Cụm mở đầu dài nhất lặp quá nửa** — VÀ cụm đó **phải chứa khuôn của bạn**.

> **⭐ Hai vế, thiếu vế sau là kênh CA NHẠC lọt vào kho**
>
> Ở bước 1 bạn hỏi *“kênh này có khuôn nào không”* — vì lúc đó chưa biết khuôn là gì.
> Ở bước 2 thì **đã biết rồi**, nên câu hỏi đổi thành *“kênh này có chạy **khuôn của
> tôi** không”*.
>
> ```
> 🔴 THIẾU VẾ SAU   "cụm mở đầu lặp quá nửa"                → khuôn NÀO cũng qua
> 🟢 ĐỦ HAI VẾ      "lặp quá nửa VÀ cụm đó chứa khuôn tôi"  → chỉ khuôn của tôi
> ```
>
> Chạy thật, khuôn `"If you see ___"` sân Mỹ. Thiếu vế sau thì con này lọt vào kho:
>
> ```
> ThreeDaysGraceVEVO   1,44tr sub   cụm "three days grace" lặp 20/20
>                      99 video · trung vị 1.354.753 view
> ```
>
> Kênh **ca nhạc**. Nó lặp cụm mở đầu 20/20 vì **tên ban nhạc** đứng đầu mọi tiêu đề.
> Vào kho là 99 video triệu view **nuốt trọn mọi nhóm** ở bước 3.
>
> ⚠️ **Sheet không báo gì cả.** Cột *Quá nửa?* hiện `CÓ`, cột *VÀO KHO?* hiện
> `VAO KHO`, tất cả xanh. Bạn chỉ thấy một cái tên lạ mà view lại đẹp.
>
> Cách soát nhanh: nhìn cột **Cụm mở đầu lặp** ở tờ 1 — mọi dòng phải **chứa khuôn của
> bạn**. Dòng nào lặp một cụm khác thì xoá kênh đó đi.

> **Kênh chạy khuôn KHÁC thì loại, dù nó mạnh**
>
> Nhiều kênh có khuôn riêng nhưng không phải khuôn của bạn. Ví dụ thật — kênh
> **20 Minute Professor**:
>
> ```
> All of Human Psychology Explained in 20 Minutes    420.815
> The Entire Human Body Explained in 20 Minutes      167.314
> The Entire History of Drugs in 23 Minutes          678.989
> ```
>
> Khuôn của nó là `___ Explained in [N] Minutes`, và chủ đề nhảy từ tâm lý sang vũ
> trụ sang cơ thể. Cụm `"The Entire History of"` chỉ lặp **2/8** → loại.
>
> **Vì sao phải loại dù nó có view đẹp:** bội số chia view cho **trung vị của chính
> kênh đó**. Kênh chạy nhiều khuôn thì trung vị của nó là số **pha trộn** — chia cho
> một mốc pha trộn thì bội số ra vô nghĩa.
>
> Đo thật trên loại kênh này: bội số ra từ **×0,9 đến ×751**, trong khi kho sạch chỉ
> nằm trong **×0,46 → ×1,26**. Một dòng lọt vào là nuốt trọn cả nhóm.

Lấy **mọi kênh qua cửa này**, kể cả kênh đang tụt — nó vẫn **chiếm chỗ** trong
làn. Chỉ bỏ kênh không chạy khuôn.

> Vì sao luật lọc phải cố định trước: cùng một đống dữ liệu, ba cách lọc kênh khác
> nhau đã ra ba kết luận khác nhau. Chọn theo cảm giác là tự chọn kết luận.

### Cửa 2 — có đủ video ĐÃ ĂN XONG không

```
≥ 5 VIDEO đã đăng ĐƯỢC HƠN 3 THÁNG   VÀ   trung vị của đám đó ≥ 20.000 view
```

> **Đọc cho đúng chiều — đây KHÔNG phải lọc kênh mới**
>
> ```
> 🔴 ĐỌC SAI   "chỉ lấy kênh mới, trong 3 tháng gần đây"
> 🟢 ĐỌC ĐÚNG  "chỉ lấy VIDEO đã đăng LÂU HƠN 3 tháng"   ← càng cũ càng tốt
> ```
>
> Ngược hẳn nhau. Cửa này **loại video mới**, không loại kênh cũ. Kênh chạy 5 năm mà
> video già đầy thì càng tốt.
>
> Hệ quả: kênh quá **mới** không làm thước được, vì chưa có video nào đủ già —
> kể cả chính kênh chỉ đường của bạn:
>
> ```
> Genius History        0 video quá 3 tháng   ← hạt giống, vẫn rớt
> 20 Minute Professor   0 video quá 3 tháng
> ```

> **Vì sao phải là video CŨ**
>
> Video mới đăng **chưa ăn xong view** — video dưới 2 tháng thường mới được chưa tới
> một phần ba lượng view cuối cùng của nó.
>
> Đưa nó vào kho là **dìm oan** đúng cái nhóm chủ đề nào tình cờ chứa nhiều video mới.
>
> **Vậy video mới mà viral thì bỏ phí?** Không. Nó đã làm xong việc của nó ở **bước 1** —
> cửa *“có ít nhất 1 video vượt 20.000”* không giới hạn tuổi. Video viral dùng để chứng
> minh **khuôn ăn được**; kho dùng để so **chủ đề nào ăn hơn**. Hai việc khác nhau.

> **Đừng đo trên '20 video mới nhất'**
>
> Bẫy dễ mắc nhất ở bước này. Kênh đăng đều thì 20 video mới nhất **toàn video chưa
> đủ tuổi** — trung vị tụt, bạn loại oan một kênh đang rất khoẻ.
>
> Chỉ đếm video đã quá 3 tháng.

### Bước này KHÔNG có cửa tuổi kênh

Bước 1 đòi kênh dưới 24 tháng. **Bước 2 thì không** — kênh 5 năm tuổi vẫn làm thước
tốt, vì bội số chia view cho trung vị của chính kênh đó nên lợi thế sub tích luỹ bị
triệt tiêu hết.

---

## Bảng thật — bản mẫu

Khuôn `"The Entire History of ___"`, thị trường Mỹ — **số chốt ngày 2026-09-07**:

> Cột *video quá 3 tháng* **nhích lên theo thời gian**: sheet dùng `TODAY()`, nên mỗi
> tuần lại có thêm video vượt mốc. Bạn mở bản mẫu sau ngày trên thì con số sẽ lớn hơn
> bảng này — **đó là đúng, không phải hỏng**. Cái không đổi là ai vào kho, ai bị loại.

| Kênh | Cụm lặp | Video quá 3 tháng | Trung vị |  |
| --- | --- | --- | --- | --- |
| This Is History | 18/20 | 31 | 770.817 | 🟢 vào kho |
| The Entire History | 14/16 | 12 | 193.568 | 🟢 vào kho |
| Beginning To Now | 10/12 | 9 | 3.101.952 | 🟢 vào kho |
| Majestic Studios | 10/18 | 7 | 906.373 | 🟢 vào kho |
| **The Origins of History** | **20/20** | 16 | **7.108** | 🔴 **loại** |
| **Genius History** *(kênh chỉ đường)* | 5/9 | **0** | — | 🔴 **loại** |

```
Origins         khuôn HOÀN HẢO 20/20, đủ video — rớt vì trung vị 7.108 < 20.000
Genius History  chính kênh chỉ đường cũng rớt: quá mới, chưa có video nào đủ tuổi
```

---

## Đổi view ra BỘI SỐ trước khi gộp

```
🔴 SAI    gộp view thô của các kênh
          → trung vị các kênh chênh nhau tới 75 LẦN
          → gộp view thô = chỉ đang đo "kênh nào to"

🟢 ĐÚNG   mỗi video →  view ÷ trung vị CỦA CHÍNH KÊNH ĐÓ
          → "video này ăn gấp mấy lần mức thường của kênh nó"
          → giờ mới so được kênh 47.300 sub với kênh 322.000 sub
```

Trong sheet, cột **BỘI SỐ** tự tính. Bạn chỉ dán bốn cột: **kênh · tiêu đề · view ·
ngày đăng**.

> **⚠️ Đổi ngôn ngữ Google Sheets sang US TRƯỚC KHI DÁN**
>
> Sheets để ngôn ngữ Việt Nam thì **dấu phẩy = thập phân, dấu chấm = phần nghìn** —
> ngược hẳn với số Claude xuất ra. Dán vào là số vỡ mà không báo lỗi:
>
> ```
> 976,000     →  976          (đọc thành "976 phẩy 000")
> 15/06/2025  →  chữ, không phải ngày
> ```
>
> View vỡ 1.000 lần thì trung vị vỡ theo, bội số vỡ theo, cả bước 3 vô nghĩa — mà
> nhìn bảng **không thấy gì bất thường**. Ngày mà thành chữ thì cột *đã quá 3 tháng*
> trống trơn, cả kho không có video nào vào.
>
> Cách bắt tại chỗ: dán xong nhìn cột **NGÀY ĐĂNG** — số căn PHẢI là ngày thật, căn
> TRÁI là chữ. Và nhìn cột *đã quá 3 tháng* có hiện chữ `CÓ` không.
>
> ```
> Tệp  →  Cài đặt  →  Ngôn ngữ khu vực  →  United States  →  Lưu
> ```
>
> Đổi xong mới dán. **Xuất ra file Excel rồi copy sang cũng không cứu được** — hỏng
> xảy ra lúc dán vào Sheets, không phải lúc xuất.

> **⭐ Điền vào đâu — ĐÚNG THỨ TỰ NÀY, hai tờ nuôi lẫn nhau**
>
> Hai tờ nuôi nhau **vòng tròn**: tờ 2 nuôi tờ 1, rồi tờ 1 mới nuôi ngược lại cột
> bội số của tờ 2. Làm sai thứ tự là ngồi nhìn ô trống mà tưởng sheet hỏng.
>
> ```
> 1  TỜ 2-KHO   dán 4 cột thô (kênh · tiêu đề · view · ngày)
>               → cột BỘI SỐ vẫn TRỐNG. Bình thường, chưa tới lượt nó.
>
> 2  TỜ 1-KENH  dán BẢNG TỜ 1 của prompt 2 vào ô A16 — 4 cột, DỪNG Ở CỘT D
>               cột A tên kênh phải khớp ĐÚNG CHỮ với tờ 2
>               cột E trở đi sheet TỰ TÍNH — dán đè lên là hỏng
>
> 3  QUAY LẠI TỜ 2  → giờ cột BỘI SỐ mới hiện đủ
> ```
>
> Hai số *video quá 90 ngày* và *trung vị* prompt trả ở khối riêng chỉ để **đối chiếu
> bằng mắt** với cột F và G. Dán vào sheet là đè chết cửa “quá nửa”.

> **⭐ Hỏng ở đâu thì hỏi SHEET, đừng đoán — dòng SHEET TỰ SOI**
>
> Đi bộ thử 5 kiểu dán hỏng thì **cả 5 hiện y hệt nhau** — `loai` cả lượt, bội số
> trống sạch. Nhìn bảng không đoán ra được. Dòng **SHEET TỰ SOI** ở tờ 1 gọi thẳng
> tên bệnh:
>
> ```
> OK — 4 kenh vao kho, 59 video co boi so       →  đi tiếp
> LOI — cot E bi dan de len cong thuc           →  dán thừa cột, tải lại sheet
> LOI — cot NGAY DANG / cot VIEW co o dang CHU  →  chưa đổi ngôn ngữ US
> LOI — ten kenh o to 1 khong khop to 2         →  thừa dấu cách / sai chính tả
> CHUA DAN bang TO 1                            →  mới làm nửa việc
> KHONG kenh nao vao kho                        →  dữ liệu đúng, kênh thật sự rớt cửa
> ```
>
> Chỉ **dòng cuối** mới là kết quả thật. Mấy dòng trên đều là lỗi thao tác.

> **Tờ 2 có mấy cột vàng ở tận cột I trở đi — đừng đụng vào**
>
> Chúng chép view và bội số sang theo từng kênh, từng nhóm, để tờ 1 và tờ 3 lấy
> trung vị. Xoá đi là trung vị chết theo.
>
> Trước đây sheet tính trung vị bằng một loại công thức mà **Google Sheets không
> chạy được khi mở file `.xlsx`**: ba dòng ra rỗng, dòng còn lại ra trung vị của
> kênh khác — rồi cả cột bội số bị chia sai mà bảng vẫn đầy số trông rất hợp lý.
> Mấy cột phụ này là để không bao giờ dính lại chuyện đó.

> **Cột BỘI SỐ trống hết? Chưa hỏng đâu.**
>
> Bội số = view ÷ **mốc của chính kênh đó**, mà mốc nằm ở tờ 1. Tờ 1 chưa có tên kênh
> thì sheet không dò ra mốc, nên để trống cả cột.
>
> ```
> tờ 1 chưa gõ tên kênh        →  bội số trống HẾT
> gõ tên kênh SAI một chữ      →  bội số trống ĐÚNG kênh đó, các kênh khác vẫn hiện
> kênh bị loại (H = "loai")    →  bội số trống đúng kênh đó — cái này là ĐÚNG luật
> ```
>
> Trống cả cột thì xem lại việc 2. Trống một kênh thì soát chính tả tên kênh trước.

---

## PROMPT 2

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

---

Tiếp: [Bước 3 — Nhóm và cửa gõ](../phan-c-ngach/04-buoc-3.md). Đây là chỗ chọn thật.

Cập nhật lần cuối: 2026-09-09
