#!/bin/bash
# Baut aus gerenderten Szenen (stumm, 1080p) die vertonten Einzeldateien in ausgabe/ und zwei Pruefvideos (720p, ohne Zeitanzeige).
# Aufruf:  werkzeug/pruefvideo.sh RENDERORDNER ZIELORDNER      (im Projektordner ballonflucht-1979 ausfuehren)
# RENDERORDNER enthaelt probe-<name>.mp4 aus  OUTDIR=RENDERORDNER python3 code/cXX.py video
set -e
V=${1:?Renderordner}; Z=${2:?Zielordner}; A="audio/Ballonflucht komplett.mp3"; mkdir -p "$Z" ausgabe
# Szene  Ausgabename  A0  A1   (c04 rendert 70.6 s, im Schnitt zaehlen 70.2 s bis 346.6)
L1="cold-open 0 68.2
teilung 68.2 276.4
grenze 276.4 346.6
alltag 346.6 445.9"
L2="poessneck 445.9 529.6
hoch 529.6 590.8
rechnung 590.8 640.4
erster 640.4 756.8
zweiter 756.8 862.2
juli 862.2 923.3
drinnen 923.3 993.0
fund 993.0 1064.6
spuren 1064.6 1150.8
dritter 1150.8 1260.6
start 1260.6 1338.5
flug 1338.5 1437.5
seite 1437.5 1569.0
folgen 1569.0 1687.7"
bau() { # Liste Startzeit Ausgabedatei
  local ins="" fl="" i=0
  while read n a0 a1; do
    d=$(python3 -c "print(round($a1-$a0,3))"); soll=$(python3 -c "print(round(($a1-$a0)*30))")
    ist=$(ffprobe -v error -count_packets -select_streams v -show_entries stream=nb_read_packets -of csv=p=0 "$V/probe-$n.mp4" </dev/null)
    echo "$n: $ist Bilder (Soll mindestens $soll)"
    ffmpeg -nostdin -y -loglevel error -i "$V/probe-$n.mp4" -ss $a0 -t $d -i "$A" -map 0:v -map 1:a -t $d -c:v copy -c:a aac -b:a 192k -movflags +faststart "ausgabe/probe-$n.mp4"
    ins="$ins -i $V/probe-$n.mp4"; fl="$fl[$i:v]trim=duration=$d,setpts=PTS-STARTPTS[v$i];"; cc="$cc[v$i]"; i=$((i+1))
  done <<< "$1"
  ffmpeg -nostdin -y -loglevel error $ins -ss $2 -i "$A" -filter_complex "${fl}${cc}concat=n=$i:v=1:a=0,scale=1280:720[v]" -map "[v]" -map $i:a -c:v libx264 -crf 24 -preset fast -pix_fmt yuv420p -c:a aac -b:a 160k -shortest -movflags +faststart "$3"
  cc=""; ffprobe -v error -count_packets -select_streams v -show_entries stream=nb_read_packets:format=duration -of default=nw=1 "$3" </dev/null
}
cc=""; bau "$L1" 0 "$Z/ballonflucht-abschnitt1.mp4"
cc=""; bau "$L2" 445.9 "$Z/ballonflucht-abschnitt2.mp4"
# Dateien ueber 100 MB duerfen nicht ins Repo: mit  ffmpeg -i X -c:v libx264 -crf 23 -c:a copy  neu kodieren.
