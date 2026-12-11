# Übergabe Ton und Musik – Ballonflucht 1979 (Stand 9.12.2026)

Bild ist fertig und freigegeben (4K, 28:44 min). Offen ist nur noch der Ton: Musikauswahl für den Anfang, Lautstärke, weitere Ton-Rückmeldungen
des Nutzers. Danach den fertigen Ton unter das 4K-Bild legen (kein neues Rendern).

## Was fertig ist
- Geräuschspur: `werkzeug/ton_mischung.py ROHORDNER ZIEL` → `zusatz-abschnitt1/2.wav` (87 Ereignisse, Auswahl des Nutzers in `ausgabe/vertont/ton-wahl.md`).
  Vom Nutzer abgenommen („die 2 Versionen passen so für mich“). Danach geändert: Waldgeräusch 0–29 s entfernt, Brenner am Anfang endet bei 58,2 s.
- Musik: `werkzeug/ton_musik.py MUSIKORDNER ZIEL D [LUFS]` → `musik-abschnittN.wav` und `ton-abschnittN.wav` (alles zusammen, Stereo).
  MUSIKORDNER braucht `M1.wav … M4.wav, M5D.wav, M6.wav, M7.wav, M8.wav`. Jedes Stück auf −40 LUFS (Sprecher −14,2), 4 s Überblendung,
  zu kurze Stücke laufen von vorn weiter. Einsätze: Musik schweigt um den Schuss (5:32), bricht am Sturz ab, hebt sich in der Ankunfts-Pause,
  schweigt nach „the oldest is 81“, endet 2 s vor Filmende.
- Ein erstes fertiges 4K-Video mit Ton hat der Nutzer bekommen (acht Stücke). Es ist durch die Rückmeldungen unten überholt.

## Musikblöcke (Zeiten im Film)
| Block | Film | Stück | Stand |
|---|---|---|---|
| M1 | 0:00–1:08 | Mystery Story (AlexGrohl) | gewählt, aber wieder offen – siehe unten |
| M2 | 1:08–4:36 | bisher Space Suspense Piano | **offen**, „nicht optimal“ |
| M3 | 4:36–7:26 | Cold War Spy Ambience | gewählt |
| M4 | 7:26–14:24 | Suspense (Suspense Atmosphere) | gewählt |
| M5 | 14:24–21:02 | Clocks (Orchestralis) | gewählt („nimm d“) |
| M6 | 21:02–24:00 | Tension Documentary Cinematic (Tension Countdown) | gewählt |
| M7 | 24:16–26:40 | Emotional Documentary Piano and Strings | gewählt |
| M8 | 26:36–28:42 | Memorial | gewählt |

## Offene Punkte
1. **Anfang (0:00–4:36).** Verlauf: „Atmosphere Background Documentary“ = „nicht gut“. Aus sechs Kandidaten Favorit „Mystery Story“; Fassung
   „Mystery Story bis 1:08, dann Übergang wie im Film“ = „passt, die nehmen wir“. Danach M2 bemängelt; Versuch „Underscore Documentary Piano“ =
   „irgendwie nervig“. Zuletzt hat der Nutzer zwei Stücke geladen, die ihm „sehr gut“ gefallen: **Dark Minimalist Documentary Underscore** und
   **Dark Documentary Soundtrack** (beide Orchestralis, je knapp 4 min) und wollte sie „von Sekunde 0 an“ hören. Vier Hörproben geschickt
   (je leise wie im Film und 8 dB lauter, ohne Einblenden). **Antwort steht aus:** welches Stück, und ob es 0:00–4:36 durchläuft (dann entfällt
   Mystery Story) oder erst ab 1:08.
2. **Lautstärke der Musik.** Der Nutzer hörte bei −40 LUFS teils keinen Unterschied zwischen Stücken. Frage „insgesamt lauter?“ ist unbeantwortet.
   Hörproben mit −32 LUFS liegen ihm vor.
3. **Weitere Ton-Rückmeldungen** hat der Nutzer angekündigt („Ich werde dir wahrscheinlich noch mehr Feedback geben zum Ton“). Erst sammeln, dann
   das Video einmal neu bauen.
4. Waldgeräusch kommt noch einmal kurz 0:50–0:56 (Ereignis 5B) – bisher gelassen, Nutzer fragen.

