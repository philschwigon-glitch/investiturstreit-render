# Übergabe Kaiphas-Video („Jesus-Video“) – offener Auftrag vom 14.12.

Regeln, Szenengrenzen, Abhängigkeiten und 4K-Ablauf: `CLAUDE.md` (gleicher Ordner). Der Film war fertig (4K mit Musik geliefert); der Nutzer hat danach
eine neue Sprecherdatei geschickt (`…love.mp3`, 1811,8 s statt 1776,1 s; liegt NICHT im Repository – im neuen Chat wieder anhängen) und Änderungen beauftragt.

## Auftrag des Nutzers (sinngemäß, vollständig)
1. **Fassung OHNE Hintergrundmusik**, nur mit der neuen Sprecherdatei. (Seine zuerst genannten Lautstärkewünsche – Musikblock 1 −2,5 dB, Block bei 5:23 −2 dB –
   hat er selbst durch „Hintergrundmusik erstmal komplett weg“ ersetzt; für eine spätere Musikfassung merken.)
2. **0:45:** Lupe mit den heiligen Gewändern („sacred robes“), die in der Antonia (römische Burg) verwahrt werden – als Innendarstellung in unserem Stil, kein KI-Bild.
3. **Um Minute 8:** das Umwerfen der Tische ruckartiger/echter.
4. **17:16:** Figuren laufen durch die Tür hindurch → beheben.
5. **Neuer Schluss:** Der Absatz von „Then the worst thing you've ever done wouldn't be the last thing said about you.“ bis „He's asked, three times: Do you love me?“ ist
   durch einen längeren Petrus-Text ersetzt (Feuer im Hof, dreimal „I don't know him“; zweites Feuer am See, dreimal „Do you love me?“; Petrus sagt ja, ihm ist vergeben,
   er wird Leiter; „That's the offer these texts make to you, too …“). Passend neu animieren, das bisherige Ende danach anhängen.
   Sprechzeiten: `quellen/wortzeiten-schluss-neu.md` (bis 1730,5 s gleich, danach alles +35,69 s).
6. Danach **direkt in 4K auf Vast** rendern. Bei Unsicherheit zum neuen Schluss dem Nutzer vorher ein paar Standbilder schicken.

## Stand
- Code-Änderungen eines Helfers liegen im Branch, **alle ungeprüft, nichts gerendert**: `code/k01_montag.py` (Lupe), `code/k06_tische.py` (Umwerfen),
  `code/k13_pilatus_weg.py` (Tür), `code/k23_schluss.py` (neuer Schluss, großer Umbau), `quellen/annahmen-modell.md`.
- Nächste Schritte: Standbilder/Bildfolgen dieser vier Stellen prüfen (Durchdringungen messen, Übergaben k22→k23 und Nachbarn laut Abhängigkeitsliste in `CLAUDE.md`);
  Schluss-Standbilder dem Nutzer zeigen; geänderte Szenen in 4K rendern (neuer ZIEL-Branch); unveränderte Szenen aus den vorhandenen 4K-Stücken
  (Branches laut `CLAUDE.md`, zuletzt `vast-kaiphas-4ke`) wiederverwenden; Bild neu zusammensetzen und NUR die neue Sprecherdatei als Ton unterlegen.
- Die fertigen 4K-Endstücke mit Musik lagen nur im Arbeitsordner des alten Chats; sie müssen aus den Vast-Branches neu zusammengesetzt werden.
- Abschnitt „Schlussbericht des Helfers“ unten wird nachgetragen, falls er noch eintrifft.
