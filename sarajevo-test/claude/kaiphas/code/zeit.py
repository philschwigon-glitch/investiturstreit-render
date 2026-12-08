"""Standard-Zeitstrahl (Regel I): „wo sind wir zeitlich?“ – Aussehen wie die Zeitachse in c05 (dunkle Platte unten, Linie, Marken,
roter Balken, Bernstein fuer „jetzt“). Eine Funktion fuer alle Szenen:

    import zeit as Z
    Z.zeitstrahl(o, ta, t0, t1, marken, jetzt=None, von=None, bis=None, balken=None, y=930)

    o        Overlay der Szene; ta = Zeit der Aufnahme; t0..t1 = Standzeit (blendet 0,6 s weich ein und aus)
    marken   [(jahr_dezimal, "LABEL", einblendzeit, farbe), …] – jede Marke erscheint zu ihrer Zeit (im Takt des Sprechers);
             farbe None = TEXT. Zu nahe Beschriftungen weichen von selbst in eine zweite/dritte Zeile aus (bei y=930 reicht der Platz
             fuer drei Zeilen bis 1064 px: dann y=900 nehmen und o.note weglassen).
    jetzt    None | wert | (wert, "LABEL") | (wert_a, wert_b, ta_a, ta_b[, "LABEL"]) – Bernstein-Marke; wandert von a nach b
    von/bis  Ausschnitt in Dezimaljahren (Vorgabe: aus den Marken, mit Rand). Skala: lange Spannen in Jahren (Striche je Jahr,
             Zahl alle 5 oder 10 Jahre), kurze in Monaten (MAR, APR, …; die Jahreszahl steht am Januar und am linken Rand)
    balken   None | (a, b) | (a, b, ta_a, ta_b) | (a, b, ta_a, ta_b, "TEXT") – roter Balken auf der Linie, waechst von a nach b
    texte    [(jahr_dezimal, "TEXT", einblendzeit, farbe), …] – kleine Zeile ueber der Linie
    Datum -> Dezimaljahr: Z.dez(1979, 9, 16). Fertige Marken: Z.M("mauer", 652.0) -> (1961.61…, "13 AUG 1961", 652.0, TEXT).

Beispiele:
    # Jahrzehnte, wie c05 (ta 421,9–438,4):
    Z.zeitstrahl(o, ta, 421.9, 438.4, [(1961, "1961", 429.8, TEXT), (1989, "1989", 424.2, TEXT_DIM)], jetzt=(1979, "1979 · NOW"),
                 von=1961, bis=1989, balken=(1961, 1979, 429.9, 432.0, "18 YEARS"))
    # Monate (c09, ta 654 „by the end of April the shell is finished“): Mauerbau liegt weit links -> eigener Ausschnitt in Monaten
    Z.zeitstrahl(o, ta, 651.0, 658.0, [Z.M("idee", 651.4), Z.M("ballon1", 652.6, AMBER)], von=Z.dez(1978, 1), bis=Z.dez(1979, 10, 1),
                 jetzt=Z.D["ballon1"])
    # Ueberblick mit Mauerbau: von=1961, bis=1980 und Marken Z.M("mauer", t), Z.M("idee", t), jetzt=(Z.D["ballon1"], "APRIL 1978")

GESICHERTE DATEN der Geschichte (Beleg: quellen/transkript.srt, Zeit = Sekunden der Aufnahme; D = Schluessel in Z.D):
    mauer    13 Aug 1961  Grenze in Berlin geschlossen („on the night of August the 13th 1961“, 244,7–249,5)
    jetzt79  1979         „in 1979 it has stood for 18 years“ (425,5–429,8)
    idee     7 Mar 1978   Entschluss zur Flucht („we want out on March the seventh 1978“, 508,2–511,7)
    ballon1  Ende Apr 1978  erste Huelle fertig („by the end of April the shell is finished“, 651,2–654,5). Das JAHR wird nicht gesprochen;
                          es folgt aus der Reihenfolge (Entschluss Maerz 1978, zwei Wochen Naehen, 646,6). Tag unbelegt -> als 30. April gesetzt.
    juni79   Jun 1979     Peter macht allein weiter („he can't let it go in June 1979“, 834,6). Tag unbelegt -> Monatsmitte gesetzt.
    flug2    4 Jul 1979   Flug mit dem zweiten Ballon („in the early hours of July the fourth“, 862,5; 1:30 Uhr, 870,2)
    fund     20 Jul 1979  Jaeger findet die Huelle („on July the 20th“, 1021,8; „for more than two weeks nothing happens“, 1018,7)
    juli_e   Ende Jul 1979  die zweite Familie ist wieder dabei („by the end of July …“, 1064,7). Tag unbelegt -> 31. Juli gesetzt.
    zeitung  Mitte Aug 1979  Fundstuecke in der Zeitung („in the middle of August“, 1119,2). Tag unbelegt -> 15. August gesetzt.
    gewitter 15 Sep 1979  Gewitter, Wind aus Norden (1236,1); 22 Uhr letzter Stich (1251,0); „around midnight they set off“ (1261,1)
    flucht   16 Sep 1979  Flug und Landung nach 28 Minuten (1430,4). Das Datum „16“ wird NICHT gesprochen: es folgt aus Abfahrt um
                          Mitternacht nach dem 15. September (und ist das allgemein ueberlieferte Datum der Flucht).
    mauerfall 9 Nov 1989  („on November the ninth 1989“, 1660,6); „ten years after that night“ (1647,2)
    einheit  1990         „the border opens · a year later there's one Germany again“ (1663,4–1666,5). Nur das Jahr (kein Tag gesprochen).
UNBELEGT (im Text ohne Datum – nicht als Marke setzen, hoechstens als Spanne ohne Tag): Kauf des Stoffs in Gera; erster Startversuch
    (nach Ende April 1978, „at night“, 656,3); Kauf des Tafts in Leipzig; Fertigstellung und Versuche des zweiten Ballons („one week“
    763,4; „they keep trying for months“ 785,2); Ausstieg der zweiten Familie; Baubeginn des dritten Ballons (zwischen Ende Juli und
    15. September 1979); Verhaftungen und Urteile nach der Flucht („two and a half years“, 1577,1 – ohne Datum)."""
