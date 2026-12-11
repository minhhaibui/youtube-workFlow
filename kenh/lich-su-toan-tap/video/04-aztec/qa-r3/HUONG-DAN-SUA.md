# Sửa hình vòng 3 — video 4 Aztec

- Dự án HyperFrames: `/Users/avada/Project/youtube-work-project/app/data/videos/5/hf/` (file cần sửa: `compositions/seg-NN.html`).
- CHỈ sửa các seg được giao. KHÔNG đụng file khác, KHÔNG sửa voice.srt, scenes, index.html, video.mp4.
- Trước khi sửa: `cp` mỗi file sang `/Users/avada/Project/youtube-work-project/kenh/lich-su-toan-tap/video/04-aztec/qa-r3-backup/` (tạo thư mục nếu chưa có).
- Xem cách các vòng trước đã sửa cùng loại lỗi: `.../video/04-aztec/qa-r1-fixes.md`, `qa-r2-fixes.md` (ví dụ mặt người lính 433 s ở seg-07 đã đổi râu lưỡi liềm thành râu cằm + ria rủ, mắt mệt; cửa sổ 190 s ở seg-04 đã đổi kính song chữ thập thành ô mở 2 cánh gỗ). Dùng lại cùng mẫu cho đồng bộ.
- Mỗi lỗi: thẩm lại trước khi sửa; không đồng ý thì ghi lý do, không sửa. Giữ nguyên mốc thời gian và chuyển cảnh, không đổi id animation. Mặt người: biểu cảm phải hợp lời (mệt, nghiêm, đau), tránh miệng cười sai chỗ và nét biếm hoạ chủng tộc.
- Kiểm: dùng Node 22 (`export PATH=$HOME/.nvm/versions/node/v22.23.4/bin:$PATH`), trong thư mục hf chạy `npx --yes hyperframes@0.8.75 snapshot --at <giây,giây,...> --describe false`, rồi Read ảnh ra (đường dẫn in ra trong output) để xem đã đúng, không lỗi cú pháp, bố cục không vỡ. Mốc giây là giây trong toàn video.
- Ghi kết quả vào file riêng của bạn (đường dẫn trong lời giao việc): mỗi lỗi → đã sửa gì / vì sao không sửa, kèm mốc giây.
- Trả về: danh sách mốc giây đã sửa (để người kiểm trích khung) + chỗ nào không sửa.
