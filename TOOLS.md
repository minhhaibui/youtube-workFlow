# Danh sách công cụ

Toàn bộ công cụ, key và dịch vụ được nhắc trong [RX Studio Guide](docs/guide/README.md), xếp theo thứ tự bạn sẽ dùng.
Cột **Ô** là ô trên [Bản đồ 6 ô](docs/guide/lo-trinh.md). Đánh dấu `[x]` khi đã có hoặc đã cài.

> Giá lấy theo guide (cập nhật 09/2026). Guide ghi RPM, CPM và giá API là **ước lượng**, không phải bảng giá chính thức.

## 1. Tìm ngách (ô 1, 2 giờ, làm tay được hết)

| ✓ | Công cụ | Dùng để | Chi phí | Link / ghi chú |
|---|---|---|---|---|
| [ ] | **Tài khoản YouTube theo dõi** | Feed tự đẩy ra *kênh chỉ đường*. Sub sẵn các kênh cùng lĩnh vực | 0đ | ⏰ Lập **trước vài ngày** để feed kịp chín |
| [ ] | **YouTube search** | Gõ khuôn để gom kênh làm thước (bật *Bộ lọc → Ngày tải lên → Năm nay*); gõ thử chủ đề (đếm video >20.000 view trong 20 kết quả đầu) | 0đ | Chỉ dùng để **liệt kê sân**. Đừng dùng để kết luận chủ đề nào thắng |
| [ ] | **Apify** — actor cào kênh YouTube | Lấy tiêu đề · view · ngày đăng | Tặng $5 (khoảng 130 kênh), ~$0,038/kênh | [console.apify.com](https://console.apify.com). Input: `Direct URLs` = URL kênh · `Max videos` = 100 · `Max shorts` = **0** · `Max streams` = **0**. Copy từ tab **Table**, đừng xuất JSON vì hỏng dấu tiếng Việt |
| [ ] | **Claude chat** | Chạy [4 prompt](prompts/) | Bản miễn phí là đủ | Mỗi prompt một **chat mới** |
| [ ] | **Sheet TIM-NGACH** | 4 tờ: 1-KENH · 2-KHO · 3-NHOM · 4-10VIDEO. Tự tính bội số, trung vị, chấm xanh/đỏ | 0đ | [Bản trống](templates/TIM-NGACH.xlsx) · [Bản mẫu đã điền (Mỹ)](docs/guide/sheet/TIM-NGACH-MAU-US.xlsx). Google Sheets: đổi **Ngôn ngữ khu vực → United States** trước khi dán |
| [ ] | `scripts/kiem_apify.py` | Chạy 3 phép kiểm dữ liệu Apify (trường trống, bị cắt 100 dòng, Shorts) trước khi dán vào prompt | 0đ | Script trong repo này |

## 2. Key (dán vào RX Studio → *API Key của bạn*, ô 2)

Studio chạy bằng key của chính bạn (BYOK). Có **4 ô**:

| ✓ | Key | Bắt buộc? | Dùng để | Lấy ở đâu | Chi phí |
|---|---|---|---|---|---|
| [ ] | **Claude (cổng bán lẻ)** | ✅ | Viết, phân tích, vẽ thumbnail | [api.shopaikey.com](https://api.shopaikey.com) | theo lượng dùng |
| [ ] | **Claude chính hãng** (dùng để nhìn ảnh) | ✅ | Rút luật thumbnail từ 3 kênh thước + soi chữ trên thumbnail | [console.anthropic.com/settings/keys](https://console.anthropic.com/settings/keys) | ~721đ/lần nhìn (~$8 cho 100 video) |
| [ ] | **Apify** | ✅ | Rút bản sắc kênh mẫu | [console.apify.com](https://console.apify.com) | tặng $5 |
| [ ] | **YouTube Data API** | ✅ | Trạm Tìm Niche + lấy thumbnail kênh thước | [console.cloud.google.com](https://console.cloud.google.com) → ENABLE → Credentials → API key, *Application restrictions* = **None** (không thì lỗi 403) | **Miễn phí**, 10.000 lượt/ngày (~6 lượt Tìm Niche) |
| [ ] | ElevenLabs *(tuỳ chọn)* | ⭕ | Cho Studio tự đọc giọng | elevenlabs.io | theo gói |
| [ ] | `STT_API_KEY` *(tuỳ chọn, chỉ bản chạy trên máy)* | ⭕ | Máy nghe lại file giọng để dò mốc | `.env` | ~$0,006/phút. Không cần nếu có `.srt` |

Hai ô Claude là **hai key khác nhau**, đừng dán trùng. Giọng đọc không cần key.

## 3. Nền tảng sản xuất (ô 2 → 3)

| ✓ | Công cụ | Dùng để | Chi phí | Ghi chú |
|---|---|---|---|---|
| [ ] | **RX Studio** | Dây chuyền 9 ô: chủ đề → tiêu đề/thumbnail → research → kịch bản → chia cảnh → nhân vật → cảnh → giọng → gói CapCut | Mã đăng nhập học viên + key của bạn | [rxstudio.vn](https://rxstudio.vn). Không có Studio thì xem *Đường tay* bên dưới |
| [ ] | **App G-Labs** (đăng nhập Google) | Vẽ ảnh gốc (~10-20) + ảnh cảnh (200-400/video) | **0đ** | Tab **Flow Ảnh** → Nhập danh sách prompt → CHẠY. App tự chạy ~100 luồng (~10 luồng mỗi tài khoản Google). Nạp **bộ ảnh gốc** vào Kho ảnh và **giữ nguyên tên file**, không thì mặt nhân vật đổi mỗi cảnh |
| [ ] | **Veo** (qua G-Labs) *(tuỳ chọn)* | Biến vài cảnh thành clip 4s / 6s / 8s | quota Google | G-Labs → Ảnh/Video thành phần → Video · 1080p · giọng nói: *Không*. Video đầu chưa cần |
| ⚠️ | Làn vẽ **API** | Studio tự vẽ hộ | **~$0,60/ảnh**, video 240 cảnh ≈ 4 triệu đồng | **Tránh.** Chỉ dùng cho thumbnail, mascot, kho biểu cảm (ít ảnh) |

## 4. Giọng đọc (ô 3, ô ⑧)

| ✓ | Công cụ | Dùng để | Chi phí | Ghi chú |
|---|---|---|---|---|
| [ ] | **ElevenLabs** | Tạo giọng tiếng Anh (và Việt) → tải `.mp3` | có bản miễn phí | Chức năng TTS **không xuất `.srt`** (chỉ Scribe mới có) → lấy `.srt` qua CapCut |
| [ ] | **LarVoice** | Giọng tiếng Việt | theo gói | Tạo bên ngoài rồi nạp `.mp3` + `.srt` |
| [ ] | **CapCut** — *Phụ đề tự động* | Kéo mp3 vào → Auto captions → xuất **`.srt`** | 0đ | Nạp `.mp3` cùng `.srt` để ảnh khớp giọng. Thiếu `.srt` thì video 30 phút lệch ~1 giây ở cuối |
| ❌ | Vimix · "máy đọc thử" · LarVoice trong Studio | — | — | **Đã gỡ khỏi Studio từ 16/09/2026** |

## 5. Nhạc, font, dựng (ô 3, ô ⑨)

| ✓ | Công cụ | Dùng để | Chi phí | Ghi chú |
|---|---|---|---|---|
| [ ] | **CapCut** (desktop) | Mở dự án Studio xuất ra, ráp nốt, xuất video | 0đ | Windows: đóng hẳn CapCut → chạy `CAI-VAO-CAPCUT.bat`. **Mac:** chép thư mục vào `~/Movies/CapCut/User Data/Projects/com.lveditor.draft/` rồi sửa đường dẫn media trong `draft_content.json` (xem `HUONG-DAN.txt` trong gói) |
| [ ] | **Suno** (tài khoản riêng) | Tạo nhạc nền theo mô tả Studio viết sẵn | theo gói | Nhạc bạn tự tạo nên được dùng thoải mái |
| [ ] | **YouTube Studio → Audio Library** | Nhạc an toàn khi dùng trên YouTube | 0đ | Để ý cột yêu cầu ghi công: bài nào cần thì dán dòng ghi công vào mô tả video |
| [ ] | Nhạc **CC0** | Nhạc tải ngoài | 0đ | **Pixabay không còn là CC0 từ 2019**, không dùng được |
| [ ] | Font thumbnail | Brand kit | 0đ | Phải có **đủ dấu tiếng Việt**, **không** dùng font *variable*. Studio có sẵn 28 font |

## 6. Đăng, đo, kiếm tiền (ô 4 → 5)

| ✓ | Công cụ | Dùng để | Ghi chú |
|---|---|---|---|
| [ ] | **YouTube Studio** | Đăng, SEO (tiêu đề · mô tả · tag · chương), A/B test thumbnail, xem CTR · AVD · đường retention · view 24-48h | Đọc số theo [Đọc số & scale sâu](docs/guide/phan-b-faceless/doc-so-scale.md) |
| [ ] | Tờ **4-10VIDEO** trong sheet + `scripts/boi_so.py` | Tính **bội số** = view ÷ trung vị kênh của bạn | Video ≥ 2× là ăn · ≤ 0,5× là chết |
| [ ] | **AdSense** | Nhận tiền quảng cáo | **Mỗi kênh một AdSense riêng.** Khai **tax info** để không bị khấu trừ tới 30% phần view Mỹ |
| [ ] | Link phễu (cộng đồng / email / sản phẩm) | Gắn từ video 1 | Affiliate chỉ ~5% doanh thu; sản phẩm của riêng bạn mới là mảng lớn nhất |

## 7. Tài khoản & an toàn (làm từ kênh đầu tiên)

| ✓ | Công cụ | Khi nào | Ghi chú |
|---|---|---|---|
| [ ] | **Gmail mới riêng cho kênh** | Ngay bây giờ | Không dùng mail cá nhân |
| [ ] | **Google Workspace** (tên miền riêng) | Khi có team + nhiều kênh | ~$6/người/tháng. Bạn là admin nên nhân sự nghỉ thì kênh vẫn ở lại. Vẫn phải **tách AdSense** |
| [ ] | Profile trình duyệt riêng mỗi kênh + **password manager** | Khi có nhiều kênh | Không đăng nhập 20 kênh mới cùng IP trong một ngày |
| — | Trình duyệt anti-detect | Chỉ khi scale **rất nhiều** kênh | Người mới **chưa cần** |
| [ ] | Hộ kinh doanh (VN) | Khi bắt đầu có tiền | Doanh thu dưới 1 tỷ/năm thì chưa cần lập công ty |

## Đường tay (khi không dùng RX Studio)

Phần C (tìm ngách) vốn đã là quy trình làm tay. Phần sản xuất có thể thay từng ô của Studio như sau:

| Ô Studio | Làm tay bằng |
|---|---|
| ① Chủ đề · ② Tiêu đề + Thumbnail | Lộ trình 30 video từ Prompt 4 + [video-brief](templates/video-brief.md) mục Đóng gói |
| ③ Research | Claude + nguồn thật; ghi nguồn từng fact vào brief |
| ④ Kịch bản | Claude + [prompt kiểm 5 luật chống "mùi AI"](prompts/05-kiem-kich-ban.md) |
| ⑤ Chia cảnh · ⑥ Nhân vật · ⑦ Cảnh | Claude viết prompt cảnh (nhịp ~5s/cảnh) → G-Labs |
| ⑧ Giọng | ElevenLabs/LarVoice → CapCut xuất `.srt` |
| ⑨ Đóng gói | CapCut: ráp ảnh + giọng + phụ đề + nhạc Suno/Audio Library |
