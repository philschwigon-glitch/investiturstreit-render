# Quellen für den Abgleich mit 1914

Abgerufen am 5. Dezember 2026 von Wikimedia Commons. Alle drei Dateien sind dort als gemeinfrei ausgewiesen.

| Datei | Herkunft | Wofür brauchbar |
| --- | --- | --- |
| `Lageplan 1914 amtlich (Bogicevic 1954).jpg` | Commons „1914 Sarajevo assassination map.jpg“ (hier 3840 px, Original 4999 px). „Službeno rekonstruisana situacija prilikom prvog i drugog atentata 28 VI 1914“, Drž. arhiv NR BiH, Sarajevo, IV-15-2; Scan aus V. Bogićević, Sarajevski atentat, 1954. | Maßstäblicher Plan der Uferstraße zwischen Ćumurija- und Lateinerbrücke mit eingezeichneten Standorten, Maßen (Fahrbahn 11,25 m, Mast 33,50 m vor der Brücke), Blockkanten und dem Geschäft Schiller. |
| `Baedeker Sarajevo 1905 (1280px).jpg` | Commons „Sarajevo 1905.jpg“ (Original nur 1170 px), aus Baedeker, Austria-Hungary, 1905, Maßstab 1:23 500. | Nur für Blöcke, Brücken und Straßennamen. Für eine Prüfung einzelner Gebäude zu grob. |
| `Walnys Plan von Sarajevo 1912 (3840px).jpg` | Commons, „Walnys Plan von Sarajevo“, Neuauflage 1912, Maßstab 1:10 000 (hier 3840 px, Original 12 234 px). | Bebaute Flächen (rot) im Jahr 1912, rund 2 m je Pixel. Grundlage für `data/gebaeude-1912.txt` (Verfahren: `ausgabe/code/abgleich_walny.py`, eingepasst über vier Brücken, Restfehler 0,5 bis 2,8 m). Trägt Blöcke, keine einzelnen Häuser. |

Nur angesehen, nicht gespeichert (urheberrechtlich geschützt): Karte des National WWI Museum auf theworldwar.org, Seite „June 28, 1914“.

## Was der amtliche Plan zu den Standorten sagt

- Eingezeichnet: Čabrinović (am Mast, Flussseite), Čubrilović, Popović, Ilić, Princip beim Bombenwurf und beim Schuss, der Wagen beim Halt.
- Nur als Anmerkung: Mehmedbašić „links von der Kanzlei des Anwalts Dimović bei der Österreichisch-ungarischen Bank“, Grabež „zwischen Rathaus und Kaiserbrücke“.
- Umgerechnete Werte: `ausgabe/abgleich-1914/standorte-laut-plan.txt`, Verfahren: `ausgabe/code/abgleich_1914.py`.

## Bild und Küstenlinien (Cold Open, Aufnahme F5)

- `Postkarte Appel-Quai 28-06-1914 (Commons).jpg`: Wikimedia Commons, „Franz Ferdinand & Sophie in Sarajevo Streets.jpg“, Postkarte von 1914, Fotograf unbekannt, gemeinfrei. Die Karte trägt den Aufdruck „Letzte Aufnahme des Thronfolgerpaares einige Sekunden vor dem Attentate. 28./VI. 1914.“; sie zeigt also die Rückfahrt, nicht 10:00 Uhr. Im Video steht sie nur als Ortsbild („APPEL QUAY · 28 JUNE 1914“), der Aufdruck ist abgeschnitten, damit nichts vorweggenommen wird. Auflösung nur 997×652 px.
- `data/europa-kueste.txt`: Küstenlinien aus GSHHG (Wessel & Smith, LGPL), über das Python-Paket basemap ausgelesen. Im Bild steht „Coastlines: GSHHG“; gehört auch in die Videobeschreibung. Grenzen von 1914 sind nicht enthalten: Städte und „AUSTRIA-HUNGARY“ sind nur als Schrift gesetzt.

## Noch offen

- Stadtplan 1913 im GeoPortOst (BV042770243) für die Prüfung einzelner Gebäude: Die Seite verlangt einen Bot-Schutz-Nachweis (Anubis); das wurde bewusst nicht umgangen. Bitte von Hand herunterladen und in `quellen/` legen.
- Walnys Plan in voller Auflösung (12 234 px): Commons liefert das Original hier nicht aus (Abrufgrenze). Ebenfalls von Hand herunterladen.
- Gordon Martel (OUPblog) als zweite Beschreibung der Standorte.
