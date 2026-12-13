#!/bin/bash
# Voller 4K-Renderlauf des Sarajevo-Films auf einer gemieteten Maschine (Ubuntu 24.04, reine CPU-Arbeit, kein Fernzugang).
# Jede Szene wird in Stuecke von STUECK Bildern geteilt; jedes Stueck rechnet in einem eigenen Prozess (WORKERS=0, eine Kartenkopie)
# und wird einzeln per Deploy-Schluessel auf den Branch ZIEL geschoben. Zusammensetzen: Stuecke je Szene in Namensreihenfolge verketten.
# Umgebung: RENDER_DEPLOY_SEED (Vast-Kontovariable), ZIEL (Vorgabe vast-ergebnis-sarajevo), STUECK (450), PAR (aus Kernen und Speicher),
# SZENEN (Vorgabe alle), SKALA (Vorgabe 2 = 3840x2160), TEST=1 (nur 60 Bilder des Cold Open).
set -u; export DEBIAN_FRONTEND=noninteractive; W=/root/render; mkdir -p $W; cd $W; T0=$(date +%s)
B=claude/sarajevo-1914-video-nxtfnk; P=sarajevo-test/claude/sarajevo-1914; REPO=philschwigon-glitch/investiturstreit-render; Z=${ZIEL:-vast-ergebnis-sarajevo}
apt-get update -q > /dev/null 2>&1; apt-get install -y -q python3-pip git ffmpeg openssh-client fonts-inter > $W/apt.log 2>&1; echo "apt rc $?"
pip3 install --break-system-packages -q pillow numpy cryptography > $W/pip.log 2>&1; echo "pip rc $?"
git clone -q --depth 1 --filter=blob:none --sparse --branch $B https://github.com/$REPO repo && (cd repo && git sparse-checkout set $P/ausgabe/code $P/data $P/bilder $P/audio $P/werkzeug) || { echo "FEHLER Klon"; exit 1; }
KERNE=$(nproc); GB=$(awk '/MemTotal/{print int($2/1048576)}' /proc/meminfo)
echo "Stand $(cd repo && git rev-parse HEAD), Klon nach $(( $(date +%s) - T0 )) s, Kerne $KERNE, Speicher $GB GB, Schrift $(ls /usr/share/fonts/opentype/inter/ | wc -l)"
mkdir -p /root/.ssh && chmod 700 /root/.ssh && python3 repo/$P/werkzeug/vast-schluessel.py /root/.ssh/render || { echo "FEHLER Schluessel"; exit 1; }
unset RENDER_DEPLOY_SEED
echo "github.com ssh-ed25519 AAAAC3NzaC1lZDI1NTE5AAAAIOMqqnkVzrm0SdG6UOoqKLsabgH5C9okWi0dh2l9GKJl" > /root/.ssh/known_hosts
export GIT_SSH_COMMAND="ssh -i /root/.ssh/render -o IdentitiesOnly=yes -o StrictHostKeyChecking=yes -o UserKnownHostsFile=/root/.ssh/known_hosts"
mkdir erg && (cd erg && git init -q -b $Z && git config user.name render && git config user.email render@localhost && echo "Renderlauf $(date -u +%FT%TZ), Stand $(cd ../repo && git rev-parse HEAD)" > LAUF.txt && git add -A && git commit -q -m "Renderlauf begonnen" && git push -q -f git@github.com:$REPO.git HEAD:refs/heads/$Z && echo "Push Start ok" || echo "FEHLER Push Start")
eins() {
  sz=$1; a=$2; b=$3; nm=$(printf "%s_%05d" $sz $a); t=$(date +%s); mkdir -p $W/aus/$nm
  (cd $W/repo/$P && SCALE=${SKALA:-2} CRF=15 PRESET=medium WORKERS=0 FIRST=$a LAST=$b OUTDIR=$W/aus/$nm python3 -X faulthandler ausgabe/code/$sz.py video) > $W/aus/$nm/$nm.log 2>&1; rc=$?
  f=$(ls $W/aus/$nm/*.mp4 2>/dev/null | head -1)
  if [ $rc -ne 0 ] || [ -z "$f" ]; then echo "FEHLER $nm rc $rc"; tail -4 $W/aus/$nm/$nm.log | cut -c1-300; return; fi
  bilder=$(ffprobe -v error -count_packets -select_streams v -show_entries stream=nb_read_packets -of csv=p=0 "$f")
  ( flock 9; cd $W/erg && cp "$f" $nm.mp4 && git add -A && git commit -q -m "$nm" && git push -q git@github.com:$REPO.git HEAD:refs/heads/$Z && echo "FERTIG $nm Bilder $bilder soll $((b - a)) | $(( $(date +%s) - t )) s, Push ok" || echo "FEHLER Push $nm" ) 9> $W/sperre
}
export -f eins; export W P REPO Z
S=${STUECK:-450}
PAR=${PAR:-$(( KERNE < GB / 8 ? KERNE : GB / 8 ))}; [ $PAR -lt 1 ] && PAR=1
LISTE="s07_thirty_seven_days:4905 s01_programme:3747 s05_five_feet:3423 s03_six_chances:2838 s04_safe_route:2505 s06_wrong_turn:2355 s02_six_men:1785 s00_cold_open:1662 s02b_six_men_2:1479"
[ -n "${SZENEN:-}" ] && LISTE="$SZENEN"
[ "${TEST:-0}" = 1 ] && { LISTE="s00_cold_open:60"; S=60; }
for e in $LISTE; do sz=${e%%:*}; n=${e##*:}; a=0; while [ $a -lt $n ]; do b=$((a + S)); [ $b -gt $n ] && b=$n; echo "$sz $a $b"; a=$b; done; done > $W/auftraege.txt
echo "Auftraege $(wc -l < $W/auftraege.txt), gleichzeitig $PAR"
xargs -P $PAR -L 1 bash -c 'eins $0 $1 $2' < $W/auftraege.txt
echo "ALLES nach $(( $(date +%s) - T0 )) s"
