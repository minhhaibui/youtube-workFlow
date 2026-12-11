<!-- Nguồn: https://guide.rxstudio.vn/phan-a-studio/nhom-3-ve-anh — tải bằng scripts/sync_guide.py, đừng sửa tay (sẽ bị ghi đè) -->

# Vẽ ảnh (G-Labs) — ô ⑥ và ⑦

Đây là hai ô bạn **ra khỏi Studio**: **⑥ Nhân vật + bối cảnh** (màn *Dàn diễn viên & phim trường*) và **⑦ Cảnh**. Studio không vẽ hộ ở làn 0 đồng — nó đưa prompt, bạn vẽ ở **app G-Labs** trên máy, rồi nạp ảnh về. Hai ô là **hai màn riêng trên ray**, cùng một dải **ba bước ngang** ở đầu màn:

```
Xuất prompt  →  vẽ ở app G-Labs  →  Nạp ảnh về
```

| Ô | Vẽ gì | Bao nhiêu | Khi nào mở |
| --- | --- | --- | --- |
| **⑥ · Ảnh gốc** | nhân vật + bối cảnh — *vẽ 1 lần, dùng lại cho mọi cảnh* | ~10-20 ảnh | ngay sau cổng Dàn diễn viên |
| **⑦ · Ảnh cảnh** | từng cảnh của video, mỗi cảnh **một dòng** (ảnh nhỏ · câu lời · bối cảnh · độ dài) | 200-400 ảnh | **tự mở** khi ⑥ đủ ảnh — thiếu vẫn mở, xem hộp bên dưới |

> **Ô ⑥ thiếu ảnh gốc thì sao? — vẫn vẽ, có nhãn (luật 17/09/2026)**
>
> Nhân vật hay bối cảnh **chưa có ảnh gốc** thì cảnh có họ **vẫn được vẽ**, chỉ là mặt / bối cảnh có thể lệch giữa các cảnh. Ô ⑦ hiện băng vàng *“N nhân vật/bối cảnh chưa có ảnh gốc — M cảnh có họ vẫn vẽ”* kèm nút **Về ô 6 nạp ảnh**. Nạp ảnh gốc ở ô ⑥ rồi vẽ lại đúng những cảnh đó là kịp — không phải làm lại cả lượt.

> **Không cần cài webhook, không có 'Studio tự bắn'**
>
> Tài liệu trước 22/07/2026 có đường thứ hai: Studio bắn prompt qua webhook, app vẽ ~10 luồng, cần dán URL + API key. Đường đó **đã gỡ** — nghẽn 6-10 kết nối, chưa ai dùng. Giờ chỉ còn đường dán tay: app tự bung ~100 luồng, không cài gì.

Điều kiện: **app G-Labs đang mở** + đã đăng nhập tài khoản Google.

---

## Ba bước — làm ở ô ⑥, rồi lặp ở ô ⑦

### 1. Xuất prompt

Đầu màn có nút **Xuất prompt** — ở ô ⑥ tách *prompt nhân vật* và *prompt bối cảnh*; ở ô ⑦ nút ghi sẵn số còn thiếu (*Xuất prompt · 37 thiếu*), tức là **chỉ xuất những cảnh chưa có ảnh**. Mỗi hàng một prompt, tên file cần đặt ghi ngay trong prompt (`narrator.png`, `scene-12.png`). Nút xanh ở dock cũng là nút này khi tới lượt bạn vẽ.

### 2. Vẽ ở app G-Labs

Mở app → tab **Flow Ảnh** → **Nhập danh sách prompt** → dán → **CHẠY**. App vẽ hàng loạt.

**Ô ⑦ cần bộ ảnh gốc nằm trong app.** Trước khi dán prompt cảnh, bấm **tải bộ ảnh gốc về máy** (`.zip`, nút ở ô ⑥) rồi nạp vào **Kho ảnh** của app. **Giữ nguyên tên file** — app khớp ảnh tham chiếu với prompt theo đúng tên. Studio cảnh báo thẳng nếu bạn chưa tải: *“vẽ luôn thì mặt nhân vật sẽ đổi mỗi cảnh”*.

