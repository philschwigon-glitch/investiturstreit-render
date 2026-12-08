#!/bin/bash
# vast-holen.sh SZENE RENDERORDNER [ZIELBRANCH] : holt die Stuecke eines Vast-Laufs vom Ergebnis-Branch und haengt sie ohne
# Neukodierung zu RENDERORDNER/probe-<name>.mp4 zusammen (name = Szenenname ohne "cNN_"). Danach: werkzeug/schnittfassung.py.
set -e; SZ=$1; R=$2; Z=${3:-vast-ergebnis-kaiphas}; T=$(mktemp -d); mkdir -p $R
git fetch -q origin $Z; git --work-tree=$T checkout -q FETCH_HEAD -- . ; git reset -q
ls $T/$SZ-*.mp4 | sort | sed "s/.*/file '&'/" > $T/liste.txt; echo "$(wc -l < $T/liste.txt) Stuecke"
ffmpeg -nostdin -y -loglevel error -f concat -safe 0 -i $T/liste.txt -c copy -movflags +faststart $R/probe-${SZ#c*_}.mp4
ffprobe -v error -count_packets -select_streams v:0 -show_entries stream=nb_read_packets,width,height -of default=nw=1 $R/probe-${SZ#c*_}.mp4
