# Thử tốc độ đọc — video 4 Aztec (21/10/2026)

- Style app: khi bản đọc (delivery) có `style` từng câu thì `tts.gemini_speak` dùng style của TỪNG CÂU, bỏ qua style chung (`gemini_style` từ `tts_style`/hồ sơ kênh). Nên chỉ đạo nhịp nhanh được thêm vào đầu style của cả 141 câu trong delivery của video 5 (chỉ video này, không đổi cài đặt chung):
  `Brisk, energetic documentary pace, no long pauses; <cảm xúc/nhịp riêng câu>.`
- Thử trên 2 đoạn đầu (delivery câu 0–8: cold open + câu chuyển), giọng Charon, gemini-3.8-flash-tts, 643 token audio.
- Kết quả: 63 từ / 25,72 s (ffprobe, gồm cả khoảng lặng đầu/cuối) = **~147 từ/phút** (mặc định Charon ~125).
- File nghe thử: `pace-test.mp3` (cùng thư mục).
