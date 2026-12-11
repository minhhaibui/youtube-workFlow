#!/bin/bash
set -e
D=/private/tmp/claude-501/-Users-avada-Project-youtube-work-project/f3498bdb-f7f4-4b28-a682-d4b0589ecee4/scratchpad/banner
O=/Users/avada/Project/youtube-work-project/kenh/lich-su-toan-tap/branding
C=~/.cache/hyperframes/chrome/chrome-headless-shell/mac_arm-152.0.7977.30/chrome-headless-shell-mac-arm64/chrome-headless-shell
python3 $D/build.py
$C --headless --screenshot=$O/banner.png --window-size=2560,1440 --hide-scrollbars --virtual-time-budget=6000 file://$D/banner.html 2>/dev/null
$C --headless --screenshot=$O/banner-preview.png --window-size=2600,1140 --hide-scrollbars --allow-file-access-from-files --virtual-time-budget=3000 file://$D/preview.html 2>/dev/null
ls -la $O; sips -g pixelWidth -g pixelHeight $O/banner.png
