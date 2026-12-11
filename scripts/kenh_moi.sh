#!/usr/bin/env bash
# Tạo thư mục làm việc cho một kênh mới từ templates/.
#   bash scripts/kenh_moi.sh ten-kenh
set -euo pipefail

name="${1:?Cách dùng: bash scripts/kenh_moi.sh ten-kenh}"
root="$(cd "$(dirname "$0")/.." && pwd)"
dst="$root/kenh/$name"

if [ -e "$dst" ]; then
  echo "Đã có $dst — không ghi đè." >&2
  exit 1
fi

mkdir -p "$dst/video"
cp "$root/templates/ket-qua-tim-ngach.md" "$dst/01-ket-qua-tim-ngach.md"
cp "$root/templates/ho-so-kenh.md"        "$dst/02-ho-so-kenh.md"
cp "$root/templates/TIM-NGACH.xlsx"       "$dst/TIM-NGACH.xlsx"
cp "$root/templates/video-log.csv"        "$dst/video-log.csv"
cp "$root/templates/video-brief.md"       "$dst/video/_mau-video-brief.md"
sed -i '' "s/\[TÊN KÊNH\]/$name/" "$dst/01-ket-qua-tim-ngach.md" "$dst/02-ho-so-kenh.md" 2>/dev/null \
  || sed -i "s/\[TÊN KÊNH\]/$name/" "$dst/01-ket-qua-tim-ngach.md" "$dst/02-ho-so-kenh.md"

echo "Đã tạo kenh/$name/"
echo "  1. Mở 01-ket-qua-tim-ngach.md + TIM-NGACH.xlsx, bấm đồng hồ 2 giờ"
echo "  2. Xong thì điền 02-ho-so-kenh.md"
echo "  3. Mỗi video: cp video/_mau-video-brief.md video/01-<chu-de>.md"
