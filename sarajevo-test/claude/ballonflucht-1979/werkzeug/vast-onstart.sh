#!/bin/bash
# On-start-Skript fuer eine gemietete Maschine (Ubuntu 24.04, kein SSH noetig): laedt den Projektstand, rendert einen festen
# Auftrag und schiebt das Ergebnis auf einen eigenen Branch. Kein Fernzugang; die Maschine wird von aussen ueber die Vast-API beendet.
# Umgebung: GITHUB_TOKEN (nur dieses Repository, Contents: Read and write; im Vast-Konto als Kontovariable hinterlegen, nie im Repo),
#           AUFTRAG (z. B. "c08_rechnung 0 5"), ZIEL (Branch fuer das Ergebnis, Vorgabe vast-ergebnis), OHNE_PUSH=1 fuer Probelauf.
set -u; export DEBIAN_FRONTEND=noninteractive; W=${ARBEIT:-/root/render}; mkdir -p $W; cd $W; T0=$(date +%s)
B=claude/sarajevo-1914-video-nxtfnk; P=sarajevo-test/claude/ballonflucht-1979; REPO=github.com/philschwigon-glitch/investiturstreit-render
if [ -z "${OHNE_EINRICHTEN:-}" ]; then
  apt-get update -q && apt-get install -y -q python3-pip git ffmpeg libegl1 libgl1-mesa-dri libosmesa6 fonts-inter
  pip3 install --break-system-packages -q moderngl scipy mapbox-earcut pillow numpy
fi
git clone -q --depth 1 --filter=blob:none --sparse --branch $B https://$REPO repo && (cd repo && git sparse-checkout set $P/code $P/data $P/bilder $P/audio $P/werkzeug) || { echo "FEHLER Klon"; exit 1; }
echo "Klon $(( $(date +%s) - T0 )) s, $(du -sh repo | cut -f1)"
set -- ${AUFTRAG:-c08_rechnung 0 5}; sz=$1; mkdir -p aus
# Software-Renderer erzwingen (gleiche Bilder wie in der Cloud-Sitzung), auch wenn eine Grafikkarte da ist
export LIBGL_ALWAYS_SOFTWARE=1 __EGL_VENDOR_LIBRARY_FILENAMES=/usr/share/glvnd/egl_vendor.d/50_mesa.json
(cd repo/$P && OUTDIR=$W/aus python3 code/$sz.py video ${2:-} ${3:-}) > aus/$sz.log 2>&1; echo "Render rc $? nach $(( $(date +%s) - T0 )) s"; ls -la aus
[ -n "${OHNE_PUSH:-}" ] && exit 0
mkdir erg && cd erg && git init -q -b ${ZIEL:-vast-ergebnis} && cp ../aus/* . && git add -A && git -c user.name=render -c user.email=render@localhost commit -q -m "Ergebnis $AUFTRAG"
git -c credential.helper= -c "http.extraheader=Authorization: Basic $(printf 'x-access-token:%s' "$GITHUB_TOKEN" | base64 -w0)" push -q -f https://$REPO HEAD:refs/heads/${ZIEL:-vast-ergebnis} && echo "Push ok" || echo "FEHLER Push"
