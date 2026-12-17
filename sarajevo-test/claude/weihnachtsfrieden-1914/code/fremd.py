"""fremd.py · Bilder aus frueheren Szenen in einer neuen Szene wiederverwenden (Rueckblicke im Schluss).

    F = fremd.Fremd(max_n=1)
    rgb = F.bild("n_begegnung", 960.0)          # Filmsekunde (nicht Szenenzeit) -> RGB-Feld (H*QS, W*QS, 3), uint8

Die fremde Szene wird beim ersten Aufruf gebaut (dauert je nach Szene 10–120 s) und bleibt geladen. Es bleiben hoechstens max_n Szenen
gleichzeitig im Speicher; die aelteste wird freigegeben (GL-Kontext und Netze). Lokal (15 GB) max_n = 1 lassen; Einstellungen so ordnen, dass
jede fremde Szene in EINEM zusammenhaengenden Block gebraucht wird, sonst wird sie mehrfach neu gebaut. Mehrere Kontexte in einem Prozess
ergeben dieselben Bilder wie allein (geprueft 17.12. mit h_lage/g_befehl: Abweichung 0).
WICHTIG: Bau und Bild einer fremden Szene machen DEREN GL-Kontext aktuell. `bild` macht vorher den Kontext der fremden Szene aktuell; danach in der eigenen Szene `self.R.ctx.__enter__()` aufrufen,
sonst zeichnet die eigene Szene schwarz (Fehler in v_augenblicke 1772,3, Runde 11).
Die fremde Szene zeichnet ihre eigenen Tafeln/Karten mit. Wer ein Bild ohne Beschriftung braucht, muss das in der Szene selbst vorsehen."""
import gc, importlib
import numpy as np


class Fremd:
    def __init__(self, max_n=1):
        self.max_n = max_n; self.da = {}            # Modulname -> Szene (Einfuegereihenfolge = Alter)

    def szene(self, modul):
        if modul in self.da:
            z = self.da.pop(modul); self.da[modul] = z; return z
        while len(self.da) >= self.max_n: self.frei(next(iter(self.da)))
        z = importlib.import_module(modul).Szene(); self.da[modul] = z; return z

    def bild(self, modul, t_film):
        z = self.szene(modul); z.R.ctx.__enter__(); return np.asarray(z.frame(float(t_film) - z.A0))      # vorher DEREN Kontext aktuell machen

    def frei(self, modul):
        z = self.da.pop(modul, None)
        if z is None: return
        R = getattr(z, "R", None); del z; gc.collect()
        if R is not None:
            try: R.ctx.release()
            except Exception: pass
        del R; gc.collect()
