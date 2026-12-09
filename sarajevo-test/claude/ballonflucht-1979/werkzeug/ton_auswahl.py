"""Tonauswahl fuer den Nutzer: baut ausgabe/vertont/ton-auswahl.html und ton-plan.md (Musik je Abschnitt, Geraeusche je Stelle).

Aufruf:
  python3 werkzeug/ton_auswahl.py bau [PROBENORDNER]      Seite und Plan schreiben. Liegen in PROBENORDNER Dateien
                                                          <Kennung>.mp3 (allein) und <Kennung>-film.mp3 (mit Sprecher),
                                                          werden sie als data:-URL eingebettet; sonst nur Titel und Suchlink.
  python3 werkzeug/ton_auswahl.py proben ROH PROBENORDNER aus ROH/<Kennung>.mp3 (Hoerprobe von preview_sound_effect) die
                                                          zwei Fassungen fuer die Seite rechnen (hoechstens 8 s, mono).
Geraeusche: Epidemic-Sound-Bibliothek ueber Higgsfield (search_sound_effects / preview_sound_effect; download_sound_effect erst
fuer die gewaehlten Toene, je Ton und Video ein eigener Download). Musik: Envato Elements (nur Suche; Lizenz und Download macht
der Nutzer). Zeiten: ta = Sekunden der Aufnahme; Videozeit = ta + Bildpausen davor (code/schnitt.py).
"""
import base64, html, os, re, subprocess, sys, urllib.parse

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "code"))
import schnitt as SN

OUT = os.path.join(ROOT, "ausgabe", "vertont")
VOICE = os.path.join(ROOT, "audio", "Ballonflucht komplett.mp3")
ES = "epidemic_sound:"


def vz(ta, pause=False):
    """Aufnahmezeit -> Videozeit im Gesamtvideo. pause=True: Zeit am ENDE der Pause, die bei ta beginnt."""
    return ta + sum(d for p, d, _ in SN.PAUSEN if p < ta or (pause and p == ta))


