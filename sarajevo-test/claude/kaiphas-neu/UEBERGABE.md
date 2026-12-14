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

## Stand (14.12., früher Morgen): ERLEDIGT und geliefert, Rückmeldung des Nutzers steht aus
- Alle Punkte 1–6 umgesetzt. Geliefert als 18 Teilstücke „kaiphas-4k-ohne-musik-01…15“ (3840×2160, zusammen 1812,0 s = 30:12, Ton nur neue Sprecherdatei, AAC 192k).
- Neu gerendert in 4K: `k23_schluss` (95,5 s), `k01_montag`, `k13_pilatus_weg` → Branch `vast-kaiphas-4kg` (je 20 Teile); `k06_tische` → `vast-kaiphas-4kh` (12 Teile).
  Alle anderen Szenen: Bild unverändert aus den früheren 4K-Stücken, nur Ton ersetzt. Teil 10 = alter Teil bis 971,0 s (1704 Bilder) + neues `k13`.
- Geprüft: Bildzahlen/Dauern aller Teile, 9 Standbilder aus dem fertigen 4K-Material (Lupe 0:46, Tischwurf, Naht bei 971 s, Tür, Ufer, Garten, Schluss). NICHT in Bewegung gesehen, Ton nicht gehört.
- Die Teilstücke lagen nur im Arbeitsordner des alten Chats. Neu zusammensetzen: Szenenstücke aus den Vast-Branches holen (`git fetch origin +BRANCH:refs/tmp/BRANCH`, `git show refs/tmp/BRANCH:szene.NN.mp4`),
  mit `ffmpeg -f concat -c copy` verbinden, Ton mit `-ss START -t DAUER -i love.mp3 -c:v copy -c:a aac`. Nie zwei Holvorgänge gleichzeitig über `FETCH_HEAD` laufen lassen (ist diese Nacht schiefgegangen).
- Lehre Vast: ein 4K-Stück über 100 MB lässt ALLE folgenden Pushes des Laufs scheitern (Commits bauen aufeinander auf) → bei bildreichen Szenen 20 Teile wählen.
- Unsicher, soll der Nutzer in Bewegung beurteilen: wirkt das Tischumwerfen jetzt „ruckartig echt“ (Münzschwarm leuchtet hell); k13: Gefangener tritt 2,8 s später ein;
  Schluss: die sechs anderen stehen als dichte Gruppe; Weg hinter dem Gartentor wirkt wie ein heller Keil; bei 1746,5 s stehen die Lupen kurz geisterhaft über dem Uferbild;
  Lupe 0:45: Gitter, Posten und hängender Ornat sind Annahmen (Unterzeile „in Roman custody“).
- Bootsmast am Ufer: Rah liegt jetzt im Boot (stand quer am Mast und wirkte wie ein Kreuz).
- Für eine spätere Musikfassung: Musik-Plan/Skript wie in `CLAUDE.md`; gewünschte Pegel des Nutzers: Musikblock 1 −2,5 dB, Block bei 5:23 −2 dB; der Schluss ist 35,7 s länger (Musik dort neu anlegen).
