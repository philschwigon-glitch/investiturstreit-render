#!/bin/bash
# Renderlauf auf einer gemieteten Vast-Maschine mit NVIDIA-Karte (ubuntu:24.04, kein Fernzugang): rendert EINE Szene in TEILE
# Zeitabschnitten (PAR zugleich) und schiebt jedes fertige Stueck einzeln per Deploy-Schluessel auf den Branch ZIEL.
# Zuerst zwei Standbilder als Probe (Shader/Treiber) – schlaegt das fehl, bricht der Lauf mit der Fehlermeldung im Protokoll ab.
# Umgebung: RENDER_DEPLOY_SEED (Vast-Kontovariable), SZENE (z. B. c00_hof), DAUER (Sekunden), TEILE (Vorgabe 12), PAR (Vorgabe = TEILE),
#           PROBE ("23 40" = Zeiten der Probebilder), ZIEL (Vorgabe vast-ergebnis-kaiphas), STAND (Commit; Vorgabe Branchspitze).
# Zusammensetzen danach lokal: werkzeug/vast-holen.sh
set -u; export DEBIAN_FRONTEND=noninteractive; W=/root/render; mkdir -p $W; cd $W; T0=$(date +%s)
B=claude/kaiphas-video; P=sarajevo-test/claude/kaiphas; REPO=philschwigon-glitch/investiturstreit-render; Z=${ZIEL:-vast-ergebnis-kaiphas}
SZ=${SZENE:?}; N=${TEILE:-12}; D=${DAUER:?}
zeit() { echo "[$(( $(date +%s) - T0 )) s] $*"; }; zeit "START $(nproc) Kerne"
( while sleep 30; do zeit "laeuft: $(tail -qn1 $W/aus/*/log.txt 2>/dev/null | tr '\n' ' ' | cut -c1-200)$(tail -n1 $W/apt.log 2>/dev/null | cut -c1-80)"; done ) &   # Lebenszeichen fuer den Verteiler, schon waehrend der Paketinstallation
# Schneller Start (Rueckmeldung 32): keine empfohlenen Pakete (python3-pip zog sonst den ganzen Compiler nach), kein Mesa/LLVM, ffmpeg als fertiges
# Programm ueber pip, kein zweites apt-get update (das erste lief im Mietbefehl); der Klon holt nur den einen Commit und nur den Projektordner.
apt-get install -y -q --no-install-recommends python3-pip git openssh-client ca-certificates libegl1 libgl1 libopengl0 fonts-inter > $W/apt.log 2>&1; zeit "apt rc $?"
pip3 install --break-system-packages -q moderngl scipy mapbox-earcut pillow numpy cryptography imageio-ffmpeg > $W/pip.log 2>&1; zeit "pip rc $?"
command -v ffmpeg > /dev/null || ln -s "$(python3 -c 'import imageio_ffmpeg as f; print(f.get_ffmpeg_exe())')" /usr/local/bin/ffmpeg; ffmpeg -version > /dev/null 2>&1 || { echo "FEHLER ffmpeg"; exit 1; }
mkdir repo && (cd repo && git init -q && git remote add origin https://github.com/$REPO && git sparse-checkout set $P/code $P/data $P/werkzeug && git fetch -q --depth 1 --filter=blob:none origin ${STAND:-$B} && git checkout -q FETCH_HEAD) || { echo "FEHLER Klon"; exit 1; }
zeit "Stand $(cd repo && git rev-parse HEAD), Klon fertig, $(nvidia-smi --query-gpu=name,memory.total --format=csv,noheader 2>&1 | head -1)"
mkdir -p /root/.ssh && chmod 700 /root/.ssh && python3 repo/$P/werkzeug/vast-schluessel.py /root/.ssh/render || { echo "FEHLER Schluessel"; exit 1; }
unset RENDER_DEPLOY_SEED
echo "github.com ssh-ed25519 AAAAC3NzaC1lZDI1NTE5AAAAIOMqqnkVzrm0SdG6UOoqKLsabgH5C9okWi0dh2l9GKJl" > /root/.ssh/known_hosts
# ueber ssh.github.com:443 – manche Anbieter sperren Port 22 (so ging am 9.12.2026 ein fertiger Lauf verloren)
export GIT_SSH_COMMAND="ssh -i /root/.ssh/render -o Hostname=ssh.github.com -p 443 -o HostKeyAlias=github.com -o IdentitiesOnly=yes -o StrictHostKeyChecking=yes -o UserKnownHostsFile=/root/.ssh/known_hosts"
schieben() { ( flock 9; [ -z "${2:-}" ] || cp $2 $W/erg/$3; [ -z "${4:-}" ] || cp $4 $W/erg/$5; cd $W/erg && git add -A && git commit -q -m "$1" && git push -q -f git@github.com:$REPO.git HEAD:refs/heads/$Z && echo "Push ok: $1" || echo "FEHLER Push $1" ) 9> $W/sperre; }
mkdir erg && (cd erg && git init -q -b $Z && git config user.name render && git config user.email render@localhost && echo "Renderlauf $SZ $(date -u +%FT%TZ), Stand $(cd ../repo && git rev-parse HEAD)" > LAUF.txt); schieben "Renderlauf begonnen"
cd $W/repo/$P; python3 -c "import moderngl; c = moderngl.create_standalone_context(backend='egl'); print('GL', c.info['GL_RENDERER'], '|', c.info['GL_VERSION'])" 2>&1 | tail -2
t=$(date +%s); python3 -X faulthandler code/$SZ.py sheet $W/erg/probe.jpg ${PROBE:-1} > $W/probe.log 2>&1; rc=$?
if [ $rc -ne 0 ]; then echo "FEHLER Probe rc $rc"; tail -c 3000 $W/probe.log; cp $W/probe.log $W/erg/; schieben "Probe fehlgeschlagen"; echo ENDE; exit 1; fi
zeit "Probe ok nach $(( $(date +%s) - t )) s (erstes Bild)"; schieben "Probe"
eine() {
  i=$1; t=$(date +%s); o=$W/aus/$(printf %02d $i); mkdir -p $o
  read a b < <(python3 -c "import math; n=round($D*30); s=math.ceil(n/$N); print(min(n,$i*s)/30, min(n,($i+1)*s)/30)")
  (cd $W/repo/$P && OUTDIR=$o CRF=${CRF:-16} python3 -X faulthandler code/$SZ.py video $a $b) > $o/log.txt 2>&1; rc=$?
  f=$(ls $o/*.mp4 2>/dev/null | head -1)
  if [ $rc -ne 0 ] || [ -z "$f" ]; then echo "FEHLER Stueck $i rc $rc"; tail -5 $o/log.txt; return; fi
  if [ $(stat -c %s "$f") -gt 95000000 ]; then ffmpeg -nostdin -y -loglevel error -i "$f" -c:v libx264 -crf 22 -preset fast -pix_fmt yuv420p -movflags +faststart "$f.k.mp4" && mv "$f.k.mp4" "$f"; fi
  k=$SZ-$(printf %02d $i); schieben "$SZ Stueck $i" "$f" $k.mp4 $o/log.txt $k.log      # Kopieren erst in der Sperre, sonst nimmt ein fremder Commit die Datei mit
  echo "FERTIG Stueck $i ($a-$b s) $(tail -1 $o/log.txt) | $(( $(date +%s) - t )) s"
}
export -f eine schieben; export W P REPO Z SZ N D GIT_SSH_COMMAND
# NUR="0 1 2": nur diese Stuecke (mehrere Maschinen teilen sich einen Lauf, jede mit eigenem ZIEL-Branch)
{ if [ -n "${NUR:-}" ]; then echo $NUR | tr ' ' '\n'; else seq 0 $((N - 1)); fi; } | xargs -P ${PAR:-$N} -I{} bash -c 'eine {}'
echo "ALLES nach $(( $(date +%s) - T0 )) s"
