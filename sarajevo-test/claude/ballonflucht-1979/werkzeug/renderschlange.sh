#!/bin/bash
# Rendert Szenen nacheinander (ein Prozess nutzt die 4 Kerne fast aus). Aufruf: werkzeug/renderschlange.sh RENDERORDNER c06_poessneck c07_hoch ...
# Fortschritt: RENDERORDNER/fertig.txt ("szene rueckgabewert"), Protokoll je Szene RENDERORDNER/<szene>.log. Im Hintergrund starten (nohup … &).
V=${1:?Renderordner}; shift; mkdir -p "$V"
for l in "$@"; do OUTDIR="$V" nice python3 code/$l.py video > "$V/$l.log" 2>&1; echo "$l $?" >> "$V/fertig.txt"; done
echo ALLES >> "$V/fertig.txt"