### 3. Nạp ảnh về

Ảnh app vẽ xong nằm trong thư mục tải về. Bấm **Nạp ảnh về** chọn cả loạt — Studio đọc **số cảnh / tên trong tên file** để xếp vào đúng dòng. Bản local còn cách thả file vào thư mục `drop/<kênh>/images/` rồi bấm **Quét ảnh đã thả**.

Đầu màn đếm ngay *41/78 ảnh đã về · 37 còn thiếu*; chip **Còn thiếu** lọc ra đúng những dòng trống. Dán lại chỉ những cảnh đó (**Xuất prompt · N thiếu**). Đủ rồi thì nút dock đổi thành **Sang Giọng**. Chưa đủ mà muốn đi tiếp: dock có nút **Bỏ N cảnh · sang Giọng** — cảnh bị bỏ **không có trong video** (không phải ô đen), nên chỉ bỏ khi cảnh đó thật sự thừa.

Ô ⑥ · Ảnh gốc — nhân vật & bối cảnh · 17/17 ✅Ô ⑦ · Ảnh cảnh · 104/106 · 2 còn thiếunarratorquán cà phêvăn phòng…scene-1scene-2scene-3còn thiếu…Xuất prompt · 2 thiếuNạp ảnh về · Sang Giọng⭐ trên ảnh ô ⑥ = giữ ảnh này cho video sau. Ảnh không ⭐ sẽ bị dọn khi mở video mới.

Ô ⑥ và ô ⑦ cùng một dải ba bước. Ô trống viền đỏ; chip Còn thiếu lọc ra đúng những ô đó.

![Ô 6 Dàn diễn viên và phim trường: nhân vật và bối cảnh của video, mỗi ảnh ghi dùng ở mấy cảnh](../shots/33-cong-casting.png)

Ô ⑥ Dàn diễn viên & phim trường — nhân vật + bối cảnh đã vẽ, mỗi ảnh ghi “dùng ở N cảnh”. Bấm ô đã xong trên ray là mở hộp xem lại; nút Sửa tay / Chạy lại ghi rõ mất gì.

![Hộp xem lại ô 7: lưới 78/78 ảnh cảnh đã vẽ, nút Sửa tay và Chạy lại ghi rõ mất gì](../shots/32-luoi-anh.png)

Xem lại ô ⑦ (bấm ô đã xong trên ray) — lưới ảnh cảnh đã vẽ; Sửa tay thay ảnh từng cảnh không gọi AI, Chạy lại ghi rõ mất gì. Lúc đang vẽ, màn ô ⑦ là danh sách từng cảnh một dòng với chip Còn thiếu · Gợi ý clip · Có clip Veo.

## Lớp 2 của ô ⑦ — clip Veo (tuỳ chọn, cho video sau)

Ảnh tĩnh + zoom chậm là đủ cho video đầu. Khi muốn vài cảnh **động thật**, ô ⑦ có lớp thứ hai: biến ảnh cảnh thành **clip Veo** qua chính app G-Labs. Ray **không thêm ô** — vẫn là ô ⑦.

| Bước | Làm gì |
| --- | --- |
| 1 · Chọn cảnh | Máy gắn nhãn vàng **đáng làm clip** cho cảnh có chuyển động (chip *Gợi ý clip · N*, chọn mức nhiều / vừa / ít). **Bạn quyết, máy không tự chọn.** |
| 2 · Tải 2 thứ theo lô | Cảnh chia **3 lô 4s / 6s / 8s** theo độ dài cảnh (clip luôn ≥ cảnh, gói chỉ cắt). Mỗi lô: **Tải prompt .txt** + **Tải ảnh .zip**. Tên ảnh trong zip là **mã 3 chữ** của cảnh, khớp đúng chữ trong prompt — app G-Labs đính ảnh theo tên, đổi tên là lạc. |
| 3 · Vẽ ở app | G-Labs → **Ảnh/Video thành phần → Video** · độ dài đúng lô · 1080p · giọng nói: **Không chọn** (giọng đọc file mới là trục chính). |
| 4 · Thả clip về | Nạp clip vào ô lô — Studio khớp theo tên `scene-N` hoặc phiếu thứ tự lô; **sai lô báo không nhận**. Chip *Có clip Veo · N* đếm. |

