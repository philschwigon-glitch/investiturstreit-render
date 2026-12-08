#!/bin/bash
# Richtet eine frische Cloud-Sitzung zum Rendern ein (als root). Danach pruefen: python3 code/t_kit.py sheet OUT.png 1.5 11.5 13.2
# Achtung: sheet/still erwarten Sekunden AB SZENENBEGINN (ta - A0), nicht die Aufnahmezeit.
set -e
pip install -q moderngl scipy mapbox-earcut pillow numpy
apt-get update -q && apt-get install -y -q libegl1 libgl1-mesa-dri libosmesa6 ffmpeg
ls /usr/share/fonts/opentype/inter/Inter-Bold.otf >/dev/null || apt-get install -y -q fonts-inter
