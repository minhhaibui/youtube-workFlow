# Video 4 Aztec: TẠM DỪNG 21/10/2026 khoảng 14:00 (user reset máy)

## Đã xong (file trong thư mục này)
- Research, bảng fact, kiểm fact: `facts-final.json`, `research/`
- Kịch bản cuối có cold open: `script-final.md`. Chia cảnh: `scenes-final.json`. Ảnh thật: `photo-map.json`, `photo-crop/`
- Giọng + Whisper kiểm + phụ đề: `delivery-fixed.json`, `stt/`, `stt-verify/`, `app/data/videos/5/voice.mp3`, `captions.srt`
- Dựng hình HyperFrames: `app/data/videos/5/hf/`
- Soát hình vòng 1: sửa xong, đã render lại (`qa-r1-fixes.md`)
- Soát hình vòng 2: sửa xong trong HTML (`qa-r2-fixes.md`, bản sao lưu ở `qa-r2-backup/`)

## Đang dở lúc dừng
- **Render lại sau vòng 2 bị dừng giữa chừng.** `app/data/videos/5/video.mp4` (13:26, 1,85 GB) vẫn là bản sau vòng 1 và CHƯA có sửa vòng 2.
- Ghi chú còn mở trong `qa-r2-fixes.md`: thẻ chữ "MEANWHILE · Huexotzinco breaks away" ở 286s đè lên cận cảnh hoàng tử Texcoco, cần kiểm xem có khớp lời đọc không.
- Chưa làm: kiểm lại sau vòng 2 (tối đa 3 vòng), đuôi kết outro.sh, lớp giấy look.sh (bản ĐỨNG YÊN), soát 30 giây đầu (`hook-30s.md`), mô tả + thumbnail A/B, file note `video/04-aztec.md`.
- Playlist "The ENTIRE History" cho 3 video cũ: chưa tạo (voicon-youtube bị treo).

## Cách chạy tiếp
1. Bật app: `uv --directory /Users/avada/Project/youtube-work-project/app run ytstudio`, kiểm `curl http://127.0.0.1:8765/` trả 200. App video #5 đang ở step 9 "running" (cờ cũ, sẽ chạy lại).
2. Chạy lại Workflow với `scriptPath` `.claude/workflows/lam-video.js`, `resumeFromRunId: "wf_de2a0d8d-d50"` (chỉ dùng được trong cùng phiên; phiên mới thì dùng `startAt` = bước "Soát hình" + `appVideoId: 5`) với đúng args cũ:
   topic "the Aztec Empire", slug "04-aztec", videoNo 4, appVideoId 5, appMinutes 11, wpm 150,
   title "Why the Aztec Empire Fell — The ENTIRE History", titleB "Why the Aztec Empire Fell in Just 2 Years",
   spine "An empire built on tribute — and everyone who paid it hated them",
   scope "from the Mexica arriving at Lake Texcoco, through the Triple Alliance, to the fall of Tenochtitlan in 1521 and what survives today",
   thumbB "Templo Mayor twin-temple pyramid drawn in code",
   coldOpen "Tenochtitlan 1520-1521: Moctezuma held captive in his own palace / the island city on the lake wrapped in smoke; then ask how such a huge empire fell to a few hundred Spaniards (use only numbers from the checked fact table)",
   publishAt "Saturday 24/10/2026 12:00 ET (23:00 VN)"
   Cách khác: render tay trong `app/data/videos/5/hf/` bằng `npx hyperframes@0.8.75 render --output ../video.mp4` (có `--resume` nếu bật HF_SEGMENTED_CAPTURE), rồi làm tiếp các bước hoàn thiện.
3. User chỉ xem thumbnail + video final; Claude tự soát hết rồi mới báo. CHƯA đăng.