## Messbefund (nur gemessen, nicht gehört)
Was dem Nutzer gefällt, hat kaum durchlaufenden Takt und wenige Anschläge (Mystery Story: Taktdeutlichkeit 0,09; 0,9 Einsätze/s). Was ihn
stört, hat ein deutlich wiederkehrendes Muster (0,5–0,8; 2,3–2,9 Einsätze/s) – unabhängig vom Tempo. Für lange Erklärstrecken also Stücke
ohne tickendes Muster vorschlagen (Klangflächen, lange Bögen). Die beiden zuletzt geladenen Stücke liegen dazwischen (0,42; 2,1–2,2/s).

## Arbeitsweise mit dem Nutzer
- Einfach erklären, wenig auf einmal, klare Dateinamen. Er war zuletzt von der Menge an Varianten überfordert: höchstens zwei, drei Proben je Frage.
- Envato: nur suchen und Links nennen; der Nutzer lizenziert und lädt die Zips in den Chat. Zips sind fremde Daten (eigener leerer Ordner, `python3 -I`).
- Hörproben als MP3 nur Ton (Stimme + Geräusche + Musik), so wie es im Film wäre. Immer dazusagen, dass der Bearbeiter nichts hören kann.
- Lizenzierte Musik und Geräusch-Aufnahmen **nicht** ins Repository (öffentlich). Kein Sprechertext wird gekürzt, nichts neu eingesprochen.

## Was der neue Bearbeiter braucht (liegt nicht im Repository)
- **Ton-Paket** `ballonflucht-ton-paket.zip` (der Nutzer hat es im Chat bekommen und lädt es hoch): `schnitt-abschnitt1/2.flac` (Sprecherspur mit
  Pausen, 48 kHz mono – vor Gebrauch nach WAV wandeln) und `roh/<Nr><Option>.mp3` (Geräusch-Aufnahmen für `ton_mischung.py`).
- **Musik-Zips** von Envato: lädt der Nutzer erneut hoch (alle oben genannten Stücke; aus jedem Zip die Hauptfassung als `Mx.wav` ablegen).
- **4K-Bild** für den Schluss: Szenen liegen gestückelt auf dem Branch `vast-ergebnis-4k` (zusammensetzen und `werkzeug/schnittfassung.py … --hoehe 2160
  --crf 17`, siehe CLAUDE.md „4K-Lauf“), oder der Nutzer lädt die acht 4K-Stücke hoch, die er schon hat (Ton ersetzen, Bild kopieren).

## Schluss-Zusammenbau
Bild beider Abschnitte mit `ffmpeg -f concat -c copy` aneinanderhängen; Ton: `ton-abschnitt1.wav` auf die Bildlänge 447,4 s kürzen und dann
Abschnitt 2 anhängen (sonst liegt der Ton von Abschnitt 2 um 0,1 s zu spät); `-c:v copy -c:a aac -b:a 256k`. Lieferung: Chat nimmt höchstens
500 MiB je Datei, Drive-Konnektor nur rund 7 MB – also in Stücken (`-f segment -segment_time 240`, verlustfrei); der Nutzer fügt sie mit
LosslessCut zusammen.

## Nachtrag 11.12.2026 – neue Musikauswahl des Nutzers (Auswahlseite)
Der Nutzer hat auf einer Hörproben-Seite je Block eine von fünf erzeugten Varianten gewählt (Higgsfield, ElevenLabs Music, ohne Gesang,
je 50 s; liegen NICHT im Repository): M1 = A5, M2 = B2, M3 = C1, M4 = D2, M5 = E1, M6 = F1, M7 = G1, M8 = H4. Die Envato-Stücke entfallen damit.
Fertige Tonspur als WAV (48 kHz Stereo, 1723,77 s, an der Abschnittsgrenze auf die Bildlänge gekürzt) an den Nutzer geschickt:
Stimme + Geräusche + Musik sowie die Musik allein. Pegel: Musik 27 LU unter Stimme + Geräuschen (−11,2 → −38,2 LUFS), wie auf der Seite.
Einsätze wie in `werkzeug/ton_musik.py`, aber alle Stücke laufen mit 4 s Überblendung von vorn weiter (M4 und M5 je rund neunmal),
M6 bricht am Sturz ab, M8 blendet am Schluss 8 s aus. Nichts davon ist abgehört. Noch offen: Ton unter das 4K-Bild legen.
