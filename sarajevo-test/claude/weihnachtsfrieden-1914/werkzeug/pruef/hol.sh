#!/bin/bash
# hol.sh BRANCH AUSGABEORDNER szene:start ...  -> holt Stuecke, haengt aneinander, misst, baut Boegen
R=/home/user/investiturstreit-render; S=/tmp/claude-0/s/171186642595/scratchpad/wf; b=$1; o=$2; shift 2; mkdir -p $o; cd $o; git -C $R fetch -q origin $b || exit 1
for e in "$@"; do s=${e%%:*}; a=${e##*:}; : > l.txt; for i in 0 1 2 3 4 5; do git -C $R show FETCH_HEAD:$s.0$i.mp4 > $s.0$i.mp4 || echo FEHLT $s $i; echo "file '$s.0$i.mp4'" >> l.txt; done; ffmpeg -v error -y -f concat -i l.txt -c copy $s.mp4; rm -f $s.0?.mp4; python3 $S/mess.py $s.mp4 $a $s 2.4; done
