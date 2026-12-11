#!/bin/bash
# Tấm ghép kiểm hình: 1 khung / STEP giây (có ghi giây), 9 khung / tấm 3x3.
#   sheets.sh VIDEO.mp4 OUTDIR [STEP=5] [FROM=0] [TO=hết]
V=$1; O=$2; STEP=${3:-5}; FROM=${4:-0}
TO=${5:-$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$V" | cut -d. -f1)}
mkdir -p "$O/f"; rm -f "$O"/f/*.png "$O"/s-*.jpg
i=0; t=$FROM
while [ "$t" -le "$TO" ]; do
  n=$(printf %04d $i)
  ffmpeg -v error -y -ss $t -i "$V" -frames:v 1 -vf "scale=640:360,drawtext=text='$t s':x=500:y=8:fontsize=26:fontcolor=cyan:box=1:boxcolor=black" "$O/f/$n.png"
  i=$((i+1)); t=$((t+STEP))
done
ffmpeg -v error -y -i "$O/f/%04d.png" -vf tile=3x3 "$O/s-%02d.jpg"
echo "$i khung → $(ls "$O"/s-*.jpg | wc -l | tr -d ' ') tấm ở $O"
