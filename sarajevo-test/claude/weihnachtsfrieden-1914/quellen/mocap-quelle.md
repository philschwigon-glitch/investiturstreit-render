# Bewegungsaufnahmen (Motion Capture)

- Quelle: CMU Graphics Lab Motion Capture Database (mocap.cs.cmu.edu), BVH-Fassung von B. Hahne (cgspeed), geladen über das GitHub-Abbild `una-dinosauria/cmu-mocap`.
- Nutzung: laut READMEFIRST.txt der BVH-Fassung „free for use in research and commercial projects“; die Daten selbst dürfen nicht weiterverkauft werden.
  Im Repository liegt nur die aufbereitete Auswahl `data/mocap.npz` (ein Doppelschritt je Gangart, ein Sturz), nicht die Rohdateien.
- Verwendete Aufnahmen: 07_02 gehen · 08_01 gehen2 · 35_01 gehen3 · 07_04 langsam · 07_12 zügig · 16_35 joggen · 09_01 rennen · 20_06 marsch („soldiers march“) · 90_16 Sturz („fall on face“).
- Verzeichnis aller Aufnahmen: `cmu-mocap-index-text.txt` im Abbild (u. a. Tragen, Hinken, Stolpern, Kriechen, Hinsetzen).
- Aufbereiten: `python3 werkzeug/mocap_prep.py ROHORDNER`; Anwenden: `code/mocap.py`, `innen.figur(pose=…)`, `walk=` nimmt die Aufnahme von selbst (`innen.MOCAP`).

- `stehen` = 77_02 „standing“ (7,8 s): daraus wird nur die Gewichtsverlagerung der Hüfte genommen (Stehende in der Schlange wiegen sich danach, `leben.wiegt`).
