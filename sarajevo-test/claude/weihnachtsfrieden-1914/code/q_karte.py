"""q_karte · kleine Karte „Gheluvelt hinter dem Regiment“ fuer q_messines (Filmzeit 1303,6–1308,4).

Runde 15 (Nutzer, Teil 3 8:47: „Karte macht gar keinen Sinn, Dorfnamen viel zu gross, Gelb und Rot kann man nicht lesen“): neu aufgebaut mit lagekarte.py
(nur gelesen, gleiche Machart wie die Lagekarten in Teil 2 / k_linie: dunkler Grund, Namen klein mit dunklem Rand, Leiste unten, Legende).
Aussage passend zum Sprecher („behind this regiment lies Gheluvelt – and everyone who's been missing since“): HIER steht das Regiment jetzt (Messines,
Bernstein), DORT war im Oktober seine erste Schlacht (Gheluvelt, hellrot); dazwischen sein Weg; die Front als rote Linie mit „BRITISH“ / „GERMAN“ daneben.

ANNAHMEN
 · Frontverlauf Dezember 1914 grob (Sinnbild): Bogen oestlich um Ypern (wie k_linie.BOGEN), westlich an Gheluvelt vorbei (Gheluvelt seit dem 31.10. in
   deutscher Hand), ueber St. Eloi, westlich an Wytschaete und Messines vorbei nach Sueden. Nicht massstabsgenau.
 · Weg des Regiments Gheluvelt -> Messines als gerade Linie (Sinnbild, kein Marschweg); belegt ist nur: nach Gheluvelt (Ende Oktober) im November an die
   Front bei Wytschaete/Messines.
 · Keine Verlustzahlen in der Karte (der Sprecher nennt keine)."""
import lagekarte as LK
from drei import ramp

YPERN = (2.885, 50.851); GHEL = (2.994, 50.834); MESS = (2.897, 50.765)
FRONT = [(2.89, 50.935), (2.955, 50.905), (2.985, 50.87), (2.962, 50.848), (2.955, 50.833), (2.925, 50.815), (2.900, 50.800), (2.876, 50.787),
         (2.880, 50.766), (2.893, 50.748), (2.912, 50.732), (2.918, 50.700)]
HELLROT = (240, 120, 104)


def gheluvelt(im, a, t):
    """Karte oben rechts; a = Deckkraft, t = Filmzeit."""
    if a <= 0.004: return im
    plan = LK.Plan((2.944, 50.814), 24.0)
    E = [("text", (2.862, 50.818), "BRITISH SIDE", (196, 176, 128), 9.5), ("text", (3.000, 50.785), "GERMAN SIDE", (176, 186, 180), 9.5),
         ("linie", FRONT[::-1], (226, 64, 52), 2.4, None), ("text", (2.938, 50.838), "FRONT", (240, 96, 84), 10.5, "rm"),   # Name selbst gesetzt: oben liegt die Legendenleiste
         ("ort", YPERN, "YPRES", False, "l"),
         ("weg", [GHEL, (2.948, 50.796), MESS], ramp(t, 1304.4, 1306.2)),
         ("punkt", GHEL, HELLROT, "GHELUVELT", "r"), ("text", (3.0085, 50.8275), "OCTOBER 1914", HELLROT, 9.5, "lm"),
         ("text", (2.912, 50.7665), "MESSINES", (232, 176, 72), 11.0, "lm"), ("text", (2.912, 50.7595), "DECEMBER 1914", (232, 176, 72), 9.5, "lm"),
         ("mass", 5000, "5 KM")]
    leg = [(HELLROT, "FIRST BATTLE · OCT 1914", "ring"), ((232, 176, 72), "THE REGIMENT NOW", "ring")]
    return LK.drauf(im, a, t, plan, E, "ro", "GHELUVELT", "BEHIND THE REGIMENT", legende=leg)


if __name__ == "__main__":                                                                                              # Probe ohne 3D: python3 q_karte.py OUT.png [t]
    import sys, numpy as np
    from PIL import Image
    t = float(sys.argv[2]) if len(sys.argv) > 2 else 1307.0
    im = np.full((1080, 1920, 3), (200, 205, 212), np.uint8); Image.fromarray(gheluvelt(im, 1.0, t)).save(sys.argv[1])
