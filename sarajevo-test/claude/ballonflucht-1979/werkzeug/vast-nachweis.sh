#!/bin/bash
# Rendernachweis auf einer gemieteten Maschine mit NVIDIA-Karte (ohne Mesa-Vorgaben): 5 Sekunden aus c08, danach Eckdaten der
# Datei und drei verkleinerte Bilder als base64 ins Protokoll (zum Vergleich mit dem Software-Render). Kein Push, keine Geheimnisse.
export DEBIAN_FRONTEND=noninteractive; cd /root
apt-get update -q > /dev/null 2>&1; apt-get install -y -q python3-pip git ffmpeg libegl1 libgl1-mesa-dri libosmesa6 fonts-inter > /root/apt.log 2>&1; echo "apt rc $?"
pip3 install --break-system-packages -q moderngl scipy mapbox-earcut pillow numpy > /root/pip.log 2>&1; echo "pip rc $?"
B=claude/sarajevo-1914-video-nxtfnk; P=sarajevo-test/claude/ballonflucht-1979
git clone -q --depth 1 --filter=blob:none --sparse --branch $B https://github.com/philschwigon-glitch/investiturstreit-render repo && (cd repo && git sparse-checkout set $P/code $P/data $P/bilder $P/audio $P/werkzeug); echo "Klon rc $?"
python3 repo/$P/werkzeug/vast-egltest.py
mkdir -p aus; T0=$(date +%s.%N); (cd repo/$P && OUTDIR=/root/aus python3 -X faulthandler code/c08_rechnung.py video 0 5 2>&1 | tail -4); echo "Render rc ${PIPESTATUS[0]}, $(echo "$(date +%s.%N) - $T0" | bc 2>/dev/null) s"
F=aus/probe-rechnung.mp4; ls -la $F; ffprobe -v error -count_packets -select_streams v:0 -show_entries stream=codec_name,width,height,r_frame_rate,nb_read_packets,duration -of default=nw=1 $F; sha256sum $F
for t in 0.5 2.5 4.9; do ffmpeg -nostdin -loglevel error -y -ss $t -i $F -frames:v 1 -vf scale=480:270 -q:v 7 -update 1 /root/b.jpg; echo "BILD $t ANFANG"; base64 -w 76 /root/b.jpg; echo; echo "BILD $t SCHLUSS"; done
echo ENDE
