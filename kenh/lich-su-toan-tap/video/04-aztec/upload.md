# Video 4 — tải lên YouTube (upload.md)

Soát mô tả + thumbnail: 22/10/2026 ~23:45 (agent độc lập). **ĐÃ TẢI LÊN 26/10/2026 ~16:40 — https://youtu.be/yq1wPOZHmBo — Scheduled 26/10/2026 23:00 giờ VN (GMT+7).**

> **26/10/2026: USER CHỐT THUMBNAIL C làm chính, KHÔNG A/B test.** A, B dưới đây chỉ để tham khảo.
>
> (Ghi chú cũ) **THUMBNAIL USER CHƯA DUYỆT.** Cả A và B do agent soát vẽ bằng code (`thumbnails/make_aztec_thumbs.py`: SVG → Chrome headless → PIL), không ảnh AI, không ảnh ngoài. Bản app sinh cũ giữ ở `app/data/videos/5/thumbnail-app-old.jpg`.
>
> **Mô tả trong app (`metadata.txt`, `package`) CHƯA sửa**: app không có lệnh sửa riêng mô tả. Lệnh duy nhất là "repack", tức ráp và render lại, và không được chạy khi render 4K đang chạy. Khi đăng: dán mô tả từ file NÀY, không lấy từ `metadata.txt`.

## Tiêu đề
```
Why the Aztec Empire Fell — The ENTIRE History
```
(46 ký tự.) Tiêu đề phụ để test A/B sau:
```
Why the Aztec Empire Fell in Just 2 Years
```
("2 years" = Cortés rời Cuba tháng 2/1519 → Tenochtitlan thất thủ 13/8/1521, thực tế ~2,5 năm; bảng fact không có cụm "2 years". Xem mục Nghi ngờ.)

## Mô tả (bản cuối — dán nguyên khối, 2701 ký tự / giới hạn 5000)
```
Why did the Aztec Empire fall? This is the entire history of the Aztec Empire, from the Mexica's beginnings on a swampy little island and the Triple Alliance of 1428 to Moctezuma II, Cortés, smallpox and the siege of Tenochtitlan. See how an empire that ran on tribute from nearly 40 provinces and about 400 towns was brought down not just by a few hundred Spaniards, but by the people who paid that tribute and the people who refused to.

Subscribe for more deep dives into the rise and fall of history's great empires.

00:00 A Cannon Over Tenochtitlan
00:19 Back to a Swampy Little Island
00:37 The Legend of Aztlan
00:57 Paying Tribute to the Tepanecs
01:29 A New Tepanec King
01:53 1428: The Triple Alliance
02:33 An Island That Kept Growing
02:58 40 Provinces, 400 Towns
03:36 No Garrisons, No Governors
03:51 Tlaxcala Refuses
04:22 Moctezuma II Takes the Throne
05:01 1519: Cortés Sails From Cuba
05:26 The Totonac Tax Visit
06:02 Tlaxcala Fights the Spanish
06:35 1520: It All Comes Apart
07:08 Retreat to Tlaxcala
07:26 Smallpox
08:02 Texcoco Switches Sides
08:28 Flipping the Tribute Arrows
08:44 The Three-Month Siege
09:11 What the Payers Got
09:39 An Empire of 90 Years
10:13 Who Really Brought It Down
10:46 Next Time

Image credits:
- Unknown Nahua painter, Codex Mendoza fol. 2r – founding of Tenochtitlan (c. 1541). Bodleian Library via Wikimedia Commons / Public domain
- Friedrich Peypus (printer), after a drawing sent with Cortés' second letter, Map of Tenochtitlan and the Gulf of Mexico (1524). Wikimedia Commons / Public domain
- Unknown Nahua painter, Codex Mendoza fol. 46r – tribute of Tochtepec (c. 1541). Bodleian Library via Wikimedia Commons / Public domain
- Unknown native illustrator (Diego Durán ms.), Codex Durán fol. 152 – coronation of Moctezuma II (c. 1579–1581). Biblioteca Nacional de España via Wikimedia Commons / Public domain
- Unknown native illustrator (Diego Durán ms.), Codex Durán – Malintzin speaking for Cortés (c. 1579–1581). Biblioteca Nacional de España via Wikimedia Commons / Public domain
- Tlaxcalan painters, Lienzo de Tlaxcala – Cortés and Malintzin receive Tlaxcalan lords (16th-c. original lost; later copy). Wikimedia Commons / Public domain
- Unknown native illustrator (Diego Durán ms.), Codex Durán – building Cortés' brigantines (c. 1579–1581). Biblioteca Nacional de España via Wikimedia Commons / Public domain
- Nahua painters of Huejotzingo, Huexotzinco Codex (1531). Library of Congress via Wikimedia Commons / Public domain
- Gary Todd, Coyolxauhqui Stone, Museo del Templo Mayor (photo 2012). Wikimedia Commons / CC0
- Emmanuel Eslava, Paisaje del canal y chinampas en Xochimilco (photo 2015). Wikimedia Commons / CC BY-SA 4.0
```

