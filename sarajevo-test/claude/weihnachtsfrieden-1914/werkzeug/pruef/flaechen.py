"""Flimmer-Fallen im Modell suchen: python3 ../werkzeug/pruef/flaechen.py SZENE [SZENE ...]   (aus code/ starten)
Baut jede Szene auf (ohne zu rendern) und meldet Kaesten, die praktisch keine Dicke haben oder verkehrt herum sind, und Kaesten, deren
Deckflaeche in der Bodenebene z = 0 liegt (Fehler der Podeststufe in muenchen.py, Rueckmeldung zu Sekunde 51). Je Codezeile eine Meldung.
Grenze: Kaesten werden oft erst danach an ihren Ort gesetzt - "Deckflaeche bei z=0" ist dann ein Hinweis zum Nachsehen, kein Beweis."""
import sys, importlib, collections
sys.path.insert(0, ".")
import drei
drei.BOX_PRUEF = []
for nm in sys.argv[1:]:
    drei.BOX_PRUEF.clear(); Z = importlib.import_module(nm).Szene()
    try: Z.frame(0.0); Z.frame(Z.DUR * 0.5)
    except Exception as e: print("  (Bild nicht gebaut:", type(e).__name__, e, ")")
    c = collections.OrderedDict()
    for art, wo, d in drei.BOX_PRUEF: c.setdefault((art, wo), []).append(d)
    print(f"{nm}: {len(c)} Stellen")
    for (art, wo), L in c.items(): print(f"  {art:20s} {wo:24s} {len(L):5d}x  z. B. {L[0]}")
