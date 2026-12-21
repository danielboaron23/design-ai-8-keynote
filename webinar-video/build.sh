#!/bin/zsh
# Joins the filmed cockpit slide (frames from capture.mjs) with the workshop screen into one video for social networks.
#   ./webinar-video/build.sh <folder with the frames> <the workshop clip> <output mp4>
# 1920x1080, 24 frames a second. The clip is 1200x752, so it is enlarged and a thin strip is cut off (mostly empty space at the bottom).
set -e
SEQ="$1"; CLIP="$2"; OUT="$3"
FF=~/Library/Python/3.14/lib/python/site-packages/imageio_ffmpeg/binaries/ffmpeg-macos-aarch64-v7.1
N=$(ls "$SEQ"/*.png | wc -l | tr -d ' ')
XF=0.375                                            # how long the flight and the workshop screen overlap
OFF=$(python3 -c "print(round($N/24 - $XF, 4))")    # when the workshop screen starts to show
MS=$(python3 -c "print(int(($N/24 - $XF)*1000))")
LEN=$(python3 -c "print(round($N/24 - $XF + 145/24, 4))")   # the whole video: the slide, then the clip's 145 frames
"$FF" -hide_banner -loglevel error -y \
  -framerate 24 -i "$SEQ/%04d.png" -i "$CLIP" \
  -filter_complex "
    [0:v]format=yuv420p,setsar=1[a];
    [1:v]fps=24,scale=1920:-2:flags=lanczos,crop=1920:1080:0:19,unsharp=5:5:0.45:5:5:0,format=yuv420p,setsar=1[b];
    [a][b]xfade=transition=fade:duration=$XF:offset=$OFF,format=yuv420p[v];
    [1:a]afade=t=in:d=0.3,adelay=$MS|$MS,apad[s]" \
  -map "[v]" -map "[s]" -t $LEN \
  -c:v libx264 -preset slow -crf 16 -pix_fmt yuv420p -profile:v high -r 24 \
  -c:a aac -b:a 160k -ar 48000 -movflags +faststart "$OUT"
"$FF" -hide_banner -i "$OUT" 2>&1 | grep -E "Duration|Stream"
