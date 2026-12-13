#!/bin/bash
# Brand version (BRAND.md fonts and palette). usage: make_short.sh input start end "Title line 1" "Title line 2" out
IN=$1; S=$2; E=$3; T1=$4; T2=$5; OUT=$6
F=/usr/share/fonts/truetype/google-fonts/ofl/anton/Anton-Regular.ttf
FM=/usr/share/fonts/truetype/google-fonts/ofl/anton/Anton-Regular.ttf
ffmpeg -loglevel error -y -ss $S -to $E -i "$IN" -filter_complex "
[0:v]split=2[a][b];
[a]scale=-2:1920,crop=1080:1920,boxblur=30:3,eq=brightness=-0.15[bg];
[b]scale=1080:-2[fg];
[bg][fg]overlay=0:(H-h)/2+40,
drawbox=x=0:y=170:w=1080:h=330:color=0x141A2A@0.92:t=fill,
drawtext=fontfile=$F:text='$T1':fontcolor=0xFFC400:fontsize=92:x=(w-tw)/2:y=225,
drawtext=fontfile=$F:text='$T2':fontcolor=white:fontsize=92:x=(w-tw)/2:y=335,
drawtext=fontfile=$FM:text='FULL VIDEO ON THE CHANNEL':fontcolor=white:fontsize=52:x=(w-tw)/2:y=1560:box=1:boxcolor=0xD64545@1:boxborderw=24
" -c:v libx264 -preset veryfast -crf 21 -pix_fmt yuv420p -c:a aac -b:a 160k -movflags +faststart "$OUT.tmp.mp4" && mv "$OUT.tmp.mp4" "$OUT"
