#!/bin/bash
# Đuôi kết cho video app vừa render: phụ đề cuối mờ 0,6 s → giữ khung cuối KHÔNG phụ đề → mờ về đen 1,8 s → 0,7 s đen, im lặng.
# Ghi video-final.mp4 cạnh video.mp4 (nối -c copy, không mã hoá lại phần chính). Đuôi lấy đúng độ phân giải + âm thanh của video.mp4 (1080p hoặc 4K).
#   outro.sh VID [GIÂY=8]     (8 s: cùng cảnh mời đăng ký phía trước tạo vùng End Screen 15-20 s; video 1 dùng 5.5)
set -e
ROOT=$(cd "$(dirname "$0")/../.." && pwd)
D=$ROOT/app/data/videos/$1
S=${2:-8}
export PATH=$HOME/.nvm/versions/node/v22.23.1/bin:$PATH
DUR=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$D/video.mp4")
W=$(ffprobe -v error -select_streams v:0 -show_entries stream=width -of csv=p=0 "$D/video.mp4")
H=$(ffprobe -v error -select_streams v:0 -show_entries stream=height -of csv=p=0 "$D/video.mp4")
LV=$(ffprobe -v error -select_streams v:0 -show_entries stream=level -of csv=p=0 "$D/video.mp4")
AR=$(ffprobe -v error -select_streams a:0 -show_entries stream=sample_rate -of csv=p=0 "$D/video.mp4")
AC=$(ffprobe -v error -select_streams a:0 -show_entries stream=channels -of csv=p=0 "$D/video.mp4")
CL=$([ "$AC" = 1 ] && echo mono || echo stereo)
LEVEL=$(python3 -c "print($LV/10)")
AT=$(python3 -c "print(round($DUR-0.05,2))")
FO=$(python3 -c "print(round($S-2.5,2))")
T=$(mktemp -d)
cp -RL "$D"/hf/{index.html,compositions,assets,hyperframes.json,package.json} "$T"/ 2>/dev/null || true
sed -i '' 's#</style>#  .cap { display: none !important; }\n    </style>#' "$T/index.html"
(cd "$T" && npx --yes hyperframes@0.8.75 snapshot --at "$AT" --no-end --describe false -o snaps . >/dev/null 2>&1)
NOCAP=$(ls "$T"/snaps/*.png | head -1)
cd "$D"
ffmpeg -hide_banner -loglevel error -y -sseof -0.05 -i video.mp4 -frames:v 1 -update 1 _last.png
ffmpeg -hide_banner -loglevel error -y -loop 1 -framerate 30 -t "$S" -i "$NOCAP" -loop 1 -framerate 30 -t "$S" -i _last.png \
  -f lavfi -t "$S" -i anullsrc=r=$AR:cl=$CL -filter_complex \
  "[0:v]scale=$W:$H:flags=lanczos,format=yuv420p[base];[1:v]scale=$W:$H,format=rgba,fade=t=out:st=0:d=0.6:alpha=1[top];[base][top]overlay,fade=t=out:st=$FO:d=1.8,format=yuv420p[v]" \
  -map "[v]" -map 2:a -c:v libx264 -profile:v high -level "$LEVEL" -crf 18 -r 30 -video_track_timescale 15360 \
  -c:a aac -b:a 192k -ar "$AR" -ac "$AC" -shortest _tail.mp4
printf "file 'video.mp4'\nfile '_tail.mp4'\n" > _concat.txt
ffmpeg -hide_banner -loglevel error -y -f concat -safe 0 -i _concat.txt -c copy -movflags +faststart video-final.mp4
rm -rf _concat.txt _last.png _tail.mp4 "$T"
echo "video-final.mp4: $(ffprobe -v error -show_entries format=duration -of csv=p=0 video-final.mp4) s (${W}x${H}, đuôi ${S} s)"
echo "Kiểm xong thì thay video.mp4 bằng video-final.mp4 (mv video-final.mp4 video.mp4). Bấm 'Ráp lại' trong app sẽ ghi đè mất đuôi."