## Tag (12 tag, 210 ký tự)
```
Aztec Empire, why the Aztec Empire fell, fall of the Aztec Empire, Aztec history, Tenochtitlan, Mexica, Moctezuma II, Cortés, Spanish conquest of the Aztecs, Tlaxcala, Aztec Triple Alliance, history documentary
```

## File
| Thứ | Đường dẫn | Ghi chú |
|---|---|---|
| Video | `app/data/videos/5/video.mp4` | BẢN CUỐI (23/10 00:50): 4K 3840×2160, 11:01 (661,2 s), 2,6 GB — đã sửa soát hình 3 vòng, có đuôi kết 8 s + lớp giấy đứng yên. KHÔNG bấm "Ráp lại" trong app. |
| **Thumbnail C (CHÍNH, user chốt 26/10)** | `kenh/lich-su-toan-tap/video/04-aztec/thumbnails/thumb-C.jpg` = `app/data/videos/5/thumbnail.jpg` | 1920x1080, vẽ bằng code (`make_thumb_C.py`). Chiến binh Mexica cận mặt hoảng sợ + Cortés cười nham hiểm + đám đồng minh bản địa + mũi tên đỏ; chữ "THEY TURNED / ON US!". Không A/B test. |
| Thumbnail A (cũ, bản sao `app/data/videos/5/thumbnail-A-old.jpg`) | `kenh/lich-su-toan-tap/video/04-aztec/thumbnails/thumb-A.jpg` = `app/data/videos/5/thumbnail.jpg` | 1920x1080. Tenochtitlan trên hồ lúc hoàng hôn năm 1521. Templo Mayor đền đôi: Tlaloc lam–trắng bên trái (phía bắc), Huitzilopochtli đỏ bên phải (phía nam). Có khói bốc từ thành, brigantine Tây Ban Nha, xuồng chiến binh Mexica và núi lửa Popocatépetl/Iztaccíhuatl. Chữ "WHY DID IT / FALL?" (kiểu thumb-C video 3). Bản nhỏ: `thumb-A-320.jpg`. **User chưa duyệt.** |
| Thumbnail B (test A/B) | `kenh/lich-su-toan-tap/video/04-aztec/thumbnails/thumb-B.jpg` | 1920x1080. Templo Mayor đền đôi làm biểu tượng ở giữa + "AZTECS" serif kem + "1428" "1521" vàng (kiểu thumb-G video 2; năm theo facts-final: đế chế 1428–1521). Bản nhỏ: `thumb-B-320.jpg`. **User chưa duyệt.** |
| Phụ đề (CC) | `app/data/videos/5/subtitles.srt` | Tải lên làm phụ đề CC tiếng Anh. KHÔNG in phụ đề lên hình. |