import calendar, math
import numpy as np
from drei import *

def dez(jahr, monat=1, tag=1):
    """Datum -> Dezimaljahr (1979, 9, 16 -> 1979.7068)."""
    n = 366 if calendar.isleap(jahr) else 365; t = sum(calendar.monthrange(jahr, m)[1] for m in range(1, monat)) + tag - 1
    return jahr + t / n

D = dict(mauer=dez(1961, 8, 13), jetzt79=1979.0, idee=dez(1978, 3, 7), ballon1=dez(1978, 4, 30), juni79=dez(1979, 6, 15), flug2=dez(1979, 7, 4), fund=dez(1979, 7, 20),
         juli_e=dez(1979, 7, 31), zeitung=dez(1979, 8, 15), gewitter=dez(1979, 9, 15), flucht=dez(1979, 9, 16), mauerfall=dez(1989, 11, 9), einheit=1990.0)
TXT = dict(mauer="13 AUG 1961", jetzt79="1979", idee="7 MARCH 1978", ballon1="END OF APRIL 1978", juni79="JUNE 1979", flug2="4 JULY 1979", fund="20 JULY 1979",
           juli_e="END OF JULY", zeitung="MID-AUGUST", gewitter="15 SEPT 1979", flucht="16 SEPT 1979", mauerfall="9 NOV 1989", einheit="1990")
MON = ("JAN", "FEB", "MAR", "APR", "MAY", "JUN", "JUL", "AUG", "SEP", "OCT", "NOV", "DEC")

def M(key, ein, farbe=None, text=None):
    """Fertige Marke aus den gesicherten Daten: M("idee", 651.4) -> (1978.18, "7 MARCH 1978", 651.4, TEXT)."""
    return (D[key], text or TXT[key], ein, farbe or TEXT)

def _width(s, size, sp=2.0):
    f = font("Inter-Bold.otf", size); return (sum(f.getlength(ch) for ch in s) + sp * QS * (len(s) - 1)) / QS

