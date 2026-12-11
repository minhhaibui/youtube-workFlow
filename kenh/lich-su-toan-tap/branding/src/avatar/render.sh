#!/bin/bash
# usage: render.sh X  -> renders avatar-X.svg to avatar-X.png
OUT=/Users/avada/Project/youtube-work-project/kenh/lich-su-toan-tap/branding
SP=/private/tmp/claude-501/-Users-avada-Project-youtube-work-project/f3498bdb-f7f4-4b28-a682-d4b0589ecee4/scratchpad
CH=~/.cache/hyperframes/chrome/chrome-headless-shell/mac_arm-152.0.7977.30/chrome-headless-shell-mac-arm64/chrome-headless-shell
for X in "$@"; do
cat > $SP/wrap-$X.html <<H
<!doctype html><html><head><style>html,body{margin:0;padding:0;overflow:hidden}svg{display:block}</style></head><body>
$(cat $OUT/avatar-$X.svg)
</body></html>
H
$CH --headless --screenshot=$OUT/avatar-$X.png --window-size=800,800 --hide-scrollbars --default-background-color=00000000 file://$SP/wrap-$X.html 2>/dev/null >/dev/null
done
