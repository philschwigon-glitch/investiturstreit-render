#!/bin/bash
# hol4k.sh BRANCH ORDNER szene start TEILE -> holt 4K-Stuecke, zaehlt die Bilder je Stueck, rechnet auf 1080p herunter, misst
P=$(cd "$(dirname "$0")" && pwd); R=$(git -C "$P" rev-parse --show-toplevel); b=$1; o=$2; s=$3; a=$4; n=$5; mkdir -p $o; cd $o; git -C $R fetch -q --depth 1 origin $b || exit 1
: > l_$s.txt; for i in $(seq 0 $((n-1))); do f=$s.$(printf %02d $i).mp4; git -C $R show FETCH_HEAD:$f > q_$f || echo FEHLT $f; echo "file 'q_$f'" >> l_$s.txt
  echo "$f Bilder $(ffprobe -v error -count_packets -select_streams v -show_entries stream=nb_read_packets -of csv=p=0 q_$f)"; done
ffmpeg -v error -y -f concat -i l_$s.txt -vf scale=1920:1080:flags=lanczos -c:v libx264 -crf 17 -preset fast -pix_fmt yuv420p $s.mp4; rm -f q_$s.*.mp4
echo "$s Dauer $(ffprobe -v error -show_entries format=duration -of csv=p=0 $s.mp4) Bilder $(ffprobe -v error -count_packets -select_streams v -show_entries stream=nb_read_packets -of csv=p=0 $s.mp4)"
python3 $P/mess.py $s.mp4 $a $s 2.4 | cut -c1-900; python3 $P/tempo.py $s.mp4 $a | tail -6