def zeitstrahl(o, ta, t0, t1, marken, jetzt=None, von=None, bis=None, balken=None, y=930, x0=330, x1=1590, texte=(), a=1.0, platte=True):
    """Zeitstrahl unten im Bild zeichnen (siehe Modulkopf). Rueckgabe: Funktion jahr -> x (zum Anhaengen eigener Zutaten) oder None."""
    ax = a * pulse(ta, t0, t1, 0.6, 0.6)
    if ax <= 0.004: return None
    marken = [(m[0], m[1], m[2], (m[3] if len(m) > 3 and m[3] is not None else TEXT)) for m in marken]
    # "jetzt" aufloesen
    jw = jl = None
    if jetzt is not None:
        if isinstance(jetzt, (int, float)): jw = float(jetzt)
        elif len(jetzt) <= 2: jw, jl = float(jetzt[0]), (jetzt[1] if len(jetzt) > 1 else None)
        else:
            ja, jb, ua, ub = jetzt[:4]; jw = ja + (jb - ja) * ramp(ta, ua, ub); jl = jetzt[4] if len(jetzt) > 4 else None
    vals = [m[0] for m in marken] + ([jetzt if isinstance(jetzt, (int, float)) else jetzt[0]] if jetzt is not None else []) + ([jetzt[1]] if jetzt is not None and not isinstance(jetzt, (int, float)) and len(jetzt) > 2 else []) + (list(balken[:2]) if balken else [])
    lo, hi = (min(vals), max(vals)) if vals else (1961.0, 1989.0); pad = max((hi - lo) * 0.06, 1e-3)
    von = lo - pad if von is None else von; bis = hi + pad if bis is None else bis; span = max(bis - von, 1e-6)
    xx = lambda yr: x0 + (x1 - x0) * (yr - von) / span
    # Beschriftungen der Marken: bei Ueberschneidung zweite Zeile (fest, unabhaengig von der Einblendzeit)
    rows = []; last = [-1e9, -1e9, -1e9]; fs = 24 if len(marken) <= 3 else 21
    for yr, lab, _, _ in sorted(marken, key=lambda m: m[0]):
        w = _width(lab, fs) / 2 + 12; x = xx(yr); r = next((k for k in range(3) if x - w > last[k]), int(np.argmin(last))); last[r] = max(last[r], x + w); rows.append((yr, lab, r))
    row = {(yr, lab): r for yr, lab, r in rows}; nrow = max([r for _, _, r in rows] + [0])
    if platte: o.plate((x0 - 80, y - 92, x1 + 80, y + 74 + 30 * nrow), ax * 0.82)
    o.line([(x0, y), (x1, y)], (120, 132, 152), 3.0, ax * 0.8)
    # Skala
    dim = (104, 116, 138)
    if span > 4.0:
        step = 10 if span > 45 else 5 if span > 12 else 1
        for yr in range(int(math.ceil(von - 1e-6)), int(math.floor(bis + 1e-6)) + 1):
            big = yr % step == 0; x = xx(yr); o.line([(x, y - (9 if big else 5)), (x, y)], dim, 2.0 if big else 1.5, ax * (0.8 if big else 0.5))
            if big and all(abs(x - xx(m[0])) > 46 for m in marken): o.text((x, y - 30), str(yr), "Inter-SemiBold.otf", 14, dim, ax * 0.9, "m", 1.0, shadow=False)
    else:
        ppm = (x1 - x0) / (span * 12.0); every = 1 if ppm > 44 else 3 if ppm > 15 else 6
        k0 = int(math.ceil(von * 12 - 1e-6)); k1 = int(math.floor(bis * 12 + 1e-6))
        for k in range(k0, k1 + 1):
            yr, mo = divmod(k, 12); x = xx(dez(yr, mo + 1, 1)); jan = mo == 0
            o.line([(x, y - (12 if jan else 6)), (x, y)], dim, 2.0 if jan else 1.5, ax * (0.9 if jan else 0.55))
            if jan: o.text((x, y - 34), str(yr), "Inter-Bold.otf", 15, TEXT_DIM, ax * 0.95, "m", 1.0, shadow=False)
            elif mo % every == 0: o.text((x, y - 28), MON[mo], "Inter-SemiBold.otf", 12, dim, ax * 0.9, "m", 0.8, shadow=False)
        if k0 % 12 != 0 and xx(dez(k0 // 12 + 1, 1, 1)) - x0 > 120: o.text((x0, y - 34), str(k0 // 12), "Inter-Bold.otf", 15, TEXT_DIM, ax * 0.95, "l", 1.0, shadow=False)
    # roter Balken
    if balken:
        ba, bb = balken[0], balken[1]; g = ramp(ta, balken[2], balken[3]) if len(balken) > 3 else 1.0; on = ramp(ta, balken[2] - 0.1, balken[2] + 0.3) if len(balken) > 3 else 1.0
        o.line([(xx(ba), y), (xx(ba + (bb - ba) * g), y)], RED, 7.0, ax * on)
        if len(balken) > 4 and balken[4]: o.text(((xx(ba) + xx(bb)) / 2, y - 62), balken[4], "Inter-Bold.otf", 24, RED, ax * ramp(ta, balken[3] - 0.9, balken[3] - 0.4), "m", 2.0)
    # Marken
    for yr, lab, ein, col in marken:
        al = ax * ramp(ta, ein, ein + 0.5); x = xx(yr); r = row[(yr, lab)]
        o.line([(x, y - 14), (x, y + 14 + 30 * r)], col, 3.0, al); o.text((x, y + 26 + 30 * r), lab, "Inter-Bold.otf", fs, col, al, "m", 2.0)
    for yr, lab, ein, col in texte:
        o.text((xx(yr), y - 62), lab, "Inter-Bold.otf", 21, col or TEXT_DIM, ax * ramp(ta, ein, ein + 0.5), "m", 2.0)
    # jetzt
    if jw is not None:
        x = xx(jw); o.line([(x, y - 18), (x, y + 18)], AMBER, 3.0, ax); o.dot((x, y), 7.0, AMBER, ax)
        if jl:
            w = _width(jl, 24) / 2; frei = all(abs(x - xx(m[0])) > w + _width(m[1], 24) / 2 + 14 for m in marken if row[(m[0], m[1])] == 0)
            moving = jetzt is not None and not isinstance(jetzt, (int, float)) and len(jetzt) > 2
            if frei and not moving: o.text((x, y + 26), jl, "Inter-Bold.otf", 24, AMBER, ax, "m", 2.0)
            else: o.text((min(max(x, x0 + w - 60), x1 - w + 60), y - 64), jl, "Inter-Bold.otf", 24, AMBER, ax, "m", 2.0)
    return xx
