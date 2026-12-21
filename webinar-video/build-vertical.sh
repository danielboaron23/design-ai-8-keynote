#!/bin/zsh
# The tall (9:16, 1080x1920) version: the cockpit filmed with PORTRAIT=1, the text layer over it, then the workshop screen.
#   ./webinar-video/build-vertical.sh <folder with the tall frames> <text layer png> <the workshop clip> <logos png> <output mp4>
# The workshop screen is a wide picture. Shown whole it is a thin strip in a tall frame, so here its middle is enlarged
# (the two people, the two agents and the three text lines stay whole; the small windows at the sides are cut off).
# Its top and bottom edges are the flat colour #060609, so it sits on that colour without a visible seam. The two logos go above it.
# Both sit 110 px below the middle: the bottom of a tall video is covered by the apps' own buttons and caption, the top less so.
set -e
SEQ="$1"; TXT="$2"; CLIP="$3"; LOGOS="$4"; OUT="$5"
FF=~/Library/Python/3.14/lib/python/site-packages/imageio_ffmpeg/binaries/ffmpeg-macos-aarch64-v7.1
N=$(ls "$SEQ"/*.png | wc -l | tr -d ' ')
HOLD=${HOLD:-3}                                     # seconds on the slide before the flight (the text leaves when the flight starts)
XF=0.375
OFF=$(python3 -c "print(round($N/24 - $XF, 4))")
MS=$(python3 -c "print(int(($N/24 - $XF)*1000))")
LEN=$(python3 -c "print(round($N/24 - $XF + 145/24, 4))")
A=$(python3 -c "print(round($N/24, 4))")
"$FF" -hide_banner -loglevel error -y \
  -framerate 24 -i "$SEQ/%04d.png" -loop 1 -framerate 24 -t $A -i "$TXT" -i "$CLIP" -loop 1 -framerate 24 -t 7 -i "$LOGOS" \
  -filter_complex "
    [0:v]scale=1080:1920:flags=lanczos,format=yuv420p,setsar=1[sc];
    [1:v]format=rgba,fade=t=out:st=$HOLD:d=0.3:alpha=1[tx];
    [sc][tx]overlay=0:0:format=auto,format=yuv420p,setsar=1[a];
    color=c=0x060609:s=1080x1920:r=24:d=7[bg];
    [2:v]fps=24,crop=760:752:220:0,scale=1080:-2:flags=lanczos,unsharp=5:5:0.4:5:5:0[fg];
    [bg][fg]overlay=0:(H-h)/2+110:shortest=1[b0];
    [b0][3:v]overlay=0:110:format=auto,format=yuv420p,setsar=1[b];
    [a][b]xfade=transition=fade:duration=$XF:offset=$OFF,format=yuv420p[v];
    [2:a]afade=t=in:d=0.3,adelay=$MS|$MS,apad[s]" \
  -map "[v]" -map "[s]" -t $LEN \
  -c:v libx264 -preset slow -crf 16 -pix_fmt yuv420p -profile:v high -r 24 \
  -c:a aac -b:a 160k -ar 48000 -movflags +faststart "$OUT"
"$FF" -hide_banner -i "$OUT" 2>&1 | grep -E "Duration|Stream"
