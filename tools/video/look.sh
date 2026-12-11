#!/bin/bash
# Lớp hoàn thiện "giấy màu nước" cho video HyperFrames (bản user chốt 11/10/2026: ĐỨNG YÊN, NÉT):
# chỉ còn vân giấy loang (multiply 0.5) + sáng nhạt + tối góc nhẹ. Đã BỎ nét "sôi" 7,5 lần/giây, làm mờ và hạt động
# (bản 9/10) vì user xem lâu bị mỏi mắt. Cuối video mờ hẳn về đen (khớp đuôi outro.sh: mờ 1,8 s + 0,7 s đen),
# nếu không phần đen sẽ bị nâng thành xám.
# Không đổi độ dài, giữ nguyên tiếng. Dùng: look.sh <video-vào.mp4> <video-ra.mp4>   (video vào đã có đuôi outro.sh)
set -euo pipefail
IN="$1"; OUT="$2"; HERE="$(dirname "$0")"; M="$HERE/look-maps"
if [ ! -f "$M/paper.png" ]; then mkdir -p "$M"; uv run --with numpy --with pillow python "$HERE/look_maps.py" "$M"; fi
SZ=$(ffprobe -v error -select_streams v:0 -show_entries stream=width,height -of csv=p=0:s=x "$IN" | tr x :)
DUR=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$IN")
FO=$(python3 -c "print(round($DUR-2.5,2))")
FC="[0]format=gbrp[a];[1]scale=$SZ,format=gbrp[p];[a][p]blend=all_mode=multiply:all_opacity=0.5,eq=saturation=1.0:contrast=1.03:brightness=0.085,vignette=PI/9,fade=t=out:st=$FO:d=1.8,format=yuv420p"
ffmpeg -v error -y -i "$IN" -loop 1 -framerate 30 -i "$M/paper.png" \
  -filter_complex "$FC" -t "$DUR" -c:v h264_videotoolbox -b:v 32M -c:a copy -movflags +faststart "$OUT"
