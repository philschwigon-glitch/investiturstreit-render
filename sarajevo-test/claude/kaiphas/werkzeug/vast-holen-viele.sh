#!/bin/bash
# vast-holen-viele.sh SZENE RENDERORDNER BRANCH1 BRANCH2 ... : holt die Stuecke eines auf mehrere Vast-Maschinen verteilten Laufs
# (jede Maschine mit eigenem ZIEL-Branch und NUR="...") und haengt sie ohne Neukodierung zu RENDERORDNER/probe-<name>.mp4 zusammen.
set -e; SZ=$1; R=$2; shift 2; T=$(mktemp -d); mkdir -p $R
for Z in "$@"; do mkdir -p $T/$Z; git fetch -q origin $Z; git --work-tree=$T/$Z checkout -q FETCH_HEAD -- . ; git reset -q; cp $T/$Z/$SZ-*.mp4 $T/ 2>/dev/null || echo "keine Stuecke auf $Z"; done
ls $T/$SZ-*.mp4 | sort | sed "s/.*/file '&'/" > $T/liste.txt; echo "$(wc -l < $T/liste.txt) Stuecke"
ffmpeg -nostdin -y -loglevel error -f concat -safe 0 -i $T/liste.txt -c copy -movflags +faststart $R/probe-${SZ#c*_}.mp4
ffprobe -v error -count_packets -select_streams v:0 -show_entries stream=nb_read_packets,width,height -of default=nw=1 $R/probe-${SZ#c*_}.mp4