def mmss(s):
    return "%d:%02d" % (int(s) // 60, int(s) % 60)


def wo(ta):
    return "%s (ta %s)" % (mmss(vz(ta)), ("%.1f" % ta).replace(".", ","))


# ------------------------------------------------------------------ Musik (Envato Elements) ------------------------------------------
# Abschnitt: Kennung, Name, ta0, ta1, Szenen, Vorgabe, [(Buchstabe, Titel, Autor, Envato-Kuerzel, Tempo/Stimmung laut Suchfilter, Laenge laut Suchfilter, Warum)]
MUSIK = [
    ("M1", "Kalter Einstieg", 0.0, 68.2, "c00", "Nacht, Lichtung, acht Menschen. Leise Spannung, kein Schlagwerk; setzt mit dem ersten Bild ein, bleibt unter dem Sprecher.", [
        ("A", "Dark Tension", "AlexGrohl", "dark-tension-MVPVJQS", "langsam (60–90 BPM)", "mind. 2 min", "Schlichte dunkle Fläche – trägt die Nacht, ohne dem Sprecher etwas vorwegzunehmen."),
        ("B", "Darkness Tension Pulse", "ReformeSound", "darkness-tension-pulse-RQAAUZU", "langsam (60–90 BPM)", "mind. 2 min", "Mit Puls: gibt dem Einstieg einen ruhigen Herzschlag bis zu „they light the burner anyway“."),
        ("C", "Atmosphere Background Documentary", "HybridWave", "atmosphere-background-documentary-99HHW8E", "langsam (60–90 BPM)", "mind. 3 min", "Neutraler Dokumentar-Hintergrund; die unauffälligste Wahl."),
        ("D", "Dark Documentary Underscore", "Orchestralis", "dark-documentary-underscore-6TU8R9X", "nicht angegeben", "nicht angegeben", "Gleicher Titel wie Probe 1B beim Sarajevo-Video – hält den Klang des Kanals zusammen.")]),
    ("M2", "Geschichte der Teilung", 68.2, 276.4, "c01", "1945 bis Mauerbau auf der Karte. Nüchtern, gleichmäßig, Uhrwerk; darf drei Minuten laufen, ohne aufzufallen.", [
        ("A", "The Clock is Ticking", "SCOREWIZARDS", "the-clock-is-ticking-PRK4DLY", "mittel (90–110 BPM)", "mind. 2:30 min", "Tickendes Uhrwerk – passt zu Jahreszahlen und Säulen, die im Takt erscheinen."),
        ("B", "Documentary History", "Stereo_Color", "documentary-history-FV9FS63", "mittel (90–110 BPM)", "mind. 2 min", "Dem Titel nach genau für Geschichtsteile gebaut; sachlich."),
        ("C", "Investigation", "cleanmindsounds", "investigation-W7E4LZ6", "nicht angegeben", "mind. 2 min", "Suchend, leicht gespannt – hält die Frage „warum gehen so viele?“ offen."),
        ("D", "A Documentary", "StepanBel", "a-documentary-TFME3Y4", "mittel (90–110 BPM)", "mind. 2 min", "Ruhiger Erzählton als Gegenstück zum dunklen Einstieg.")]),
    ("M3", "Grenze und Alltag unter Beobachtung", 276.4, 445.9, "c04, c05", "Grenzanlage im Querschnitt, dann die Stadt mit den roten Fenstern. Beklemmend, leise, kalt; um den Schuss (5:32) herum Pause in der Musik.", [
        ("A", "Cold War Spy Ambience", "SCOREWIZARDS", "cold-war-spy-ambience-G9LGTA6", "nicht angegeben", "mind. 2 min", "Dem Titel nach die Zeit und das Thema; Fläche statt Melodie."),
        ("B", "Ambient Tension Underscore", "SCOREWIZARDS", "ambient-tension-underscore-TFGBNVH", "nicht angegeben", "mind. 2 min", "Reine Unterlage – lässt den Geräuschen der Anlage (Alarm, Schuss) Platz."),
        ("C", "Mysterious Dark Ambient", "AudioZen", "mysterious-dark-ambient-QMMF56K", "langsam (60–90 BPM)", "mind. 2 min", "Dunkler und kälter; gut für „you never know“."),
        ("D", "Light Suspense Ambient Documentary", "Orchestralis", "light-suspense-ambient-documentary-DKASPRQ", "nicht angegeben (Stimmung: dunkel)", "mind. 2:30 min", "Die leichteste der vier – wenn der Alltagsteil nicht zu schwer werden soll.")]),
    ("M4", "Planung, Nähen, Versuche", 445.9, 862.2, "c06–c10", "Pößneck, die zwei Familien, Rechnung, Stoffkauf, erster und zweiter Ballon, Streit. Konzentriert, tickend, heimlich – sieben Minuten, also am besten zwei Stücke im Wechsel oder eines mit Pausen.", [
        ("A", "Tension Investigation", "Sawtooz", "tension-investigation-ZL7MCGV", "mittel (90–110 BPM)", "mind. 2:30 min", "Gleicher Titel wie Probe 2A beim Sarajevo-Video; treibt, ohne laut zu werden."),
        ("B", "Suspense Atmosphere", "PeacockMusic", "suspense-atmosphere-27JE9VW", "mittel (90–110 BPM)", "mind. 2:30 min", "Tickender Puls für Rechnen, Einkaufen, nächtliches Nähen."),
        ("C", "Calm Documentary", "iCENTURY", "calm-documentary-EQM2NUL", "nicht angegeben", "mind. 2:30 min", "Ruhiger Gegenpol für die Wohnzimmerszenen (Vorstellen der Familien)."),
        ("D", "Investigation Enigma", "Sawtooz", "investigation-enigma-XB5Y4SF", "nicht angegeben", "mind. 2 min", "Rätselnd – für „how hard can it be?“ und die Fehlersuche am Brenner.")]),
    ("M5", "Rückschläge und Fahndung", 862.2, 1260.6, "c11–c15", "Flug vom 4. Juli, im Grenzstreifen, Ballonfund, drei Spuren, dritter Ballon. Druck von außen, der langsam zunimmt.", [
        ("A", "Crime Investigation Underscore", "SCOREWIZARDS", "crime-investigation-underscore-78MPYPG", "nicht angegeben (Stimmung: dunkel)", "mind. 2:30 min", "Ermittler-Ton für die Stasi-Teile, bleibt Unterlage."),
        ("B", "Suspenseful Investigation", "lucafrancini", "suspenseful-investigation-5TWSGAJ", "nicht angegeben (Stimmung: dunkel)", "mind. 2:30 min", "Gespannter; gut für den Rückweg durch den Grenzstreifen."),
        ("C", "Dystopian Investigative Pulsing Drone", "Orchestralis", "dystopian-investigative-pulsing-drone-UNG9LSP", "nicht angegeben (Stimmung: dunkel)", "mind. 2:30 min", "Pulsierende Fläche – die Schlinge, die sich um Pößneck zuzieht."),
        ("D", "Dark Investigation Documentary", "Sawtooz", "dark-investigation-documentary-WRRGNEW", "nicht angegeben", "mind. 2 min", "Dunkle Variante desselben Autors wie M4A/M4D – gleicher Klang, mehr Gewicht.")]),
    ("M6", "Die Fluchtnacht und der Flug", 1260.6, 1437.5, "c16, c17", "Abfahrt, Start, Brand, 28 Minuten Flug, Scheinwerfer, Gas aus. Lange Bögen, die sich steigern; beim Sturz (Bildpause 9 s) bricht die Musik ab.", [
        ("A", "Tension Countdown", "cleanmindsounds", "tension-countdown-CXTCWWA", "nicht angegeben (Stimmung: dramatisch)", "mind. 2:30 min", "Zählt hoch – passt zur Flugzeit-Uhr im Bild; Höhepunkt auf „the gas runs out“ legen."),
        ("B", "Suspense Atmosphere", "ArchitectSound", "suspense-atmosphere-2QFCK79", "langsam (60–90 BPM)", "mind. 3 min", "Langer ruhiger Bogen, lässt Brenner und Wind hörbar."),
        ("C", "The Drone", "boomopera", "the-drone-GW7EFMS", "langsam (60–90 BPM)", "mind. 3 min", "Nur ein tiefer Dauerton – die sparsamste Lösung; Spannung kommt dann aus Bild und Geräusch."),
        ("D", "Suspense", "-juqboxmusic-", "suspense-5Q89S5J", "nicht angegeben (Stimmung: dramatisch)", "mind. 2:30 min", "Deutlicher gebaut, mit Steigerung – wenn die Nacht mehr Zug haben soll.")]),
    ("M7", "Landung und Ankunft", 1437.5, 1569.0, "c18", "Welche Seite? Felder, Typenschild, Polizeiwagen. Bis „of course, where else?“ fast nichts; in der Bildpause danach (4,5 s) setzt die Lösung ein: warm, zurückhaltend.", [
        ("A", "Emotional Documentary Piano and Strings", "musicdream", "emotional-documentary-piano-and-strings-Z2NUJH5", "langsam (60–90 BPM)", "mind. 2 min", "Klavier und Streicher, dokumentarisch – Erleichterung ohne Jubel."),
        ("B", "Chamber Strings Peaceful Documentary Background", "PaBlikMM", "chamber-strings-peaceful-documentary-background-UBQ9JF5", "nicht angegeben", "mind. 2 min", "Kleine Besetzung, friedlich; die zurückhaltendste Wahl."),
        ("C", "Soft & Warm Ambient Strings", "TheStoryShop", "soft-warm-ambient-strings-2Y6ST5P", "nicht angegeben", "mind. 2 min", "Warme Fläche ohne Melodie – stört die Zahlen „18 km, 28 minutes“ nicht."),
        ("D", "Hopefulness", "IvanLuzan", "hopefulness-UKTXEAS", "langsam (60–90 BPM)", "mind. 2 min", "Etwas heller; nur wenn die Ankunft deutlich aufgehen soll.")]),
    ("M8", "Folgen, Opfer, Schluss", 1569.0, 1687.6, "c19 (+ Abspann 18 s)", "Verhaftungen, neue Regeln, die Toten, 1989, Schlusswort. Würdig, ruhig; in der Stille nach „the oldest is 81“ schweigt auch die Musik. Klingt im Abspann aus.", [
        ("A", "Memorial", "KirillLuzin", "memorial-TGBV68Q", "nicht angegeben (Stimmung: traurig)", "mind. 2 min", "Dem Titel nach ein Gedenkstück – für die Lichter der Toten."),
        ("B", "Reflective", "melodrama", "reflective-T3WB9MU", "nicht angegeben (Stimmung: traurig)", "mind. 2 min", "Nachdenklich statt traurig; trägt auch 1989 und das Schlusswort."),
        ("C", "Exit Piano And Cello", "-MARiAN-", "exit-piano-and-cello-LY2YA95", "nicht angegeben (Stimmung: traurig)", "mind. 2 min", "Klavier und Cello, schlicht – guter Ausklang für den Abspann."),
        ("D", "Intimate Documentary Piano", "Orchestralis", "intimate-documentary-piano-PZ4M3XW", "langsam (60–90 BPM)", "mind. 3 min", "Gleicher Titel wie Probe 1A beim Sarajevo-Video; nur Klavier, sehr still.")]),
]

# ------------------------------------------------------------------ Geraeusche (Epidemic Sound ueber Higgsfield) ---------------------
# Stelle: Nr, Art (Name der Kategorie wie in sfx.py), Ueberschrift, Szenen, ta der Hoerprobe, [(ta, was man sieht)], Hinweis,
#         [(Buchstabe, Titel im Katalog, Kennung ohne Vorsatz, Laenge im Katalog in s, Anmerkung)]
G = [
    (1, "move", "Kamerafahrt / Zoom / Kartenwechsel", "alle", 38.3,
     [(38.3, "Aufziehen vom Ballon zur Grenze und auf Deutschland"), (60.45, "Schnitt auf die Karte"), (276.4, "die Karte kippt auf die Seite"),
      (445.9, "Zoom nach Pößneck"), (626.4, "Übersicht Pößneck–Gera"), (736.2, "Karte bis Leipzig"), (1297.8, "Karte: Grenze 10 km südlich"), (1550.45, "die Karte zieht zurück")],
     "Wiederkehrend, sehr leise; nur bei deutlichen Fahrten und Kartenwechseln, nie bei weichen Überblendungen in Nahszenen. Mindestabstand wie bei Sarajevo (3 s).",
     [("A", "Swooshes, Whoosh, Airy, Clean, Short, Light, Crisp", "89724499-5922-4782-883c-918c941346fb", 3, "vermutlich die Aufnahme „Whoosh, Airy, Clean, Crisp“ (Wahl 1C bei Sarajevo)"),
      ("B", "Designed, Whoosh, Soft Airy", "073cf199-3d1b-4a67-9128-a5abd13870ff", 1, "kürzer und weicher"),
      ("C", "Swooshes, Whoosh, Organic, Wind, Soft, Short", "808aa0f8-ba58-4c89-8cf3-edb2ab33adba", 5, "klingt nach Wind statt nach Effekt – passt zum Ballon"),
      ("D", "Swooshes, Whoosh, Soft, Clean", "f8576ec3-e1ec-4d36-992e-06f8e5574837", 3, "")]),
    (2, "draw", "Linie wird gezogen (Grenze, Strecke, Suchring)", "c00, c01, c06, c08, c14, c16, c18", 31.5,
     [(31.5, "die Grenzlinie erscheint"), (245.2, "rote Linie läuft um das ganze Land"), (459.6, "35 km bis zur Grenze"), (608.3, "Stoffbahnen legen sich aus"),
      (1074.0, "Suchring um Pößneck (gestrichelt)"), (1083.9, "Linie vom Landeplatz nach Leipzig"), (1559.6, "18 km Flugstrecke")],
     "Wiederkehrend. Die rote Grenze selbst könnte auch still bleiben (sie soll bedrohlich wirken, nicht gezeichnet).",
     [("A", "Crayon, Draw Straight Line On Paper 02", "36b4db51-5524-4975-963d-1292ab7b072a", 0, "gleiche Reihe wie „Crayon, Draw Straight Line“ (Wahl 3C bei Sarajevo)"),
      ("B", "Objects, Writing, Pencil, Draw Line On Paper 01", "7a75902c-eabf-4154-80b6-7d8146e2be4c", 4, "länger, für Strecken über die ganze Karte"),
      ("C", "Chalk, Draw Line On Blackboard 05", "98b2ec5e-7c4f-4541-aefe-b354a8e87484", 0, "Kreide – passt zum Kreidestrich der gezeichneten Bilder"),
      ("D", "Objects, Writing, Pencil On Paper, Stroke", "839c9b27-b431-4ee3-aa2a-7d4abb310d4b", 1, "ein einzelner kurzer Strich")]),
    (3, "dot", "Aufleuchten / Einblendung (Figur, Fenster, Punkt, Zahl, Zeitstrahl)", "alle", 7.9,
     [(7.9, "die Väter leuchten auf, dann Mütter, Kinder, der Jüngste"), (80.4, "die Zonen erscheinen einzeln"), (168.3, "Säulen je Jahr"),
      (384.7, "rote Fenster der Zuträger"), (476.0, "die Familien werden vorgestellt"), (1183.9, "jeder Punkt ein Stoffkauf")],
     "Wiederkehrend, sehr leise (bei Sarajevo 5 dB leiser als in der Hörprobe). Die Lichter der Toten (27:00) bleiben ohne Ton.",
     [("A", "User Interface, Click, Button, Short, Soft, Low, Chord, One Hit", "fd14f31c-df87-48f5-8a33-579df5abd66a", 2, "weicher tiefer Ton statt Klick"),
      ("B", "User Interface, Click, Pops, Glass, UI, Pops", "9da883ac-6b03-4df0-b8e6-cd85c7c926a5", 0, "wie Probe 2B bei Sarajevo"),
      ("C", "User Interface, Click, UI Buttons, Confirm, Dull", "46216b97-17a4-48ec-a7ec-999132ef096a", 0, "dumpf, unauffällig"),
      ("D", "Mechanical, Switch, Lamp, On, Off 01", "e1a8159b-c679-48f9-a24e-00c390560b88", 2, "echter Lampenschalter – für Fenster, die angehen")]),
    (4, "thud", "Dumpfer Akzent", "c00, c01, c06, c07, c10, c11, c14, c18", 52.5,
     [(52.5, "„their lives are over“"), (213.2, "„the uprising is crushed“"), (526.2, "„it's over“"), (553.2, "„it's suicide“"), (818.1, "„he says no“"),
      (918.6, "„180 meters short“"), (1146.3, "„ends at his front door“"), (1526.4, "„if it's the wrong car it's over“")],
     "Wiederkehrend, höchstens acht- bis zehnmal im Film; nie zusammen mit einem echten Geräusch.",
     [("A", "Designed, Boom, Cinematic, Impact, Big, Deep Rumble, Muffled, Short", "21d177ec-e980-4391-83c6-b78aed588c0c", 4, "vermutlich „Deep Rumble, Muffled, Short“ (Wahl 5B bei Sarajevo)"),
      ("B", "Designed, Boom, Low Hit", "6d82b75c-2d2f-40b3-9e1b-4d822c1173d5", 3, ""),
      ("C", "Designed, Boom, Impact, Dark, Cinematic, Ultra Low, Short", "afe4a829-7846-471e-9774-b5f9f481e4e4", 5, "fast nur Tiefe"),
      ("D", "Designed, Boom, Cinematic Hit, Low Boom", "240e5b47-f13f-49e8-a66a-75720e0a2428", 3, "wie Probe 5C bei Sarajevo")]),
    (5, "wald", "Nachtwald (Grundgeräusch der Lichtung)", "c00, c09, c10, c11, c16, c18, c19", 1.8,
     [(0.0, "Lichtung im Cold Open (bis 0:29 und 0:50–1:00)"), (663.3, "erster Versuch auf der Lichtung"), (765.6, "zweiter Ballon im Wald"),
      (901.4, "Landung im Wald am 4. Juli"), (1271.0, "Ankunft auf der Lichtung, Lauschen"), (1437.5, "nach dem Absturz"), (1687.6, "Schlussbild (Abspann)")],
     "Dauerton unter allen Waldszenen, sehr leise; verschwindet, sobald der Brenner läuft. Mitte September bei kühler Nacht zirpt wenig – B und C sind die stilleren.",
     [("A", "Ambience, Insect, Forest, Crickets, Wind, Night 01", "527ee829-657a-42de-9a7c-ae338cf2ae1f", 120, "Grillen und Wind"),
      ("B", "Ambience, Alpine, Mountain Valley, Forest Edge, Still Air, Crickets, Night", "fac41b61-815f-491f-a051-95f59125905a", 240, "Waldrand, stehende Luft"),
      ("C", "Ambience, Forest, Quiet, Wet, Tawny Owl, Contact Call", "e77e2c3e-3ff6-426c-ad1a-823df4ee47ff", 152, "stiller Wald mit Waldkauz"),
      ("D", "Ambience, Alpine, Calm, Light Wind, Crickets, Quiet Night", "3e11104f-967f-49dd-9050-047389125ec3", 159, "")]),
    (6, "brenner", "Brenner zündet und brennt", "c00, c09, c10, c11, c16", 55.75,
     [(55.75, "„they light the burner anyway“"), (669.0, "erster Versuch: Brenner an, die Hülle bleibt liegen"), (777.1, "der zweite Ballon steht, der Brenner ist zu schwach"),
      (873.2, "Start am 4. Juli"), (1283.0, "„the burner roars“"), (1334.8, "Abheben")],
     "Das wichtigste Geräusch des Films. Beim schwachen Brenner (11:09, 12:57) leiser und dünner, ab der umgedrehten Flasche kräftig.",
     [("A", "Fire, Gas, Hot, Air, Balloon, Burner, Flame, Rumble, Various", "5a3b8ebf-7483-4a60-9dd1-0b733dc6b3a7", 23, "echter Heißluftballon-Brenner"),
      ("B", "Fire, Gas, Burner, Short Bursts Followed By Constant, Movement", "daca4091-79e1-4fc6-8293-81ad14429a94", 47, "erst Stöße, dann Dauerbrand"),
      ("C", "Fire, Gas, Flamer, Fire, Burst, Ignition, Heat, Propane, Burn 04", "1b8175c0-5340-4d5f-bb30-781e8c85b880", 8, "Propan mit hörbarem Zünden"),
      ("D", "Fire, Gas, Gas Burner, Large, Hum", "83551f31-9ab6-4173-ada2-75d1e2412daa", 25, "ruhiges Brummen als Dauerton unter dem Sprecher")]),
    (7, "stoss", "Stichflamme / Brennerstoß", "c10, c16, c17", 853.4,
     [(853.4, "„a roaring jet of fire“ – Flasche auf dem Kopf"), (1334.8, "„they turn the burner back up“"), (1407.2, "die Flamme wird neu entzündet (zweimal)")],
     "Einzelne kurze Stöße. Die Stichflamme bei 14:15 überstrahlt im Bild noch (bekannte Schwäche) – der Ton sollte nicht zusätzlich knallen.",
     [("A", "Fire, Burst, Gas Flare 02", "77ae8397-bdc3-478c-ba68-0bc4949e5ca1", 4, ""),
      ("B", "Fire, Burst, Subby, Gas Flare, Gas Ignite", "5f6d7a64-66ca-447c-8f2c-74949a51b2f0", 3, "mit tiefem Anteil"),
      ("C", "Fire, Burst, Gas Leak, Medium Burst 01", "e905bcdd-5839-4d1b-a4ae-56d1bc3dc777", 3, "mehr Zischen als Flamme"),
      ("D", "Fire, Gas, Flamer, Fire, Burst, Ignition, Heat, Propane, Burn 02", "34eff632-fa1a-477b-9c56-441e728d9c2f", 11, "länger, aus derselben Reihe wie 6C")]),
    (8, "stoff", "Hülle wird ausgelegt / Stoff raschelt", "c09, c10, c15, c16", 666.9,
     [(666.9, "„they spread the fabric out“"), (768.4, "der zweite Ballon richtet sich auf"), (1253.8, "das Paket wird verladen"), (1281.0, "„they spread out the balloon“"), (1285.0, "„the shell rises“")],
     "Leise, nur in den Nahszenen auf der Lichtung.",
     [("A", "Equipment, Sport, Paragliding Gear, Wing, Unfold, Long, Steady, Movement, Rustle 01", "a108b4d7-5253-4725-9db4-00df6738565b", 58, "Gleitschirmtuch – dem Ballonstoff am nächsten"),
      ("B", "Equipment, Recreational, Tarpaulin, Large Sheet, Folded, Movements 01", "d1a911d6-dad9-4959-85d9-4bc635c78c46", 4, "kurz, schwere Plane"),
      ("C", "Cloth, Flap, Rustling, Tent, Performance", "9f411619-d449-40a2-80c9-d43dc0df9d8c", 182, "Zeltstoff, der sich bewegt"),
      ("D", "Equipment, Sport, Paragliding Gear, Wing, Unfold, From Inner Bag, Movement, Shake, Handle", "85e1ba5f-bb6e-4b23-ac4f-7403cdca5aa3", 78, "Auspacken und Ausschütteln")]),
    (9, "naeh1", "Nähmaschine mit Fußpedal (erster Ballon)", "c09", 641.9,
     [(641.9, "„Günter sews on a 40-year-old sewing machine with a foot pedal“"), (649.3, "„strip after strip“")],
     "Unregelmäßig, mechanisch; läuft leise weiter, solange die Dachkammer im Bild ist.",
     [("A", "Machines, Antique, Sewing Machine, Vintage, Hand Crank, Operating 01", "4bd0089b-7036-474e-a33a-d64bc70d1bf0", 7, "Handkurbel statt Pedal, aber gleicher Klang der Mechanik"),
      ("B", "Machines, Antique, Sewing Machine, Start, Running, Stop, Slow 01", "03db10db-1ae3-4410-a972-febe216d17c3", 54, "langsam, mit An- und Auslaufen"),
      ("C", "Machines, Antique, Sewing Machine, Start, Running, Stop, Medium 02", "c79cc971-b542-46f6-b266-3ca527a1b422", 39, "mittleres Tempo"),
      ("D", "Machines, Antique, Sewing Machine, Start, Stop, Adjust, Various 01", "84a434a8-9f84-404e-81c9-43755517beeb", 53, "mit Handgriffen dazwischen")]),
    (10, "naeh2", "Nähmaschine mit Motor (zweiter und dritter Ballon)", "c10, c14, c15", 760.4,
     [(760.4, "„this time with an electric motor on the machine“"), (1071.0, "Günter näht, während die Stasi sucht"), (1196.8, "„at the sewing machine day and night“"), (1248.7, "die letzten Bahnen, letzter Stich um 22 Uhr")],
     "Schneller und gleichmäßiger als Nr. 9 – der Unterschied soll hörbar sein.",
     [("A", "Machines, Appliance, Sewing Machine, Bagat Type 492 E, Speed 01", "70c6e157-bc9c-4e8b-9809-31185a160383", 10, "alte jugoslawische Maschine mit Motor"),
      ("B", "Machines, Appliance, Electric Sewing Machine, Setup, Run", "ec8e1455-81e1-4875-a279-e59313affec6", 93, ""),
      ("C", "Machines, Antique, Sewing Machine, Start, Running, Stop, Fast 01", "71d14e17-a883-44c3-b695-f182dc3f8e66", 38, "dieselbe alte Maschine wie 9B/9C, nur schnell – gleicher Charakter"),
      ("D", "Machines, Appliance, Pfaff Element 1090s Sewing Machine 01", "2659ccd7-eaa2-4852-9593-4e01e5ec53f6", 12, "neuere Maschine, klingt vermutlich zu modern")]),
    (11, "auto", "Wagen fährt (Zweitakter)", "c08, c09, c10, c11, c13, c16", 623.6,
     [(623.6, "Fahrt nach Gera"), (658.7, "mit dem Hänger 30 km nach Süden"), (686.8, "„they grab everything and race off“"), (765.6, "wieder in den Wald"),
      (864.8, "4. Juli: die Familie fährt allein"), (1004.0, "Heimfahrt"), (1261.1, "Abfahrt um Mitternacht, Moped dahinter")],
     "Wiederkehrend bei jeder Nahfahrt (nicht auf der Übersichtskarte). Welches Fabrikat die Familien fuhren, ist im Projekt nicht belegt – das Modell ist ein allgemeiner Wagen.",
     [("A", "Vehicles, Car, Automobilwerk Eisenach Wartburg 353 1966, Compact Car, Pass By, Medium", "98e5ba90-4fed-473a-b9cd-97a2c094762a", 39, "Wartburg 353, Vorbeifahrt"),
      ("B", "Vehicles, Car, VEB Sachsenring Trabant 601 1964, Subcompact Supermini Car, Driving, Speeding Up, Driving Steady, Slowing Down, Exhaust", "95973a22-f968-4702-9d56-c5c2b7d997b1", 116, "Trabant 601, von außen (Auspuff)"),
      ("C", "Vehicles, Car, VEB Sachsenring Trabant 601 1964, Subcompact Supermini Car, Driving, Slow Second Gear, Exhaust", "6b2ae776-948e-4126-8f41-6ae39d2cf3fd", 89, "Trabant langsam – für Waldweg und Nebenstraßen"),
      ("D", "Vehicles, Car, VEB Sachsenring Trabant 601 1964, Subcompact Supermini Car, Driving, Speeding Up, Driving Steady, Slowing Down, Engine", "d6219181-5ae5-4d0a-9d25-8a7bab0761cc", 116, "Trabant, am Motor aufgenommen")]),
    (12, "schritt", "Schritte im Gras / Schleichen", "c04, c07, c11, c12, c18", 907.0,
     [(281.5, "ein Mann geht den Weg durch die Anlage ab"), (545.0, "einer allein läuft zum Signalzaun"), (907.0, "„Peter creeps off to find out“"),
      (960.6, "Rückweg durch den Streifen"), (1447.7, "die zwei Männer gehen los"), (1565.4, "sie rennen zurück in den Wald")],
     "Nur wo eine Figur allein im Bild geht; in der Grenzszene (4:41) eher weglassen, dort trägt die Musik.",
     [("A", "Footsteps, Human, Forest Footsteps, Subtle, Sneaking", "5884f106-0cae-46a0-801f-ad82da93109d", 11, "Waldboden, schleichend"),
      ("B", "Footsteps, Human, Sneakers, Grass, Slow, Creep, Close", "daba4b32-dd24-4f25-9305-b8efb76abb0e", 32, "Gras, nah"),
      ("C", "Footsteps, Human, Sneakers, Grass, Slow, Creep, Distant", "9c27a627-78f2-4c18-9961-a02fa99aeeca", 32, "Gras, entfernt – unauffälliger"),
      ("D", "Footsteps, Human, Slippers, Grass, Scuff, Slow, Distant", "57f2a524-0612-458c-8822-9b2efef93093", 38, "schlurfend")]),
    (13, "wind", "Wind in der Höhe", "c05 (Abheben), c11, c17", 1342.6,
     [(445.5, "Bildpause „abheben“: die Kamera steigt steil über die Grenze"), (875.9, "Juli-Flug: 1.000, 2.000 m"), (1338.6, "„they climb 2,000 meters … minus 8 degrees“"), (1388.5, "die Scheinwerfer streichen über den Himmel")],
     "Dauerton unter dem ganzen Flug, zwischen den Brennerstößen hörbar; kalt, nicht heulend-gespenstisch.",
     [("A", "Wind, Designed, Cold Wind", "44307e3c-3c36-4bdc-aef7-b9d145f76bcc", 180, ""),
      ("B", "Wind, General, Howling, Salt Desert, Atacama, Chile", "b2678ae6-5dcf-4327-b3fa-5fd9faf1905d", 120, "echte Aufnahme, offene Weite"),
      ("C", "Wind, General, Hill, Village, Whistling, Howling, Light Foliage, Gusts, Cold, MS", "0d7e8ac8-cd06-441a-8175-22faa8eb03d0", 180, "mit Böen und etwas Laub"),
      ("D", "Ambience, Underground, Cave, Wind, Cold, Howling 01", "1aa88f1a-9e65-4a79-b75d-8a6415ddf755", 120, "hohl – könnte zu unheimlich sein")]),
    (14, "ofen", "Feuer im Ofen", "c09, c10, c14", 711.3,
     [(711.3, "„Peter burns what's left in his furnace“"), (821.5, "„both families destroy everything“"), (1136.4, "„he burns everything that's still in the house“")],
     "Dreimal dasselbe Geräusch – das Verbrennen ist ein wiederkehrendes Motiv.",
     [("A", "Fire, Burning, Wood Stove, Crackling", "8917723b-c304-49c4-a61a-bb333411d894", 117, ""),
      ("B", "Fire, Crackle, Firewood Burning In Stove", "8bc58edf-d652-48a1-91be-8e747d9ad69e", 29, ""),
      ("C", "Fire, Crackle, Fireplace, Stove, Flame, Burn, Sizzle, Low Rumble", "aa6732c3-0991-412a-82ac-bf9a022d8af0", 66, "mit tiefem Grollen"),
      ("D", "Fire, Misc, Krumville Wood Burning Stove", "d4e96871-0516-40cf-9a0c-d5950c752e53", 27, "gusseiserner Ofen")]),
    (15, "panzer", "Panzer am 17. Juni 1953", "c01", 210.5,
     [(210.5, "„the answer is Soviet tanks“")],
     "Einzelstelle, 3–4 s, dumpf und entfernt. Keine der Aufnahmen ist ein T-34 – sie stehen nur für „Kettenfahrzeug“.",
     [("A", "Vehicles, Military, Tank, BMP 1, 35, Exterior, Slow Movement, Stop, Tracks", "97954329-1538-45c9-926d-e08332add5e3", 54, "sowjetisches Kettenfahrzeug, langsam"),
      ("B", "Vehicles, Military, WW2, Tank, Matilda Mark II 1939, Drive, Medium Speed, External", "7eb3ec7d-bed8-48da-bcbe-2244c2c00c9d", 52, "Panzer der Kriegszeit"),
      ("C", "Vehicles, Military, Tank, MTLB, 06 Driving, Various Speeds, Exterior, Tracks 01", "19e5d6b2-d1a4-4a50-b8d2-8b14ea5b9f0a", 180, "")]),
    (16, "alarm", "Alarm am Signaldraht", "c04, c07", 302.2,
     [(302.2, "„an alarm goes off in the nearest watch tower“"), (548.1, "einer allein erreicht den Draht – „most of them are caught“")],
     "Kurz (2 s), entfernt, wie aus dem Turm. Wie der Alarm wirklich klang, ist im Projekt nicht belegt – Sinnbild.",
     [("A", "Alarms, Bell, Emergency, Small Ring", "cb42777f-7100-486b-af4b-93a47718cb8b", 24, "kleine Klingel"),
      ("B", "Alarms, Bell, Emergency, Ringing", "7ce93843-f061-4b69-b9e9-fff0b26ce88e", 30, "größere Alarmglocke"),
      ("C", "Bells, Doorbell, Classic, Electric, Ringing, Alarm, Extra Long", "9b55adff-92ea-4f59-8df7-123a4e77e139", 11, "elektrische Schelle"),
      ("D", "Alarms, Siren, Short Bursts, Hazard Zone", "9d2abbb6-f6a5-41c2-85d5-a07001a46435", 24, "Sirenenstöße – vermutlich zu modern")]),
    (17, "schuss", "Schuss an der Grenze", "c04", 332.5,
     [(332.5, "„the guards are allowed to shoot“ – der Posten schießt, der Mann fällt vom Zaun")],
     "Einzelstelle. Wie bei Sarajevo: ein Schuss mit Rückwurf und Nachhall (wird errechnet), danach 4 s kein weiteres Geräusch, Musik setzt aus.",
     [("A", "Guns, Rifle, Single Shot, Long Tail", "8c76bf2c-bc68-4015-a2e5-502d255d57d6", 2, "ein Schuss mit langem Ausklang"),
      ("B", "Guns, Automatic, AK-47, Shots, Singles", "00884f4d-f503-4059-b4bc-4183362a66cb", 5, "Einzelschüsse einer Kalaschnikow (nur der erste wird verwendet)"),
      ("C", "Guns, Rifle, Assault Rifle, Long Distance Rifle, Single Fire, Reverberant", "c6f53ce6-54c2-4ddb-b6ee-83d9d4d35ad8", 8, "aus der Ferne, hallend"),
      ("D", "Guns, Rifle, Rifle Gunshot, Single Shots", "025d2e18-4f1a-4c24-a77d-35e85d53716c", 3, "")]),
    (18, "riss", "Stoff reißt", "c09, c17", 1400.7,
     [(690.4, "die Hülle rutscht vom Hänger und reißt"), (1400.7, "„then the hole tears wider“")],
     "Zwei Stellen, gleiche Aufnahme.",
     [("A", "Cloth, Rip, Dress, Rip Fabric, Long", "df93e7c7-5ac3-494a-80c5-1c07fcd7f4f1", 3, ""),
      ("B", "Cloth, Rip, Shirt, Cotton, Thin, Long Section", "40a401db-b64f-4db8-a4df-a4c782089801", 2, "dünner Stoff"),
      ("C", "Cloth, Rip, Short And Long", "ef4e6d01-76aa-4313-8f9b-0f98faebb3ae", 23, "mehrere Risse zur Auswahl")]),
    (19, "amt", "Dienstzimmer der Staatssicherheit", "c13, c14", 1068.1,
     [(1028.0, "der Jäger meldet den Fund"), (1068.1, "„the Stasi throw everything at it“"), (1101.0, "800.000 Rezepte werden geprüft"), (1119.1, "die Fundstücke in der Zeitung")],
     "Leise Raumgeräusche im kühlen Dienstzimmer; EIN Geräusch für alle Schnitte dorthin.",
     [("A", "Communications, Typewriter, Old, Typewriter, Hermes, Typing 03", "0a427b93-1857-4cef-a41f-b4e91a255c2e", 9, "Schreibmaschine"),
      ("B", "Communications, Typewriter, Olympia, Typing Medium", "66c4f7d1-ed5a-41a1-8730-a59942b6335d", 42, "Schreibmaschine, länger"),
      ("C", "Objects, Office, Stamp, Press, Marking Document, Variations", "87fddb71-8128-45ce-bd48-2809b5486f1d", 9, "Stempel auf Akten – gut für die Rezepte"),
      ("D", "Communications, Telephone, Rotary Dial, RWT Tulipan, Ringing", "d35281b0-f05c-4f88-9ea2-6d284b32c27b", 24, "Wählscheibentelefon klingelt (polnisches Gerät)")]),
    (20, "motoraus", "Motor aus – Lauschen", "c16", 1273.2,
     [(1273.2, "„they switch off the engine“"), (1274.6, "„and they listen. For minutes.“"), (1277.5, "„did anyone follow them?“")],
     "Der Motor stirbt ab, dann nur noch Nachtwald (Nr. 5). Herzschlag als Alternative – eher sparsam, kann schnell nach Thriller klingen.",
     [("A", "Vehicles, Antique, Car, Exterior, Old, Start, Turn Off, Old Motor 01", "5454d591-b142-4d65-9d74-6a6bc6c195ce", 13, "alter Motor, verwendet wird nur das Abstellen"),
      ("B", "Vehicles, Car, Renault R4 GTL, Engine Turn Off, Exterior", "a449ae1d-ae24-41cb-9a51-7ccdff13bae9", 36, "Kleinwagen der Zeit (Viertakter), Abstellen"),
      ("C", "Human, Heartbeat, Cinematic, 54 BPM", "c805d6d8-b28b-4982-b407-c6233190e4de", 63, "ruhiger Herzschlag"),
      ("D", "Human, Heartbeat, Eerie Heartbeat, Muffled", "7bfb9248-a575-4c40-af00-72057b697340", 180, "dumpf, wie von innen")]),
    (21, "seil", "Halteseile", "c16", 1324.7,
     [(1306.6, "vier Seile halten den Ballon"), (1312.2, "drei Seile fallen, das vierte nicht"), (1324.7, "„the rope snaps and whips Frank across the face“")],
     "Knarren unter Spannung, dann ein kurzer Schlag. Kein Western-Peitschenknall: C und D nur, wenn sie trocken genug klingen.",
     [("A", "Rope, Creak, Stress, Tighten", "c2385bf2-9d6a-407a-8005-e9553c1621f1", 1, "kurzes Knarren"),
      ("B", "Rope, Creak, Long Rope Creak, Rope Tension, Rope Stretching 06", "753a6e24-7a79-442f-b44c-ecf7b7dcfe51", 29, "langes Knarren, solange der Ballon kippt"),
      ("C", "Weapons, Whip, Bull Whip, Short, Classic Whip Crack", "f454005c-ba70-4ce4-b9fd-2e1e15113fd5", 1, "für das reißende Seil"),
      ("D", "Weapons, Whip, Bull Whip, Crack, Close Distance, Simple Whoosh", "d09611e0-0547-4bf5-8f70-b0bf83f80952", 5, "mit Luftzug davor")]),
    (22, "brand", "Brand in der Hülle und Feuerlöscher", "c16", 1328.1,
     [(1320.4, "„the flame hits the fabric“"), (1322.6, "„the shell is on fire“"), (1328.1, "„they get the fire extinguisher onto the flames“"), (1330.6, "„the fire goes out“")],
     "Zwei Teile: Auflodern (A/B) und Löscher (C/D). Wer beides will, schreibt z. B. „22A + 22C“.",
     [("A", "Fire, Ignite, Fast Flame Up, Large Flame", "a552c02b-995b-457e-861b-de99ba18e208", 1, "Auflodern, kurz"),
      ("B", "Fire, Whoosh, Fire 02", "572cbcf4-aa1e-4841-97b7-a7c358201d77", 3, "Auflodern mit Fauchen"),
      ("C", "Air, Hiss, Steam, Mist, Smoke, Gas, Fire Extinguisher, Release, Fast, Close 01", "e4c8691f-0289-4648-9dec-73736e1c67fe", 26, "Feuerlöscher, nah"),
      ("D", "Air, Hiss, Steam, Mist, Smoke, Gas, Fire Extinguisher, Release, Fast, Medium 01", "40d5b675-5f93-4d66-b94a-8463c9c799ff", 26, "Feuerlöscher, mittlere Entfernung")]),
    (23, "licht", "Suchscheinwerfer gehen an", "c12, c17, c18", 1375.1,
     [(1375.1, "„searchlights switch on“"), (935.0, "Turmscheinwerfer im Grenzstreifen (Juli)"), (1456.5, "„soldiers along this border are looking for a balloon“")],
     "Schwerer Schalter, danach leises Summen; bei mehreren Scheinwerfern nacheinander zwei- bis dreimal.",
     [("A", "Mechanical, Switch, Designed, Big Metal Switch, Lever, Spotlight, Reverberant", "0287b3d1-94cd-4bf1-a8db-cecc45c899d8", 3, "nur der Schalter, mit Hall"),
      ("B", "Mechanical, Switch, Designed, Spotlight, Dramatic, Lever Pull, Switch On, Delay", "72d083cc-5576-44f5-818d-8df37e74f7e3", 4, "Hebel, kurze Pause, Licht"),
      ("C", "Mechanical, Switch, Designed, Spotlight, Dramatic, Switch On 01", "f882ab80-c5f3-4f1a-8c9c-8cae036f20d7", 11, ""),
      ("D", "Mechanical, Switch, Designed, Spotlight, Dramatic, Lever Pull, Electric Buzz", "4cfd04bb-4abf-4012-aed5-09d0275da3b2", 11, "mit elektrischem Summen danach")]),
    (24, "streichholz", "Streichholz", "c17", 1405.6,
     [(1405.6, "„they relight it with a match“"), (1407.2, "„it goes out, they light it again“")],
     "Winzig und nah – der stillste Moment des Flugs. Danach Nr. 7 (Flamme springt an).",
     [("A", "Fire, Ignite, Match, Strike Box, Light 02", "f9302958-1b15-480a-b209-e4af2bfe8c13", 1, ""),
      ("B", "Fire, Ignite, Match, Lighting, Strike Box", "be11e537-2b4a-492e-a493-c58828fbdc44", 1, ""),
      ("C", "Fire, Ignite, Match, Strike 02", "fd21514b-a0d3-48ac-aeae-ee6354df61d9", 2, "")]),
    (25, "sturz", "Der Sturz (Bildpause 9 s)", "c17", 1430.1,
     [(1413.1, "„the balloon is falling“"), (1430.1, "Bildpause „sturz“: drei Einstellungen, die Höhenanzeige fällt auf 0")],
     "Vorschlag: Musik bricht bei „the gas runs out“ ab. In der Pause nur Fahrtwind, der anschwillt (A/B), dazu schlagender Stoff (C/D); kein Herzschlag, kein Bass. Wer beides will: z. B. „25A + 25C“.",
     [("A", "Designed, Riser, Cold Wind", "75dfd3f1-e4e7-4b62-8895-c3ab0dbd6f03", 7, "anschwellender kalter Wind, fast so lang wie die Pause"),
      ("B", "Wind, Designed, Spooky Winds, Tonal, Build Up, Passing 01", "642fafef-e3a1-4886-b71e-e06d811771ba", 39, "Wind mit Tonanteil, baut sich auf"),
      ("C", "Cloth, Flap, Sail, Front Sail Waving Violently", "0b5b79f6-0a1d-4ad2-bcd5-ad08607a82b2", 4, "Segel schlägt heftig"),
      ("D", "Cloth, Flap, Flag, Flapping In Heavy Wind", "112eea04-b0fd-4411-bdb9-a4801c5b8614", 25, "Stoff flattert im Sturm")]),
    (26, "aufprall", "Aufprall in den Bäumen", "c11, c17", 1432.6,
     [(1432.6, "die Plattform setzt auf – „into the trees“"), (899.6, "Juli: „until the tree tops come up“")],
     "Äste brechen, dann dumpfer Aufschlag; kein Explosionsknall. Danach Nr. 27.",
     [("A", "Vegetation, Tree, Breaking, Falling Over, Caught In Branches Of Other Tree, Final Impact, Perspective 1", "c5a86b4a-2a4c-4342-ad38-c718b57ce296", 12, "Brechen, Hängenbleiben in Ästen, Aufschlag"),
      ("B", "Wood, Break, Tree Crack, Fall 05", "61568c71-2b50-4e8a-a96e-072194217fc1", 3, "kurzes Krachen"),
      ("C", "Fight, Bodyfall, Leaves, Ground, Bushes, Short Bodyfall 02", "8b5eb651-cbed-4c16-9da5-3452b154f790", 12, "Aufschlag in Laub und Gebüsch, ohne Holz"),
      ("D", "Wood, Break, Tree Crack, Fall 02", "e2b60c02-8ce0-422f-abd0-48b699b0da20", 10, "")]),
    (27, "strom", "Stille nach dem Aufprall, dann die Stromleitung", "c17", 1434.2,
     [(1433.9, "Bildpause „stille“ (1,6 s)"), (1434.5, "„300 meters from a high voltage power line“")],
     "Vorschlag: in der Pause gar nichts (nicht einmal Wald), dann blendet das Summen der Leitung ein und der Nachtwald kommt zurück.",
     [("A", "Electricity, Misc, High Voltage Hum", "a00da859-545a-40c0-b097-ca56033b3ef9", 180, ""),
      ("B", "Electricity, Misc, High Voltage Drone, Distant", "a6d6123b-e187-4d38-a9f4-d126215ffe3c", 179, "entfernt – passt zu „300 meters“"),
      ("C", "Electricity, Buzz & Hum, Power Tower 02", "65463ef0-a005-4c9a-b82f-4cac9ec87878", 138, "am Mast aufgenommen")]),
    (28, "polizei", "Der Wagen auf der Landstraße", "c18", 1520.9,
     [(1517.7, "„then on the road: headlights“"), (1529.3, "„it comes closer“"), (1538.8, "„this one is an Audi“ – sie laufen auf die Straße")],
     "Ein Viertakter, der näher kommt und hält – bewusst anders als der Zweitakter (Nr. 11). Die Aufnahmen stammen von heutigen Wagen.",
     [("A", "Vehicles, Car, Ext, Approach, Pass By, Medium Speed, Stop", "f48b7d22-685b-4d3d-a8f6-e9ae33a19e9a", 16, "kommt näher, hält"),
      ("B", "Vehicles, Car, Audi Q5, Approach, Stop, Gravel, Open Door", "25792327-2865-4b5c-933e-581a3e40e47b", 24, "hält auf Schotter, Tür geht auf (heutiger Audi)"),
      ("C", "Vehicles, Car, Kia, Arrives, Stops Slowly, Sand Road", "abfcb30e-a0c4-4c57-972a-26f735b560ac", 38, "rollt langsam aus"),
      ("D", "Vehicles, Generic By, Winter, Country Road, Car Drive By, Perspective 1 01", "59bdabd1-8423-436c-8bda-5939e592b58a", 20, "nur Annäherung auf der Landstraße")]),
    (29, "atem", "Ankunft (Bildpause 4,5 s)", "c18", 1550.0,
     [(1550.0, "Bildpause „ankunft“ nach „of course, where else?“: die zwei Männer sinken auf die Knie und umarmen sich")],
     "Vorschlag: kein Effekt, sondern Einsatz der Musik M7 auf dem ersten Bild der Pause. Wenn ein Geräusch, dann nur ein Ausatmen.",
     [("A", "Human, Breath, Male 05, Sigh, Exhale, Bored, Dissapointed, Relieved", "39283ad5-98b8-4bc8-b65b-59429c039a57", 7, "Ausatmen (verwendet würde der erleichterte Seufzer)"),
      ("B", "Human, Breath, Inhale, Exhale, Male, Deep, Slowing Down", "eae89e02-a3d7-4a63-aba4-2873c184eb01", 15, "tiefes Atmen, das ruhiger wird"),
      ("C", "Designed, Drone, Short, Synth Pad, Low, Feeling", "0abbc9e6-fe1c-456f-a921-b077f0433fec", 23, "ein warmer tiefer Ton als Brücke zur Musik")]),
    (30, "stille", "Stille nach den Toten (Bildpause 1,6 s)", "c19", 1636.85,
     [(1636.85, "Bildpause „opfer“ nach „the oldest is 81“"), (1687.6, "Abspann (18 s): ruhiges Schlussbild an der Lichtung")],
     "Vorschlag: echte Stille – Musik M8 für die Pause ganz herunter, kein Geräusch. Im Abspann klingt M8 aus, darunter der Nachtwald (Nr. 5), die letzten 2 s nur Wald.",
     [("A", "Designed, Drone, Low Subs", "c3b42f57-57e1-4c96-8ea1-094108e87513", 74, "kaum hörbarer tiefer Ton"),
      ("B", "Designed, Misc, Texture, Tonal, Sustained Bass", "6d68140c-ea8c-4f31-8b74-ecf61ea6180f", 15, "gehaltener Basston"),
      ("C", "Bells, Large, Large Church Bell, Church, One Hit, Small Village, Birds Chirping, Camino Frances", "7308e2f0-2dff-4df4-8c5f-53538c1f4214", 9, "ein einzelner Glockenschlag (mit Vögeln – vermutlich zu bildhaft)")]),
]

PAUSEN_TEXT = {
    "abheben": "Wind (Nr. 13) schwillt kurz an, dazu ein Whoosh (Nr. 1); Musik M3 endet hier, M4 beginnt erst mit „let's zoom in“.",
    "sturz": "Musik aus. Nur Fahrtwind und schlagender Stoff (Nr. 25), anschwellend bis zum Aufprall (Nr. 26) kurz nach der Pause.",
    "stille": "Nichts – völlige Stille nach dem Krachen. Danach Stromleitung (Nr. 27) und Nachtwald (Nr. 5).",
    "ankunft": "Ein Ausatmen (Nr. 29) oder nichts; die Musik M7 setzt auf dem ersten Bild der Pause ein.",
    "opfer": "Echte Stille (Nr. 30: kein Geräusch); Musik M8 für diese 1,6 s ganz herunter.",
    "abspann": "M8 klingt aus, darunter Nachtwald (Nr. 5); die letzten 2 s nur der Wald.",
}


# ------------------------------------------------------------------ Hoerproben rechnen (nur wenn Rohdateien vorliegen) ----------------
def _ff(*a):
    return subprocess.run(["ffmpeg", "-v", "error", "-y", *a], capture_output=True, text=True)


def _peak(path):
    r = subprocess.run(["ffmpeg", "-v", "info", "-i", path, "-af", "volumedetect", "-f", "null", "-"], capture_output=True, text=True)
    m = re.search(r"max_volume: (-?[\d.]+) dB", r.stderr)
    return float(m.group(1)) if m else 0.0


# Wunsch des Nutzers (9.12.): je Stelle genau drei Optionen wie beim letzten Video – die vierte entfaellt (Reihenfolge = Rang).
MUSIK = [(*m[:-1], m[-1][:3]) for m in MUSIK]
G = [(nr, art, name, szenen, ta0, stellen, hinweis, opts[:3]) for nr, art, name, szenen, ta0, stellen, hinweis, opts in G]

def proben(roh, ziel):
    """ROH/<Kennung>.mp3 -> ZIEL/<Kennung>.mp3 (allein: Stille am Anfang weg, hoechstens 8 s, Spitze -3 dB, mono 96 kbit/s)
    und ZIEL/<Kennung>-film.mp3 (Sprecher von ta-2 bis ta+6, Geraeusch ab ta mit Spitze -16 dB, mono 64 kbit/s)."""
    os.makedirs(ziel, exist_ok=True); tmp = os.path.join(ziel, "_tmp.wav"); n = 0
    for nr, art, name, szenen, ta0, stellen, hinweis, opts in G:
        for b, titel, kid, dauer, anm in opts:
            k = "%d%s" % (nr, b); src = os.path.join(roh, k + ".mp3")
            if not os.path.exists(src): continue
            _ff("-i", src, "-af", "silenceremove=start_periods=1:start_threshold=-45dB,atrim=0:8,afade=t=out:st=7.3:d=0.7", "-ac", "1", "-ar", "44100", tmp)
            g = -3.0 - _peak(tmp)
            _ff("-i", tmp, "-af", "volume=%.1fdB" % g, "-ac", "1", "-b:a", "96k", os.path.join(ziel, k + ".mp3"))
            pause = any(abs(p - ta0) < 0.01 for p, _, _ in SN.PAUSEN)        # in einer Bildpause schweigt der Sprecher: 2 s Stimme, dann nur das Geraeusch
            voice = "[0:a]atrim=0:%s,apad=whole_dur=8[v]" % ("2" if pause else "8")
            _ff("-ss", "%.2f" % max(0.0, ta0 - 2.0), "-t", "8", "-i", VOICE, "-i", tmp, "-filter_complex",
                voice + ";[1:a]volume=%.1fdB,adelay=2000[s];[v][s]amix=inputs=2:normalize=0:duration=first,afade=t=out:st=7.5:d=0.5[o]" % (g - 13.0),
                "-map", "[o]", "-ac", "1", "-b:a", "64k", os.path.join(ziel, k + "-film.mp3"))
            n += 1
    if os.path.exists(tmp): os.remove(tmp)
    print(n, "Hoerproben gerechnet nach", ziel)


# ------------------------------------------------------------------ Seite und Plan ----------------------------------------------------
CSS = """:root{--bg:#0a0f19;--card:#141c2b;--line:#34425a;--ink:#e8ecf4;--dim:#9aa7bd;--acc:#ffb846}
*{box-sizing:border-box}body{margin:0;background:var(--bg);color:var(--ink);font:16px/1.45 system-ui,-apple-system,"Segoe UI",sans-serif;padding:20px 16px 170px}
main{max-width:1000px;margin:0 auto}h1{font-size:24px;margin:0 0 4px}h2{font-size:18px;margin:0}h3{font-size:21px;margin:34px 0 4px;color:var(--acc)}
.where,.intro,.hint{color:var(--dim);margin:2px 0 10px}.hint{font-size:14px}.intro b{color:var(--ink)}
section{background:var(--card);border:1px solid var(--line);border-radius:10px;padding:14px;margin:14px 0}
.row{display:flex;flex-wrap:wrap;gap:10px}.opt{flex:1 1 220px;border:1px solid var(--line);border-radius:8px;padding:10px}
.opt.none{flex:0 1 160px;display:flex;flex-direction:column;gap:8px;color:var(--dim)}.opt small{display:block;color:var(--dim);margin-top:4px;font-size:13px}
.btns{display:flex;gap:8px;margin-top:8px}button{font:inherit;flex:1;padding:9px 6px;border-radius:7px;border:1px solid var(--line);background:#1e283a;color:var(--ink);cursor:pointer}
button:hover{border-color:var(--acc)}button.on{background:var(--acc);color:#1a1205;border-color:var(--acc)}label{cursor:pointer}input{accent-color:var(--acc)}
a{color:var(--acc)}table{border-collapse:collapse;width:100%;font-size:14px}td,th{border-top:1px solid var(--line);padding:6px 8px;text-align:left;vertical-align:top}
#bar{position:fixed;left:0;right:0;bottom:0;background:#0d1320;border-top:1px solid var(--line);padding:12px 16px}
#bar div{max-width:1000px;margin:0 auto;display:flex;gap:10px;align-items:center;flex-wrap:wrap}
#out{flex:1 1 300px;min-height:44px;background:var(--bg);color:var(--ink);border:1px solid var(--line);border-radius:7px;padding:9px;font:inherit;resize:vertical}
#make,#copy{flex:0 0 auto}#count{color:var(--dim);font-size:14px;flex:0 0 auto}"""

JS = """let au=null,cur=null;
document.querySelectorAll('button[data-a]').forEach(b=>b.onclick=()=>{if(au){au.pause();cur.classList.remove('on')}if(cur===b){cur=null;au=null;return}au=new Audio(b.dataset.a);cur=b;b.classList.add('on');au.onended=()=>{b.classList.remove('on');if(cur===b){cur=null;au=null}};au.play()});
const out=document.getElementById('out'),count=document.getElementById('count'),groups=new Set([...document.querySelectorAll('input[type=radio]')].map(r=>r.name));
function text(){const c=[...document.querySelectorAll('input[type=radio]:checked')].map(x=>x.value);out.value=c.join(', ');count.textContent=c.length+' von '+groups.size+' gewählt';return out.value}
document.querySelectorAll('input[type=radio]').forEach(r=>r.onchange=text);
document.getElementById('make').onclick=text;
document.getElementById('copy').onclick=()=>{text();out.select();try{navigator.clipboard.writeText(out.value)}catch(e){document.execCommand('copy')}};
text();"""


def _data(path):
    return "data:audio/mpeg;base64," + base64.b64encode(open(path, "rb").read()).decode()


def bau(pro=None):
    e = html.escape; n_emb = 0; n_opt = 0
    H = ['<!DOCTYPE html><html lang="de"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Ton-Auswahl Ballonflucht 1979</title>',
         "<style>", CSS, "</style></head><body><main><h1>Ton-Auswahl · Ballonflucht 1979</h1>"]
    hat = pro and any(f.endswith(".mp3") for f in os.listdir(pro))
    H.append('<p class="intro">Je Abschnitt (Musik) und je Stelle (Geräusch) <b>eine</b> Option ankreuzen. Unten entsteht der Text mit den Kennungen – '
             "kopieren und in den Chat schicken. Zeiten: Minute im fertigen Video; „ta“ = Sekunde der Sprachaufnahme. "
             + ("„▶ allein“ spielt nur das Geräusch, „▶ im Film“ die Stelle mit Sprecher." if hat else
                "<b>Hörproben sind in dieser Fassung nicht eingebettet</b> (der Abruf der Vorschau-Dateien wurde in der Sitzung nicht freigegeben). "
                "Der Link „bei Epidemic Sound suchen“ öffnet die Suche nach dem Titel; die Kennung steht in <code>ton-plan.md</code>.") + "</p>")
    H.append('<h3>Teil A · Musik (Envato Elements)</h3><p class="intro">Acht Abschnitte. Der Link öffnet die Envato-Seite zum Anhören; Lizenz und Download machst du dort selbst. '
             "Tempo und Länge stammen nur aus den Suchfiltern, die Begründung aus Titel und Schlagworten – gehört hat diese Stücke in der Sitzung niemand.</p>")
    for k, name, a0, a1, sz, vorgabe, opts in MUSIK:
        v1 = vz(a1) if a1 < 1687.0 else vz(1687.6, True)
        H.append('<section><h2>%s · %s</h2><p class="where">%s–%s · ta %s–%s · %s<br>%s</p><div class="row">' % (
            k, e(name), mmss(vz(a0) if a0 else 0), mmss(v1), ("%.1f" % a0).replace(".", ","), ("%.1f" % a1).replace(".", ","), e(sz), e(vorgabe)))
        for b, titel, autor, slug, tempo, laenge, warum in opts:
            H.append('<div class="opt"><label><input type="radio" name="%s" value="%s%s"> <b>%s%s</b> · %s</label><small>von %s · Tempo: %s · Länge: %s</small><small>%s</small>'
                     '<small><a href="https://elements.envato.com/%s" target="_blank" rel="noopener">auf Envato anhören ↗</a></small></div>' % (
                         k.lower(), k, b, k, b, e(titel), e(autor), e(tempo), e(laenge), e(warum), slug))
        H.append('<div class="opt none"><label><input type="radio" name="%s" value="%s keine Musik"> keine Musik</label>'
                 '<label><input type="radio" name="%s" value="%s neue Vorschläge"> nichts passt</label></div></div></section>' % (k.lower(), k, k.lower(), k))
    H.append('<h3>Teil B · Geräusche (Epidemic Sound über Higgsfield)</h3><p class="intro">Nr. 1–14 kehren im ganzen Film wieder (gleiches klingt gleich), '
             "Nr. 15–30 sind einzelne Stellen. Alles leise unter dem Sprecher; „kein Geräusch“ ist immer eine vollwertige Wahl.</p>")
    for nr, art, name, szenen, ta0, stellen, hinweis, opts in G:
        st = " · ".join("%s %s" % (wo(t), e(x)) for t, x in stellen)
        H.append('<section><h2>%d · %s</h2><p class="where">%s<br><span class="hint">Szenen: %s. %s</span></p><div class="row">' % (nr, e(name), st, e(szenen), e(hinweis)))
        for b, titel, kid, dauer, anm in opts:
            k = "%d%s" % (nr, b); n_opt += 1
            H.append('<div class="opt"><label><input type="radio" name="g%d" value="%s"> <b>%s</b> · %s</label><small>%s%s</small>' % (
                nr, k, k, e(titel), ("Länge im Katalog: %d s" % dauer) if dauer else "Länge im Katalog: unter 1 s", (" · " + e(anm)) if anm else ""))
            p1 = pro and os.path.join(pro, k + ".mp3"); p2 = pro and os.path.join(pro, k + "-film.mp3")
            if p1 and os.path.exists(p1):
                n_emb += 1
                H.append('<div class="btns"><button data-a="%s">▶ allein</button>%s</div>' % (
                    _data(p1), ('<button data-a="%s">▶ im Film</button>' % _data(p2)) if os.path.exists(p2) else ""))
            else:
                H.append('<small><a href="https://www.epidemicsound.com/sound-effects/search/?term=%s" target="_blank" rel="noopener">bei Epidemic Sound suchen ↗</a></small>'
                         % urllib.parse.quote(titel))
            H.append("</div>")
        H.append('<div class="opt none"><label><input type="radio" name="g%d" value="%d kein Geräusch"> kein Geräusch</label>'
                 '<label><input type="radio" name="g%d" value="%d neue Vorschläge"> nichts passt</label></div></div></section>' % (nr, nr, nr, nr))
    H.append('<h3>Die sechs Bildpausen – was man hört (Vorschlag)</h3><section><table><tr><th>Pause</th><th>im Video</th><th>Dauer</th><th>Vorschlag</th></tr>')
    for p, d, n in SN.PAUSEN:
        H.append("<tr><td>%s</td><td>%s–%s (ta %s)</td><td>%s s</td><td>%s</td></tr>" % (
            n, mmss(vz(p)), mmss(vz(p) + d), ("%.2f" % p).rstrip("0").rstrip(".").replace(".", ","), ("%g" % d).replace(".", ","), e(PAUSEN_TEXT[n])))
    H.append('</table><p class="hint">Diese Vorschläge gelten, wenn du bei den Nummern 13, 25, 27, 29 und 30 nichts anderes ankreuzt.</p></section></main>')
    H.append('<div id="bar"><div><button id="make">Auswahl als Text</button><textarea id="out" readonly rows="2" placeholder="Deine Auswahl erscheint hier" aria-label="Auswahl"></textarea>'
             '<button id="copy">Kopieren</button><span id="count"></span></div></div>')
    H.append("<script>\n" + JS + "\n</script></body></html>")
    os.makedirs(OUT, exist_ok=True)
    open(os.path.join(OUT, "ton-auswahl.html"), "w", encoding="utf-8").write("\n".join(H))

    M = ["# Tonplan Ballonflucht 1979", "",
         "Stand der Auswahlseite `ton-auswahl.html` (erzeugt mit `werkzeug/ton_auswahl.py bau`). Noch nichts ist eingebaut; der Nutzer wählt.",
         "Videozeit = Zeit im Gesamtvideo mit Bildpausen (`code/schnitt.py`); ta = Sekunde der Aufnahme. Abschnitt 1 (bis 445,5): Videozeit = ta.",
         "Abschnitt 2: Videozeit = ta + Pausen davor (ab 445,5: +1,6 s; ab 1430,1: +10,6; ab 1433,9: +12,2; ab 1550,0: +16,7; ab 1636,85: +18,3). Gesamtlänge %s." % mmss(vz(1687.6, True)),
         "Geräusche: Epidemic Sound über Higgsfield; Kennung = `epidemic_sound:<…>` für `preview_sound_effect` / `download_sound_effect`.",
         "Musik: Envato Elements (nur Suche; Lizenz und Download macht der Nutzer). Alle Vorschläge nach Titel, Beschreibung und Länge gewählt, nicht nach Gehör.", "",
         "## Musik", "", "| Kennung | Abschnitt | Videozeit | ta | Szenen | Titel | Autor | Tempo (Suchfilter) | Länge (Suchfilter) | Link |", "|---|---|---|---|---|---|---|---|---|---|"]
    for k, name, a0, a1, sz, vorgabe, opts in MUSIK:
        v1 = vz(a1) if a1 < 1687.0 else vz(1687.6, True)
        for b, titel, autor, slug, tempo, laenge, warum in opts:
            M.append("| %s%s | %s | %s–%s | %s–%s | %s | %s | %s | %s | %s | https://elements.envato.com/%s |" % (
                k, b, name, mmss(vz(a0) if a0 else 0), mmss(v1), ("%.1f" % a0).replace(".", ","), ("%.1f" % a1).replace(".", ","), sz, titel, autor, tempo, laenge, slug))
    M += ["", "## Geräusche: Stellen", "", "| Nr | Kategorie | Stelle | Szenen | Videozeit | ta | was man sieht |", "|---|---|---|---|---|---|---|"]
    for nr, art, name, szenen, ta0, stellen, hinweis, opts in G:
        for i, (t, x) in enumerate(stellen):
            M.append("| %d | %s | %s | %s | %s | %s | %s |" % (nr, art, name if i == 0 else "", szenen if i == 0 else "", mmss(vz(t)), ("%.1f" % t).replace(".", ","), x))
    M += ["", "## Geräusche: Optionen", "", "| Kennung | Kategorie | Titel im Katalog | Higgsfield-Kennung | Länge (s) | Anmerkung |", "|---|---|---|---|---|---|"]
    for nr, art, name, szenen, ta0, stellen, hinweis, opts in G:
        for b, titel, kid, dauer, anm in opts:
            M.append("| %d%s | %s | %s | `%s%s` | %s | %s |" % (nr, b, art, titel, ES, kid, dauer if dauer else "<1", anm))
    M += ["", "## Hinweise je Stelle", ""]
    for nr, art, name, szenen, ta0, stellen, hinweis, opts in G:
        M.append("- **%d %s** (`%s`): %s" % (nr, name, art, hinweis))
    M += ["", "## Bildpausen", "", "| Pause | Videozeit | ta | Dauer (s) | Vorschlag |", "|---|---|---|---|---|"]
    for p, d, n in SN.PAUSEN:
        M.append("| %s | %s–%s | %s | %s | %s |" % (n, mmss(vz(p)), mmss(vz(p) + d), ("%.2f" % p).replace(".", ","), ("%g" % d).replace(".", ","), PAUSEN_TEXT[n]))
    M += ["", "## Bewusst ohne Geräusch", "",
          "Lichter der Toten (c19), Zeitstrahl-Marken, Minen und Selbstschussanlagen im Querschnitt (c04: nur gezeigt, nicht ausgelöst), Menschenmengen 1953/1989 "
          "(Karte bzw. Kerzen – Musik trägt), Hubschrauber-Skizze, Mond-Vergleich, alle gezeichneten Bilder.", ""]
    open(os.path.join(OUT, "ton-plan.md"), "w", encoding="utf-8").write("\n".join(M))
    print("Stellen %d, Optionen %d, eingebettete Hoerproben %d, Musikabschnitte %d mit %d Vorschlaegen" % (len(G), n_opt, n_emb, len(MUSIK), sum(len(m[6]) for m in MUSIK)))


if __name__ == "__main__":
    if len(sys.argv) > 2 and sys.argv[1] == "proben":
        proben(sys.argv[2], sys.argv[3])
    else:
        bau(sys.argv[2] if len(sys.argv) > 2 else None)
