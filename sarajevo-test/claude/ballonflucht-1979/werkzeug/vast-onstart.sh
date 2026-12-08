#!/bin/bash
# On-start-Skript fuer eine gemietete Maschine mit NVIDIA-Karte (Ubuntu 24.04): laedt den Projektstand, rendert einen festen
# Auftrag nativ auf der Karte und schiebt das Ergebnis per Deploy-Schluessel auf einen eigenen Branch. Kein Fernzugang.
# Umgebung: RENDER_DEPLOY_SEED (Vast-Kontovariable, nie im Repo oder Protokoll), AUFTRAG (z. B. "c08_rechnung 0 5"),
#           ZIEL (Branch, Vorgabe vast-ergebnis), OHNE_PUSH=1 fuer einen Probelauf.
set -u; export DEBIAN_FRONTEND=noninteractive; W=${ARBEIT:-/root/render}; mkdir -p $W; cd $W; T0=$(date +%s)
B=claude/sarajevo-1914-video-nxtfnk; P=sarajevo-test/claude/ballonflucht-1979; REPO=philschwigon-glitch/investiturstreit-render
if [ -z "${OHNE_EINRICHTEN:-}" ]; then
  apt-get update -q > /dev/null 2>&1; apt-get install -y -q python3-pip git ffmpeg openssh-client libegl1 libgl1-mesa-dri libosmesa6 fonts-inter > $W/apt.log 2>&1; echo "apt rc $?"
  pip3 install --break-system-packages -q moderngl scipy mapbox-earcut pillow numpy cryptography > $W/pip.log 2>&1; echo "pip rc $?"
fi
git clone -q --depth 1 --filter=blob:none --sparse --branch $B https://github.com/$REPO repo && (cd repo && git sparse-checkout set $P/code $P/data $P/bilder $P/audio $P/werkzeug) || { echo "FEHLER Klon"; exit 1; }
echo "Klon nach $(( $(date +%s) - T0 )) s"
if [ -z "${OHNE_PUSH:-}" ]; then
  mkdir -p /root/.ssh && chmod 700 /root/.ssh && python3 repo/$P/werkzeug/vast-schluessel.py /root/.ssh/render || { echo "FEHLER Schluessel"; exit 1; }
  echo "github.com ssh-ed25519 AAAAC3NzaC1lZDI1NTE5AAAAIOMqqnkVzrm0SdG6UOoqKLsabgH5C9okWi0dh2l9GKJl" > /root/.ssh/known_hosts
fi
unset RENDER_DEPLOY_SEED
set -- ${AUFTRAG:-c08_rechnung 0 5}; sz=$1; mkdir -p aus
(cd repo/$P && OUTDIR=$W/aus python3 -X faulthandler code/$sz.py video ${2:-} ${3:-}) > aus/$sz.log 2>&1; echo "Render rc $? nach $(( $(date +%s) - T0 )) s"; tail -2 aus/$sz.log; ls -la aus
[ -n "${OHNE_PUSH:-}" ] && exit 0
mkdir erg && cd erg && git init -q -b ${ZIEL:-vast-ergebnis} && cp ../aus/* . && git add -A && git -c user.name=render -c user.email=render@localhost commit -q -m "Ergebnis ${AUFTRAG:-c08_rechnung 0 5}"
GIT_SSH_COMMAND="ssh -i /root/.ssh/render -o IdentitiesOnly=yes -o StrictHostKeyChecking=yes -o UserKnownHostsFile=/root/.ssh/known_hosts" git push -q -f git@github.com:$REPO.git HEAD:refs/heads/${ZIEL:-vast-ergebnis} && echo "Push ok" || echo "FEHLER Push"
