#!/bin/bash
# Diagnose auf einer gemieteten Maschine (Ubuntu 24.04): welche Grafikeinstellung liefert einen Kontext, und laeuft damit ein
# 5-Sekunden-Render? Schreibt nur auf die Standardausgabe (Vast-Protokoll). Kein Push, keine Geheimnisse.
export DEBIAN_FRONTEND=noninteractive; cd /root
apt-get update -q > /dev/null 2>&1; apt-get install -y -q python3-pip git ffmpeg libegl1 libgl1-mesa-dri libosmesa6 fonts-inter > /root/apt.log 2>&1; echo "apt rc $?"
pip3 install --break-system-packages -q moderngl scipy mapbox-earcut pillow numpy > /root/pip.log 2>&1; echo "pip rc $?"
B=claude/sarajevo-1914-video-nxtfnk; P=sarajevo-test/claude/ballonflucht-1979
git clone -q --depth 1 --filter=blob:none --sparse --branch $B https://github.com/philschwigon-glitch/investiturstreit-render repo && (cd repo && git sparse-checkout set $P/code $P/data $P/bilder $P/audio $P/werkzeug); echo "Klon rc $?"
echo "Kerne $(nproc)"; ls /usr/share/glvnd/egl_vendor.d/ /etc/glvnd/egl_vendor.d/ 2>&1; dpkg -l | grep -E "libgl1-mesa-dri|libegl-mesa0" | awk '{print $2, $3}'
MESA=/usr/share/glvnd/egl_vendor.d/50_mesa.json; T=repo/$P/werkzeug/vast-egltest.py
probe() { echo "--- $1"; shift; env "$@" python3 $T 2>&1 | tail -8; echo "rc ${PIPESTATUS[0]}"; }
probe A-ohne-alles X=1
probe B-mesa __EGL_VENDOR_LIBRARY_FILENAMES=$MESA
probe C-mesa-software-16 __EGL_VENDOR_LIBRARY_FILENAMES=$MESA LIBGL_ALWAYS_SOFTWARE=1 LP_NUM_THREADS=16
probe D-mesa-surfaceless-16 __EGL_VENDOR_LIBRARY_FILENAMES=$MESA LIBGL_ALWAYS_SOFTWARE=1 LP_NUM_THREADS=16 EGL_PLATFORM=surfaceless
probe E-software-16 LIBGL_ALWAYS_SOFTWARE=1 LP_NUM_THREADS=16
probe F-mesa-llvmpipe-4 __EGL_VENDOR_LIBRARY_FILENAMES=$MESA GALLIUM_DRIVER=llvmpipe LP_NUM_THREADS=4
render() { echo "=== Render $1"; shift; mkdir -p /root/aus; (cd repo/$P && env "$@" OUTDIR=/root/aus python3 -X faulthandler code/c08_rechnung.py video 0 5 2>&1 | tail -25); echo "rc ${PIPESTATUS[0]}"; ls -la /root/aus; rm -rf /root/aus; }
render wie-im-ersten-Test __EGL_VENDOR_LIBRARY_FILENAMES=$MESA LIBGL_ALWAYS_SOFTWARE=1
render mesa-software-16 __EGL_VENDOR_LIBRARY_FILENAMES=$MESA LIBGL_ALWAYS_SOFTWARE=1 LP_NUM_THREADS=16
render mesa-surfaceless-16 __EGL_VENDOR_LIBRARY_FILENAMES=$MESA LIBGL_ALWAYS_SOFTWARE=1 LP_NUM_THREADS=16 EGL_PLATFORM=surfaceless
render ohne-alles X=1
echo ENDE
