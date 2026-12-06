"""Hoerproben: Stimme + Geraeusche + Musik fuer einen Abschnitt, nur Ton.
Aufruf: python3 ausgabe/code/musikprobe.py SFX.wav MUSIK.mp3 START ENDE OUT.mp3 [dB]
Musik wird bei Bedarf wiederholt, 2 s ein- und 3 s ausgeblendet."""
import subprocess, sys
sfx, mus, a, b, out = sys.argv[1], sys.argv[2], float(sys.argv[3]), float(sys.argv[4]), sys.argv[5]
db = float(sys.argv[6]) if len(sys.argv) > 6 else -24.0
d = b - a
fc = (f"[0:a]atrim={a}:{b},asetpts=PTS-STARTPTS,aresample=44100,apad[v];"
      f"[1:a]atrim={a}:{b},asetpts=PTS-STARTPTS,aresample=44100,apad[s];"
      f"[2:a]aresample=44100,loudnorm=I=-16:TP=-2:LRA=9,volume={db + 16}dB,"
      f"afade=t=in:d=2,afade=t=out:st={d - 3}:d=3[m];"
      f"[v][s][m]amix=inputs=3:duration=shortest:normalize=0[o]")
subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", "audio/Sarajevo F5c komplett.mp3", "-i", sfx,
                "-stream_loop", "-1", "-i", mus, "-filter_complex", fc, "-map", "[o]", "-t", str(d),
                "-c:a", "libmp3lame", "-b:a", "128k", out], check=True)
