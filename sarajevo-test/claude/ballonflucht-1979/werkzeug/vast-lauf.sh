#!/bin/bash
# Voller Renderlauf auf einer gemieteten Maschine mit NVIDIA-Karte (Ubuntu 24.04): rendert die Szenen aus SZENEN (PAR zugleich)
# und schiebt jede fertige Datei einzeln per Deploy-Schluessel auf den Branch ZIEL. Kein Fernzugang.
# Umgebung: RENDER_DEPLOY_SEED (Vast-Kontovariable), SZENEN ("c13_fund c14_spuren ..."), PAR (Vorgabe 6), ZIEL (Vorgabe vast-ergebnis).
set -u; export DEBIAN_FRONTEND=noninteractive; W=/root/render; mkdir -p $W; cd $W; T0=$(date +%s)
B=claude/sarajevo-1914-video-nxtfnk; P=sarajevo-test/claude/ballonflucht-1979; REPO=philschwigon-glitch/investiturstreit-render; Z=${ZIEL:-vast-ergebnis}
apt-get update -q > /dev/null 2>&1; apt-get install -y -q python3-pip git ffmpeg openssh-client libegl1 libgl1-mesa-dri libosmesa6 fonts-inter > $W/apt.log 2>&1; echo "apt rc $?"
pip3 install --break-system-packages -q moderngl scipy mapbox-earcut pillow numpy cryptography > $W/pip.log 2>&1; echo "pip rc $?"
git clone -q --depth 1 --filter=blob:none --sparse --branch $B https://github.com/$REPO repo && (cd repo && git sparse-checkout set $P/code $P/data $P/bilder $P/audio $P/werkzeug) || { echo "FEHLER Klon"; exit 1; }
echo "Stand $(cd repo && git rev-parse HEAD), Klon nach $(( $(date +%s) - T0 )) s, Kerne $(nproc)"
mkdir -p /root/.ssh && chmod 700 /root/.ssh && python3 repo/$P/werkzeug/vast-schluessel.py /root/.ssh/render || { echo "FEHLER Schluessel"; exit 1; }
unset RENDER_DEPLOY_SEED
echo "github.com ssh-ed25519 AAAAC3NzaC1lZDI1NTE5AAAAIOMqqnkVzrm0SdG6UOoqKLsabgH5C9okWi0dh2l9GKJl" > /root/.ssh/known_hosts
export GIT_SSH_COMMAND="ssh -i /root/.ssh/render -o IdentitiesOnly=yes -o StrictHostKeyChecking=yes -o UserKnownHostsFile=/root/.ssh/known_hosts"
mkdir erg && (cd erg && git init -q -b $Z && git config user.name render && git config user.email render@localhost && echo "Renderlauf $(date -u +%FT%TZ), Stand $(cd ../repo && git rev-parse HEAD)" > LAUF.txt && git add -A && git commit -q -m "Renderlauf begonnen" && git push -q -f git@github.com:$REPO.git HEAD:refs/heads/$Z && echo "Push Start ok" || echo "FEHLER Push Start")
eine() {
  sz=$1; t=$(date +%s); mkdir -p $W/aus/$sz
  (cd $W/repo/$P && OUTDIR=$W/aus/$sz python3 -X faulthandler code/$sz.py video) > $W/aus/$sz/$sz.log 2>&1; rc=$?
  f=$(ls $W/aus/$sz/*.mp4 2>/dev/null | head -1)
  if [ $rc -ne 0 ] || [ -z "$f" ]; then echo "FEHLER $sz rc $rc"; tail -5 $W/aus/$sz/$sz.log; return; fi
  # Dateien ueber 95 MB nimmt GitHub nicht an: ohne Neukodierung in Stuecke schneiden (an Schluesselbildern), lokal wieder aneinanderhaengen
  if [ $(stat -c %s "$f") -gt 95000000 ]; then
    T=$(python3 -c "import sys;g=float(sys.argv[1]);d=float(sys.argv[2]);print(max(9,int(55e6/(g/d))))" $(stat -c %s "$f") $(ffprobe -v error -show_entries format=duration -of csv=p=0 "$f"))
    ffmpeg -nostdin -y -loglevel error -i "$f" -c copy -f segment -segment_time $T -reset_timestamps 1 "${f%.mp4}.teil%02d.mp4" && rm "$f"
  fi
  ( flock 9; cd $W/erg && cp $W/aus/$sz/*.mp4 $W/aus/$sz/$sz.log . && git add -A && git commit -q -m "$sz" && git push -q git@github.com:$REPO.git HEAD:refs/heads/$Z && echo "FERTIG $sz $(tail -1 $sz.log) | gesamt $(( $(date +%s) - t )) s, Push ok" || echo "FEHLER Push $sz" ) 9> $W/sperre
}
export -f eine; export W P REPO Z
echo ${SZENEN:?} | tr ' ' '\n' | xargs -P ${PAR:-6} -I{} bash -c 'eine {}'
echo "ALLES nach $(( $(date +%s) - T0 )) s"
