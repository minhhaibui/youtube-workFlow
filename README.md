# YouTube Faceless — bộ khởi động

Dựng từ toàn bộ [RX Studio Guide](https://guide.rxstudio.vn/gioi-thieu) (37 bài, bản 09/2026): bản sao offline, danh sách công cụ, 4 prompt tìm ngách, sheet, template cho kênh và cho từng video.

> 📌 **Đang phát triển app? Đọc [MAIN.md](MAIN.md) trước** — tài liệu bàn giao: kiến trúc, nguồn AI, chi phí thật, bẫy đã gặp, việc còn lại.

> **Có app rồi:** `cd app && uv run ytstudio` → http://127.0.0.1:8765 — chạy toàn bộ quy trình dưới đây (tìm ngách, dựng kênh, 9 ô, đọc số). Xem [app/README.md](app/README.md).

```
app/                 ← app web làm hết quy trình (FastAPI + Claude + ffmpeg)
README.md            ← bạn đang ở đây: lộ trình + việc cần làm theo thứ tự
TOOLS.md             ← danh sách công cụ / key / dịch vụ, có ô tick
prompts/             ← 4 prompt tìm ngách (nguyên văn guide) + prompt kiểm kịch bản
templates/           ← mẫu: kết quả tìm ngách · hồ sơ kênh · brief video · sheet TIM-NGACH
kenh/                ← mỗi kênh một thư mục, tạo bằng scripts/kenh_moi.sh
scripts/             ← sync guide · kiểm dữ liệu Apify · tính bội số · tạo kênh mới
docs/guide/          ← bản sao toàn bộ guide (Markdown + ảnh + sheet), mục lục ở docs/guide/README.md
```

## Bản đồ 6 ô — bạn đang ở ô nào

```
NỀN (1 buổi đọc) → 1 TÌM NGÁCH (2 giờ) → 2 DỰNG KÊNH (1 ngày) → 3 LÀM 10 VIDEO (6 tuần) ⟲ 4 ĐỌC SỐ & SỬA
                                                                        ↓
                        6 NHÂN BẢN ← 5 RA TIỀN (tháng 3-6) ← CỬA: có video nào ≥ 20.000 view?
                                                                        │ chưa, sau 10 video + 3 tháng
                                                                        └→ về ô 1, lấy nhóm chủ đề số 2
```

Thời gian nên chia: **5%** chọn ngách · **15%** dựng kênh · **70%** làm video và đọc số · **10%** mổ lại các lượt thất bại.

## Làm theo thứ tự

### Tuần 0 · Chuẩn bị (làm trước khi bấm đồng hồ)

- [ ] Tạo **Gmail mới riêng** cho kênh
- [ ] Tạo **tài khoản YouTube theo dõi**, sub 20-30 kênh faceless trong lĩnh vực bạn quan tâm, xem thật vài ngày cho feed chín
- [ ] Tạo tài khoản **Apify** (tặng $5), mở **Claude chat**
- [ ] Nếu dùng RX Studio: lấy 4 key (Claude bán lẻ · Claude chính hãng · Apify · YouTube Data API), cài app **G-Labs** và đăng nhập Google. Xem [TOOLS.md](TOOLS.md)
- [ ] Đọc phần **NỀN** (một buổi): [Cỗ máy YouTube](docs/guide/phan-b-faceless/co-may-youtube.md) · [Cuộc chơi faceless 2026](docs/guide/phan-b-faceless/cuoc-choi-2026.md) · [Gốc](docs/guide/phan-c-ngach/00-goc.md)

### Ô 1 · Tìm ngách — đúng 2 giờ

```bash
bash scripts/kenh_moi.sh ten-kenh        # tạo kenh/ten-kenh/ từ templates
```

Mở `kenh/ten-kenh/01-ket-qua-tim-ngach.md` + `TIM-NGACH.xlsx` (xem trước [bản mẫu đã điền](docs/guide/sheet/TIM-NGACH-MAU-US.xlsx)):

| Bước | Việc | Prompt |
|---|---|---|
| 0 | Chốt thị trường (mặc định Mỹ / tiếng Anh) | — |
| 1 | Chọn 1 kênh chỉ đường từ feed → cào Apify → `python3 scripts/kiem_apify.py file.csv --kenh "Tên"` → đọc KHUÔN + ANGLE | [01](prompts/01-doc-khuon-angle.md) |
| 2 | Gõ khuôn lên YouTube, gom 3-6 kênh làm thước → dựng KHO → sheet tính bội số | [02](prompts/02-kho-boi-so.md) |
| 3 | Chia nhóm → sheet chấm → gõ thử → kê chủ đề → chốt 1 nhóm + 3 chủ đề mở màn | [03](prompts/03-chia-nhom.md) · [04](prompts/04-ke-chu-de.md) |

Ra khỏi ô 1 với: **thị trường · KHUÔN · ANGLE · 1 nhóm chủ đề · 3 chủ đề mở màn**. Chưa có đủ 5 thứ này thì đừng dựng kênh.

### Ô 2 · Dựng kênh — 1 ngày

Điền `kenh/ten-kenh/02-ho-so-kenh.md`: tài khoản an toàn → định vị → 3 quyết định chống clone → mode hình ảnh → brand kit → nhân vật → giọng.
Trong Studio: *Dựng kênh từ kết quả này* → rút bản sắc → đặt tên → chọn mode.

### Ô 3 · Làm 10 video — 6 tuần

```bash
cp kenh/ten-kenh/video/_mau-video-brief.md kenh/ten-kenh/video/01-chu-de.md
```

Mỗi video đi đúng thứ tự trong brief: **đóng gói trước** → fact có nguồn → kịch bản (kiểm bằng [prompt 5](prompts/05-kiem-kich-ban.md)) → chia cảnh → ảnh G-Labs → giọng `.mp3` + `.srt` → CapCut → bảng kiểm → đăng.
Video đầu: 8-10 phút, để mọi núm ở mặc định, ảnh tĩnh + zoom chậm, chưa làm clip Veo.

### Ô 4 · Đọc số — từ video thứ 3

Ghi `tieu_de,ngay_dang,view` vào `kenh/ten-kenh/video-log.csv` (hoặc tờ **4-10VIDEO** trong sheet), rồi chạy:

```bash
python3 scripts/boi_so.py kenh/ten-kenh/video-log.csv
```

## 10 luật không được phá

1. **Đóng gói trước khi sản xuất.** Không nghĩ ra nổi một cặp tiêu đề + thumbnail mà chính mình muốn bấm thì bỏ chủ đề đó.
2. **ANGLE khoá vĩnh viễn.** KHUÔN khoá suốt 10 video đầu, qua cửa rồi mới được đổi. Giữa các video chỉ đổi **chủ đề**.
3. **Chọn chủ đề đông người tìm, đừng chọn chỗ trống.** Chỗ trống thường là vì không ai tìm.
4. Đo bằng **trung vị** và **bội số**, không dùng trung bình, không so view với số sub.
5. **Làm đủ 10 video** rồi mới kết luận. Trong giai đoạn thử, mỗi video cách nhau **≥ 7 ngày**.
6. Một con số dùng cho cả quy trình: **20.000 view**.
7. Mọi cửa phải nộp **số đếm**, không nhận nhận định. AI được phép **kê** danh sách, còn **quyết** là bạn, bằng cách gõ thử thật.
8. **Chép bản sắc kênh** (cách làm) từ kênh khác, **cấm chép nhiên liệu** (chủ đề, góc nhìn) và **bộ mặt** (nhân vật, logo, câu cửa miệng).
9. **Mỗi kênh đứng riêng**: Gmail riêng, AdSense riêng, quyền riêng. RX từng mất 3/5 kênh vì các kênh dính chùm tài khoản với nhau.
10. **Không bịa số.** Mọi fact phải có nguồn. AI được dùng thoải mái, chỉ có làm ẩu, sản xuất hàng loạt mới bị phạt.

## Giữ bản sao guide mới nhất

Guide cập nhật thường xuyên (nhiều mục đã đổi trong tháng 09/2026). Tải lại toàn bộ:

```bash
python3 -m venv .venv && .venv/bin/pip install -r requirements.txt   # lần đầu
.venv/bin/python scripts/sync_guide.py
```

Các file trong `docs/guide/` sẽ bị ghi đè khi sync, nên đừng ghi chú vào đó. Ghi chú của bạn để trong `kenh/`.

# youtube-workFlow