Trong gói CapCut, clip nằm **lằn 2 trên ảnh**, cắt đúng độ dài cảnh, **tiếng clip tắt** (bật lại từng clip trong CapCut nếu muốn). Clip ngắn hơn cảnh thì phần dư lộ ảnh tĩnh bên dưới — không hỏng. Nạp clip **sau** khi đã xuất gói thì ô ⑨ báo *N clip Veo mới — Ráp lại*.

> **Thử 1 cảnh trọn đường trước khi làm 40**
>
> Chọn đúng một cảnh *đáng làm clip*, đi hết 4 bước, xem clip về đúng cảnh, ráp, mở CapCut thấy lằn 2. Rồi mới mở cả lô — đây là thứ tự Hiếu đi tay lần đầu, bắt được 7 vấp trước khi ai tốn quota.

> **⭐ — chỉ ảnh gốc bấm ⭐ mới sống qua video sau**
>
> Trên mỗi ảnh ở ô ⑥ có nút ☆/⭐. Bấm ⭐ = ảnh đó vào **kho kênh**, video sau tự dùng lại (0 đồng, mặt không đổi). Không bấm = Studio **dọn vào thùng rác khi bạn mở video mới**. Người dẫn (narrator) luôn được giữ, không cần bấm. Trước khi mở video mới, Studio in ra số ảnh “sẽ mất” — đọc dòng đó.

> **Làn API thì máy vẽ hộ — nhưng tốn tiền thật**
>
> Kênh chọn làn **API** ở cổng chọn làn thì Studio tự vẽ cả hai đợt, ~$0,60/ảnh — video 200 cảnh ≈ 3 triệu đồng. Thumbnail và mascot luôn đi API (ít ảnh). Chọn làn 1 lần cho cả kênh — xem [Các cổng duyệt](../phan-a-studio/cong-duyet.md).

## Khi app báo lỗi

| App/Studio báo | Nghĩa là | Làm gì |
| --- | --- | --- |
| **Hết tài khoản hoạt động** | Tài khoản Google **đăng xuất / hết quota** | Đăng nhập lại, thêm tài khoản, hoặc chờ sang ngày |
| **Vi phạm chính sách** | Google chặn prompt (bạo lực/máu me) | Sửa mô tả cảnh ở cổng Phân cảnh → copy lại prompt cảnh đó — dán y nguyên sẽ lỗi tiếp |
| Ảnh về **không giống nhân vật** | Bộ ảnh gốc chưa nạp vào app, hoặc đã đổi tên file | Tải bộ ảnh gốc về → nạp vào Kho ảnh, giữ nguyên tên |
| Studio báo **N còn thiếu** | App bỏ sót, hoặc tên file không có số cảnh | Chip *Còn thiếu* → **Xuất prompt · N thiếu** → dán lại → nạp về |
| Clip Veo **sai lô, không nhận** | Clip 6s thả vào lô 4s, hoặc tên file không có `scene-N` | Nạp đúng lô; giữ tên G-Labs xuất ra |

## Vì sao ảnh phải nhất quán

Studio đính **ảnh gốc của chính kênh bạn** (nhân vật + bối cảnh) vào prompt mỗi cảnh, để 200-300 cảnh trông cùng một kênh. Chất vẽ thì đi qua **chữ** (4 ô chất vẽ + câu khoá phong cách) và **mode hình ảnh** — KHÔNG mượn ảnh của kênh khác, vì làm vậy máy bê luôn cả nội dung của họ. Xem [Hồ sơ hình ảnh](../phan-a-studio/ho-so-visual.md) và [Nhất quán hình ảnh](../phan-b-faceless/hinh-anh-nhat-quan.md).

---

*Cập nhật: 2026-09-18*

Cập nhật lần cuối: 2026-09-18
