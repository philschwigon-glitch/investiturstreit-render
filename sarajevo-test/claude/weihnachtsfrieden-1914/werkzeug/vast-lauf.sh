#!/bin/bash
# Renderlauf Weihnachtsfrieden auf einer Mietmaschine mit NVIDIA-Karte (Ubuntu 24.04), kein Fernzugang. Jede Szene wird in TEILE Stuecken zugleich
# gerendert, verlustfrei aneinandergehaengt und per Deploy-Schluessel auf den Branch ZIEL geschoben.
# Umgebung: RENDER_DEPLOY_SEED (Vast-Kontovariable), SZENEN ("k01_montag:87.4 k02_x:120.0" = Name:Dauer in s), TEILE (Vorgabe 8), ZIEL, SCALE.
set -u; export DEBIAN_FRONTEND=noninteractive; W=/root/render; mkdir -p $W; cd $W; T0=$(date +%s)
B=claude/sarajevo-1914-video-nxtfnk; P=sarajevo-test/claude/weihnachtsfrieden-1914; REPO=philschwigon-glitch/investiturstreit-render; Z=${ZIEL:-vast-weihnacht}
for v in 1 2 3 4; do   # Lauf 69/69b/70: apt scheiterte (rc 100; security-Spiegel 404 bei python3.12-dev, nur Empfehlung von pip) -> wiederholen, Sperren abwarten, Grund ins Protokoll
  while fuser /var/lib/dpkg/lock-frontend /var/lib/apt/lists/lock > /dev/null 2>&1; do sleep 5; done
  apt-get update -q > $W/apt.log 2>&1; apt-get -f install -y -q >> $W/apt.log 2>&1; apt-get install -y -q --no-install-recommends --fix-missing python3-pip git ffmpeg openssh-client libegl1 libgl1-mesa-dri libosmesa6 fonts-inter fonts-dejavu-core fonts-liberation >> $W/apt.log 2>&1; r=$?
  echo "apt rc $r (Versuch $v)"; [ $r = 0 ] && break; grep -E "^E:|^W:|Err" $W/apt.log | tail -4; sleep 20; done