## Cài đặt khi đăng (Chrome "voicon-youtube")
- Audience: **No, it's not made for kids**
- Altered or synthetic content: **No**
- Paid promotion: **No**
- Category: **Education** · Video language: **English** · Caption: tải `subtitles.srt`
- Playlist: **The ENTIRE History**
- End screen: bắt đầu tại **10:47**. Cảnh 76 ("Next time… / Subscribe so you don't miss how it fell.") bắt đầu ở 10:46,68 trong voice.srt. End screen kéo tới hết video ≈ 11:01 (14 s, nằm trong 20 s cuối, ≥ 5 s). 2 phần tử: **Video** = video trước của kênh (video 3 Macedonian, https://youtu.be/Q6jhPG-fLK8) bên TRÁI + **Subscribe** bên PHẢI.
- Lịch: **Scheduled — Thứ Bảy 24/10/2026, 12:00 ET (= 23:00 giờ VN)**.
- Sau khi đăng: ghi số liệu ở giờ 24 và giờ 48.

## Đã sửa so với mô tả app sinh
1. Chương `00:19 A Swampy Little Island` chỉ dài 7 s (00:19→00:26), dưới mức tối thiểu 10 s của YouTube. Đã gộp với `00:26 The Whole Story in Brief` thành **`00:19 Back to a Swampy Little Island`** (18 s). Còn 24 chương, chương ngắn nhất 15 s, mốc tăng dần, bắt đầu 00:00.
2. Credit Lienzo de Tlaxcala: "(16th-c. original, lost — later copy)" → "(16th-c. original lost; later copy)" cho rõ nghĩa.
3. Thêm tag "why the Aztec Empire fell" (11 → 12 tag).

## Đã soát, giữ nguyên
- 2 dòng đầu có tên chính + từ khoá ("Why did the Aztec Empire fall? … entire history of the Aztec Empire …"). Các số "nearly 40 provinces and about 400 towns" và "1428" khớp facts-final.json.
- Mốc chương khớp câu mở đầu từng đoạn trong voice.srt (lệch ≤ 1 s). Chương cuối `10:46 Next Time` đúng với lời đọc "Next time, we'll follow another empire that looked unbeatable… right up until it wasn't. Subscribe…". Đây là lời hẹn chung, không nêu tên video, nên giữ tên chương. Nhờ đuôi 8 s, chương cuối dài ≈ 15 s.
- Image credits đủ 10 ảnh thật: 10 cảnh kind=photo (6, 20, 24, 32, 38, 43, 57, 66, 67, 70) ứng với 10 file `photo-0NN.jpg` trong app. Mỗi ảnh có tác giả + giấy phép (8 Public domain, 1 CC0, 1 CC BY-SA 4.0), đã đối chiếu `audit-photos.json` (Commons API). Ảnh Florentine Codex (cảnh 52) KHÔNG dùng trong bản cuối vì cảnh 52 là kind=code, nên không ghi credit là đúng.
- Không có câu "NO AI", không có link lạ.

## Nghi ngờ còn lại
- Tiêu đề phụ "in Just 2 Years": thực tế 2/1519 → 8/1521 ≈ 2,5 năm. Muốn chắc thì dùng "in Under 3 Years".
- Chương cuối "Next Time": lời đọc hứa "another empire" nhưng chưa có video 5 được hẹn. Nếu video 5 không phải một đế chế "trông bất khả chiến bại" thì cân nhắc đổi tên chương thành "Final Thoughts".
- Thumbnail B không nêu câu hỏi "tại sao sụp đổ" (chỉ có tên + năm), làm theo yêu cầu test A/B kiểu thumb-G; tiêu đề vẫn hỏi "Why… Fell".
- Mô tả trong app sẽ lệch với file này cho tới khi repack. Repack sẽ sinh lại 2 chương cũ 00:19/00:26 từ chapter_titles.
