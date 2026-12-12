#!/bin/bash
# Aufruf mit Pfad zur fertigen Liste aus endfassung.py, Ton und Ziel
set -eu
ffmpeg -v error -y -f concat -safe 0 -i "$1" -i "$2" -map 0:v -map 1:a -t 1020 -c:v libx264 -preset fast -crf 17 -maxrate 3760k -bufsize 7500k -threads 8 -pix_fmt yuv420p -g 60 -c:a aac -b:a 176k -movflags +faststart "$3"