pip3 install --break-system-packages -q moderngl scipy mapbox-earcut pillow numpy cryptography > $W/pip.log 2>&1; echo "pip rc $?"
git clone -q --depth 1 --filter=blob:none --sparse --branch $B https://github.com/$REPO repo && (cd repo && git sparse-checkout set $P/code $P/data $P/bilder $P/werkzeug) || { echo "FEHLER Klon"; exit 1; }
echo "Stand $(cd repo && git rev-parse HEAD), Klon nach $(( $(date +%s) - T0 )) s, Kerne $(nproc)"
mkdir -p /root/.ssh && chmod 700 /root/.ssh && python3 repo/$P/werkzeug/vast-schluessel.py /root/.ssh/render || { echo "FEHLER Schluessel"; exit 1; }
unset RENDER_DEPLOY_SEED
echo "github.com ssh-ed25519 AAAAC3NzaC1lZDI1NTE5AAAAIOMqqnkVzrm0SdG6UOoqKLsabgH5C9okWi0dh2l9GKJl" > /root/.ssh/known_hosts
export GIT_SSH_COMMAND="ssh -i /root/.ssh/render -o IdentitiesOnly=yes -o StrictHostKeyChecking=yes -o UserKnownHostsFile=/root/.ssh/known_hosts"
mkdir erg && (cd erg && git init -q -b $Z && git config user.name render && git config user.email render@localhost && echo "Renderlauf $(date -u +%FT%TZ), Stand $(cd ../repo && git rev-parse HEAD)" > LAUF.txt && git add -A && git commit -q -m "Renderlauf begonnen" && git push -q -f git@github.com:$REPO.git HEAD:refs/heads/$Z && echo "Push Start ok" || echo "FEHLER Push Start")
N=${TEILE:-8}
for eintrag in ${SZENEN:?}; do
  IFS=: read sz dur nur <<< "$eintrag"; IDX=$(echo ${nur:-$(seq -s, 0 $((N - 1)))} | tr , ' '); t=$(date +%s);   # Name:Dauer[:Stuecke, z. B. 2,3 = nur diese Stuecke neu]
  mkdir -p $W/aus/$sz; : > $W/aus/$sz/liste.txt
  for i in $IDX; do
    read a b < <(python3 -c "import sys;d=float(sys.argv[1]);n=int(sys.argv[2]);i=int(sys.argv[3]);f=int(round(d*30));print(f*i//n/30, f*(i+1)//n/30)" $dur $N $i)
    mkdir -p $W/aus/$sz/t$i; echo "file 't$i/$(printf %02d $i).mp4'" >> $W/aus/$sz/liste.txt
    (cd $W/repo/$P && OUTDIR=$W/aus/$sz/t$i timeout -s ABRT ${FRIST:-900} python3 -X faulthandler code/$sz.py video $a $b > $W/aus/$sz/t$i.log 2>&1; mv $W/aus/$sz/t$i/*.mp4 $W/aus/$sz/t$i/$(printf %02d $i).mp4) &
  done
  ( while sleep 20; do echo "lauf $(( $(date +%s) - t )) s: $(for i in $IDX; do tail -c 300 $W/aus/$sz/t$i.log | tr '\r' '\n' | tail -1 | cut -c1-40; done | tr '\n' '|')"; done ) & WD=$!
  wait $(jobs -p | grep -v $WD); kill $WD
  echo "gerendert nach $(( $(date +%s) - t )) s: $(cd $W/aus/$sz && du -ch t*/*.mp4 | tail -1)"
  # kaputte Stuecke (Kodierer abgebrochen, Datei ohne Kopf) einzeln und nacheinander neu rendern - sonst merkt man es erst nach dem Holen
  for i in $IDX; do
    f=$W/aus/$sz/t$i/$(printf %02d $i).mp4; soll=$(python3 -c "import sys;d=float(sys.argv[1]);n=int(sys.argv[2]);i=int(sys.argv[3]);f=int(round(d*30));print(f*(i+1)//n-f*i//n)" $dur $N $i)
    # auch abgeschnittene Stuecke zaehlen als kaputt (Lauf 65: Grafikkarte fiel aus, vier Stuecke waren lesbar, aber zu kurz)
    [ "$(ffprobe -v error -count_packets -select_streams v -show_entries stream=nb_read_packets -of csv=p=0 $f 2>/dev/null)" = "$soll" ] && continue
    echo "KAPUTT $sz Stueck $i, neu: $(tail -c 400 $W/aus/$sz/t$i.log | tr '\r' '\n' | tail -3 | cut -c1-160 | tr '\n' '|')"; rm -f $W/aus/$sz/t$i/*.mp4
    read a b < <(python3 -c "import sys;d=float(sys.argv[1]);n=int(sys.argv[2]);i=int(sys.argv[3]);f=int(round(d*30));print(f*i//n/30, f*(i+1)//n/30)" $dur $N $i)
    (cd $W/repo/$P && OUTDIR=$W/aus/$sz/t$i timeout -s ABRT ${FRIST:-900} python3 -X faulthandler code/$sz.py video $a $b > $W/aus/$sz/t$i.log 2>&1; mv $W/aus/$sz/t$i/*.mp4 $f)
    [ "$(ffprobe -v error -count_packets -select_streams v -show_entries stream=nb_read_packets -of csv=p=0 $f 2>/dev/null)" = "$soll" ] && echo "Stueck $i neu ok"   # Lauf 73: 262-Byte-Datei galt als ok || { echo "FEHLER $sz Stueck $i wieder kaputt"; tail -20 $W/aus/$sz/t$i.log; rm -f $f; }
  done
  # jedes Stueck einzeln schieben (GitHub nimmt nichts ueber 100 MB; so sieht man auch, wie weit der Upload ist). Lokal: ffmpeg -f concat -c copy
  for i in $IDX; do
    f=$W/aus/$sz/t$i/$(printf %02d $i).mp4; [ -f $f ] || { echo "FEHLER $sz Stueck $i"; tail -20 $W/aus/$sz/t$i.log; continue; }
    (cd $W/erg && cp $f $sz.$(printf %02d $i).mp4 && git add -A && git commit -q -m "$sz $i" && { timeout 600 git push -q git@github.com:$REPO.git HEAD:refs/heads/$Z || { sleep 20; timeout 900 git push -q git@github.com:$REPO.git HEAD:refs/heads/$Z; } || { sleep 60; timeout 900 git push -q git@github.com:$REPO.git HEAD:refs/heads/$Z; }; } && echo "Push $sz $i ok ($(stat -c %s $f) B, $(( $(date +%s) - t )) s)" || echo "FEHLER Push $sz $i ($(stat -c %s $f) B)")
  done
  echo "FERTIG $sz nach $(( $(date +%s) - t )) s"
done
echo "ALLES nach $(( $(date +%s) - T0 )) s"
