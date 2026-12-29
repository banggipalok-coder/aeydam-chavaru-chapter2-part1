#!/usr/bin/env bash
# frames/ (4440) + campuran.wav + subtitles.ass -> mp4. Pakai: bash gabung.sh "Chavaru Chapter 2 Part 1.mp4"
set -e; S="${SUARA:-campuran.wav}"; F="${FRAMES:-frames}"; O="${1:-chavaru-chapter2-part1.mp4}"; [ -f "$S" ] || node buat-suara.mjs
N=$(ls "$F"/f*.jpg | wc -l); [ "$N" = 4440 ] || { echo "frame kurang: $N dari 4440"; exit 1; }
ffmpeg -v error -y -framerate 30 -pattern_type glob -i "$F/f*.jpg" -i "$S" -map 0:v -map 1:a -vf "subtitles=subtitles.ass:fontsdir=fonts,format=yuv420p" -c:v libx264 -preset slow -crf 17 -c:a aac -b:a 192k -t 148 -movflags +faststart "$O"; ffprobe -v error -show_entries format=duration -of csv=p=0 "$O"
