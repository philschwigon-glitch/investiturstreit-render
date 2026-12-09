#!/bin/bash
# pruefversion.sh RENDERORDNER [HOEHE] : Pruefversion der Eroeffnung mit Ton -> ausgabe/pruefversion-0000-0127.mp4
# Bild = RENDERORDNER/probe-hof.mp4 (c00_hof, 101,6 s: 14 s stummer Vorlauf + Ton 0-87,6 s). Der Sprecher setzt bei 14,0 s ein.
set -e; R=$1; H=${2:-720}
ffmpeg -nostdin -y -loglevel error -i $R/probe-hof.mp4 -t 87.6 -i audio/Kaiphas_komplett.mp3 \
  -filter_complex "[0:v]scale=-2:$H[v];[1:a]adelay=14000:all=1,afade=t=out:st=101.35:d=0.25[a]" -map "[v]" -map "[a]" \
  -c:v libx264 -crf 23 -preset medium -pix_fmt yuv420p -c:a aac -b:a 160k -t 101.6 -movflags +faststart ausgabe/pruefversion-0000-0127.mp4
ffprobe -v error -show_entries format=duration,size -of default=nw=1 ausgabe/pruefversion-0000-0127.mp4
