#!/bin/bash
# Schreibtest fuer den Deploy-Key von einer gemieteten Maschine: baut den Schluessel aus der Vast-Kontovariable RENDER_DEPLOY_SEED,
# pusht eine kleine Textdatei auf den Branch vast-schreibtest. Gibt nie Schluesselmaterial aus (nur den oeffentlichen Fingerabdruck).
export DEBIAN_FRONTEND=noninteractive; cd /root
apt-get update -q > /dev/null 2>&1; apt-get install -y -q git openssh-client python3 python3-cryptography > /root/apt.log 2>&1; echo "apt rc $?"
REPO=philschwigon-glitch/investiturstreit-render; P=sarajevo-test/claude/ballonflucht-1979; C=${STAND:-claude/sarajevo-1914-video-nxtfnk}
[ -n "$RENDER_DEPLOY_SEED" ] && echo "Kontovariable vorhanden" || { echo "FEHLER Kontovariable fehlt"; exit 1; }
curl -sSL https://raw.githubusercontent.com/$REPO/$C/$P/werkzeug/vast-schluessel.py -o /root/vs.py || { echo "FEHLER Abruf"; exit 1; }
mkdir -p /root/.ssh && chmod 700 /root/.ssh && python3 /root/vs.py /root/.ssh/render > /dev/null 2>&1 || { echo "FEHLER Schluessel"; exit 1; }
unset RENDER_DEPLOY_SEED
echo "Fingerabdruck $(ssh-keygen -y -f /root/.ssh/render 2>/dev/null | ssh-keygen -lf - 2>/dev/null | cut -d' ' -f2)"
echo "github.com ssh-ed25519 AAAAC3NzaC1lZDI1NTE5AAAAIOMqqnkVzrm0SdG6UOoqKLsabgH5C9okWi0dh2l9GKJl" > /root/.ssh/known_hosts
export GIT_SSH_COMMAND="ssh -i /root/.ssh/render -o IdentitiesOnly=yes -o StrictHostKeyChecking=yes -o UserKnownHostsFile=/root/.ssh/known_hosts"
mkdir t && cd t && git init -q -b vast-schreibtest && git config user.name render && git config user.email render@localhost
echo "Schreibtest $(date -u +%FT%TZ) von $(hostname)" > SCHREIBTEST.txt && git add -A && git commit -q -m "Schreibtest"
git push -q -f git@github.com:$REPO.git HEAD:refs/heads/vast-schreibtest 2> /root/push.log && echo "PUSH OK $(git rev-parse HEAD)" || { echo "FEHLER Push"; grep -i "denied\|permission\|read-only\|fatal" /root/push.log | head -3; }
echo ENDE
