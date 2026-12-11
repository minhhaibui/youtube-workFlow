# Soát hình vòng 3 — video 4 "Why the Aztec Empire Fell — The ENTIRE History"

Bạn là người soát hình bằng mắt, làm độc lập. CHỈ soát và ghi lại, KHÔNG sửa file nào trong app/ hay hf/.

## Đường dẫn
- Video bản mới (4K, 10:53, đã có sửa vòng 1 + 2): `/Users/avada/Project/youtube-work-project/app/data/videos/5/video.mp4`
- Tấm soát (mỗi tấm 9 khung, cách nhau 5 s, góc phải ghi giây): `/Users/avada/Project/youtube-work-project/kenh/lich-su-toan-tap/video/04-aztec/qa-r3/s-NN.jpg`
- Lời + mốc giây: `/Users/avada/Project/youtube-work-project/app/data/videos/5/voice.srt`. Cảnh + mô tả hình: `.../video/04-aztec/scenes-final.json`. Fact đã kiểm: `.../video/04-aztec/facts-final.json`.
- Các chỗ đã sửa ở vòng trước: `.../video/04-aztec/qa-r1-fixes.md`, `.../video/04-aztec/qa-r2-fixes.md`.
- Bảng đoạn (giây trong video): seg-01 0–58.4 · seg-02 57.6–114.7 · seg-03 113.9–179.0 · seg-04 178.2–263.8 · seg-05 263.0–326.8 · seg-06 326.0–396.5 · seg-07 395.7–483.2 · seg-08 482.4–552.1 · seg-09 551.3–614.5 · seg-10 613.7–653.2

## Cách làm
1. Read từng tấm trong phần của bạn. Đối chiếu với lời đang đọc ở mốc đó.
2. Với MỌI mốc đã sửa (vòng 1 và 2) nằm trong phần của bạn: trích khung thật để kiểm điểm sửa đã đạt:
   `ffmpeg -v error -ss <giây> -i <video> -frames:v 1 -vf scale=1920:-1 /private/tmp/claude-501/-Users-avada-Project-youtube-work-project/c1582452-3946-44e0-ac03-feff782e6a4c/scratchpad/r3-<giây>.jpg` rồi Read.
   Chỗ nào nghi ngờ trên tấm soát cũng trích khung rõ như vậy.
3. Tìm: sai thời kỳ (Mexico/Tenochtitlan 1325–1521: kiến trúc, trang phục Mexica/Tlaxcala/Tây Ban Nha đầu thế kỷ 16, bản đồ đúng năm), hình gây hiểu sai, máu me/thương vong lộ liễu, hình dễ bị đọc là biếm hoạ chủng tộc, chữ/số sai so với fact, chữ tràn khung/bị cắt mép, hình không khớp lời, khung trống/đen, nhân vật méo. Ở vòng 3 chỉ báo heavy/medium khi chắc chắn; chi tiết vụn ghi light.

## Mức
heavy = phải sửa trước khi đăng; medium = nên sửa; light = chi tiết nhỏ.

## Trả về (tiếng Việt)
- Bảng kiểm từng điểm sửa vòng 1+2 trong phần của bạn: mốc giây · đạt/không · ghi chú.
- Danh sách lỗi mới: mốc giây · seg · mức · mô tả · cách sửa gợi ý.
