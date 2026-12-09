"""AB RUECKMELDUNG 7 / BLOCK 5 GILT: neue Einblendungen nur noch mit Z.faden(...) (Beschreibung und Regeln unten bei Z.NAME).
Z.zeitstrahl / Z.geschichte bleiben nur fuer alte Aufrufe erhalten (kein Aufruf in den Szenen nutzt sie mehr).

Standard-Zeitstrahl (Regel I): „wo sind wir zeitlich?“ – Aussehen wie die Zeitachse in c05 (dunkle Platte unten, Linie, Marken,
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
    Datum -> Dezimaljahr: Z.dez(1979, 9, 16). Fertige Marken: Z.M("mauer", 652.0) -> (1961.61…, "13 AUG 1961", 652.0, TEXT, "THE WALL IS BUILT").

Rueckmeldung 7 (Block 2): JEDE Marke sagt, WAS an dem Tag war (zweite, kleine Zeile unter dem Datum). Dazu:
    Z.M(key, ein, farbe=None, text=None, sub=None, kurz=False)  sub = Ereigniszeile (Vorgabe Z.EVT[key]); kurz=True nimmt das kurze Datum
             Z.KURZ[key] („4 JULY“ statt „4 JULY 1979“) – fuer das enge Fenster, in dem das Jahr am Rand steht.
    marken   duerfen ein fuenftes Feld tragen: (wert, "DATUM", ein, farbe, "EREIGNIS"). Ohne fuenftes Feld bleibt alles wie frueher (c16 Nachtuhr).
    jetzt_sub="…"     Ereigniszeile zur Bernstein-Marke;  oben=["idee"] setzt Marken ueber die Linie (wenn unten kein Platz ist)
    spannen  [(a, b, "≈ TEXT", ein)] – gestrichelte Klammer ueber der Linie fuer Zeitraeume ohne belegtes Datum (immer mit „≈“)
    Z.FENSTER  drei feste Ausschnitte, damit der Zuschauer die Skala wiedererkennt:
             "mauer"  1958–1993 (Jahrzehnte: Mauerbau, Flucht, Mauerfall)        – c06, c19
             "lang"   Jan 1978 – Nov 1979 (die ganze Fluchtgeschichte in Monaten) – c09, c10, c11, c18
             "sommer" 15 Jun – 1 Okt 1979 (die letzten Wochen)                     – c13, c14, c15, c17
    Z.geschichte(o, ta, t0, t1, bisher=[(key, "EREIGNIS", ein)], jetzt=key | (key, "EREIGNIS"), fenster="lang", **kw)
             = Zeitstrahl der Fluchtgeschichte: bisherige Ereignisse weiss, das aktuelle in Bernstein.
    Wortwahl: 1961 „THE WALL IS BUILT“ (nicht „border sealed“ – die innerdeutsche Grenze wurde schon 1952 abgeriegelt), 1989 „THE WALL OPENS“.
    Nur Daten aus der Liste unten; Unbelegtes als Spanne mit „≈“ oder gar nicht. Ein Zeitstrahl steht nur dort, wo der Sprecher ein Datum
    oder eine Dauer nennt (der Aufruf in c14 bei 1065 – 2,6 s ohne neues Datum – ist deshalb entfallen).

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
# Was an dem Tag geschah (zweite Zeile unter dem Datum) – Rueckmeldung 7: "nur weil Zahlen da stehen", versteht man nichts.
# Wortwahl nach dem Sprechertext; 1961 heisst THE WALL IS BUILT (die innerdeutsche Grenze war schon seit 1952 abgeriegelt), wie in c05.
EVT = dict(mauer="THE WALL IS BUILT", jetzt79="NOW", idee="THE DECISION", ballon1="BALLOON 1 IS SEWN", juni79="THE BURNER WORKS", flug2="FLIGHT WITH BALLOON 2",
           fund="THE BALLOON IS FOUND", juli_e="BOTH FAMILIES AGAIN", zeitung="THE FINDS IN THE NEWSPAPER", gewitter="WIND FROM THE NORTH", flucht="THE ESCAPE",
           mauerfall="THE WALL OPENS", einheit="ONE GERMANY AGAIN")
KURZ = dict(flug2="4 JULY", fund="20 JULY", juli_e="END OF JULY", zeitung="MID-AUGUST", gewitter="15 SEPT", flucht="16 SEPT")   # im Fenster "sommer" steht 1979 am Strahl
MON = ("JAN", "FEB", "MAR", "APR", "MAY", "JUN", "JUL", "AUG", "SEP", "OCT", "NOV", "DEC")
# Feste Ausschnitte, damit der Zuschauer den Strahl wiedererkennt: die Jahrzehnte der Mauer / die anderthalb Jahre der Flucht in
# Monaten / der Sommer 1979 in Wochen (ab dem Fehlversuch geht es um Tage und Wochen).
FENSTER = dict(mauer=(1958.0, 1993.0), lang=(dez(1978, 1, 1), dez(1979, 11, 1)), sommer=(dez(1979, 6, 15), dez(1979, 10, 1)))

def M(key, ein, farbe=None, text=None, sub=None, kurz=False):
    """Fertige Marke aus den gesicherten Daten: M("idee", 651.4) -> (1978.18, "7 MARCH 1978", 651.4, TEXT, "THE DECISION").
    sub = eigene zweite Zeile (z. B. wenn das Ereignis an der Stelle noch nicht verraten werden darf), sub="" = keine."""
    return (D[key], text or (KURZ.get(key) if kurz else None) or TXT[key], ein, farbe or TEXT, EVT.get(key) if sub is None else (sub or None))

def _width(s, size, sp=2.0):
    f = font("Inter-Bold.otf", size); return (sum(f.getlength(ch) for ch in s) + sp * QS * (len(s) - 1)) / QS

def zeitstrahl(o, ta, t0, t1, marken, jetzt=None, von=None, bis=None, balken=None, y=930, x0=330, x1=1590, texte=(), a=1.0, platte=True, jetzt_sub=None, spannen=(), oben=()):
    """Zeitstrahl unten im Bild zeichnen (siehe Modulkopf). Rueckgabe: Funktion jahr -> x (zum Anhaengen eigener Zutaten) oder None.
    NEU (Rueckmeldung 7): Marken duerfen ein fuenftes Feld haben = EREIGNIS (zweite, kleinere Zeile unter dem Datum; Z.M liefert es);
    jetzt_sub = Ereigniszeile unter der Bernstein-Marke; spannen = [(a, b, "TEXT", einblendzeit[, farbe]), …] = gestrichelte Klammer
    ueber der Linie fuer eine Dauer oder einen ungefaehren Zeitraum ("≈ MONTHS OF TESTS"). Liegen zwei Beschriftungen zu dicht,
    weicht die zweite UEBER die Linie aus (erst die dritte in eine zweite Zeile darunter). Mit Ereigniszeilen rueckt der Strahl
    22 px nach oben, damit die Quellenzeile (o.note) frei bleibt. oben = Datumstexte von Marken, die auf jeden Fall UEBER der Linie
    stehen sollen (z. B. damit eine Spanne daneben Platz hat). Ohne Ereigniszeilen sieht alles aus wie bisher."""
    ax = a * pulse(ta, t0, t1, 0.6, 0.6)
    if ax <= 0.004: return None
    marken = [(m[0], m[1], m[2], (m[3] if len(m) > 3 and m[3] is not None else TEXT), (m[4] if len(m) > 4 else None)) for m in marken]
    subs = any(m[4] for m in marken) or bool(jetzt_sub)
    if subs and y == 930: y = 908
    # "jetzt" aufloesen
    jw = jl = None
    if jetzt is not None:
        if isinstance(jetzt, (int, float)): jw = float(jetzt)
        elif len(jetzt) <= 2: jw, jl = float(jetzt[0]), (jetzt[1] if len(jetzt) > 1 else None)
        else:
            ja, jb, ua, ub = jetzt[:4]; jw = ja + (jb - ja) * ramp(ta, ua, ub); jl = jetzt[4] if len(jetzt) > 4 else None
    moving = jetzt is not None and not isinstance(jetzt, (int, float)) and len(jetzt) > 2
    vals = [m[0] for m in marken] + ([jetzt if isinstance(jetzt, (int, float)) else jetzt[0]] if jetzt is not None else []) + ([jetzt[1]] if moving else []) + (list(balken[:2]) if balken else [])
    lo, hi = (min(vals), max(vals)) if vals else (1961.0, 1989.0); pad = max((hi - lo) * 0.06, 1e-3)
    von = lo - pad if von is None else von; bis = hi + pad if bis is None else bis; span = max(bis - von, 1e-6)
    xx = lambda yr: x0 + (x1 - x0) * (yr - von) / span
    fs = 24 if len(marken) <= 3 else 21; fs2 = 15; hw = lambda lab, sub: max(_width(lab, fs), _width(sub, fs2, 1.5) if sub else 0.0) / 2 + 12
    # Platz der Beschriftungen (fest, unabhaengig von der Einblendzeit). Ohne Ereigniszeilen wie bisher: Zeilen 0, 1, 2 unter der
    # Linie. Mit Ereigniszeilen: 0 = unter der Linie, 1 = ueber der Linie, 2 = zweite Zeile darunter. Die Bernstein-Marke "jetzt"
    # (wenn sie steht und unter der Linie beschriftet ist) belegt ihren Platz in Zeile 0 zuerst.
    rows = []; last = [-1e9, -1e9, -1e9]; jfrei = False
    if jw is not None and jl and not moving:
        wj = max(_width(jl, 24), _width(jetzt_sub, fs2, 1.5) if jetzt_sub else 0.0) / 2 + 12
        if subs: jfrei = True
        else: jfrei = all(abs(xx(jw) - xx(m[0])) > wj + hw(m[1], m[4]) for m in marken)        # frueheres Verhalten: sonst ueber die Linie
    jx = (xx(jw) - wj, xx(jw) + wj) if jfrei else None
    for yr, lab, _, _, sub in sorted(marken, key=lambda m: (m[1] not in oben, m[0])):
        w = hw(lab, sub); x = xx(yr)
        if subs and lab in oben: last[1] = max(last[1], x + w); rows.append((yr, lab, 1)); continue
        ok = lambda k: x - w > last[k] and not (k == 0 and jx and x + w > jx[0] and x - w < jx[1])
        r = next((k for k in range(3) if ok(k)), int(np.argmin(last))); last[r] = max(last[r], x + w); rows.append((yr, lab, r))
    row = {(yr, lab): r for yr, lab, r in rows}; used = set(r for _, _, r in rows)
    rh = 30 + (fs2 + 9 if subs else 0)                                                  # Hoehe einer Beschriftungszeile
    if subs: unten = 1 + (2 in used); oben = 1 in used
    else: unten = 1 + max(used | {0}); oben = False
    hoch = oben or (moving and jl and jetzt_sub) or (bool(spannen) and subs)
    if platte: o.plate((x0 - 80, y - (126 if hoch else 92), x1 + 80, y + 44 + rh * unten), ax * 0.82)
    o.line([(x0, y), (x1, y)], (120, 132, 152), 3.0, ax * 0.8)
    # Skala (Zahlen und Monatsnamen weichen den Marken und der Bernstein-Marke weich aus)
    dim = (104, 116, 138); stoer = [xx(m[0]) for m in marken if subs and row[(m[0], m[1])] == 1] + ([xx(jw)] if jw is not None and subs else [])
    frei_ = lambda x, r=26.0: min([1.0] + [min(1.0, max(0.0, (abs(x - q) - r) / 14.0)) for q in stoer])
    if span > 4.0:
        step = 10 if span > 45 else 5 if span > 12 else 1
        for yr in range(int(math.ceil(von - 1e-6)), int(math.floor(bis + 1e-6)) + 1):
            big = yr % step == 0; x = xx(yr); o.line([(x, y - (9 if big else 5)), (x, y)], dim, 2.0 if big else 1.5, ax * (0.8 if big else 0.5))
            if big and all(abs(x - xx(m[0])) > 46 for m in marken): o.text((x, y - 30), str(yr), "Inter-SemiBold.otf", 14, dim, ax * 0.9 * frei_(x), "m", 1.0, shadow=False)
    else:
        ppm = (x1 - x0) / (span * 12.0); every = 1 if ppm > 44 else 3 if ppm > 15 else 6
        k0 = int(math.ceil(von * 12 - 1e-6)); k1 = int(math.floor(bis * 12 + 1e-6))
        for k in range(k0, k1 + 1):
            yr, mo = divmod(k, 12); x = xx(dez(yr, mo + 1, 1)); jan = mo == 0
            o.line([(x, y - (12 if jan else 6)), (x, y)], dim, 2.0 if jan else 1.5, ax * (0.9 if jan else 0.55))
            if jan: o.text((x, y - 34), str(yr), "Inter-Bold.otf", 15, TEXT_DIM, ax * 0.95 * frei_(x), "m", 1.0, shadow=False)
            elif mo % every == 0: o.text((x, y - 28), MON[mo], "Inter-SemiBold.otf", 12, dim, ax * 0.9 * frei_(x), "m", 0.8, shadow=False)
        if k0 % 12 != 0 and xx(dez(k0 // 12 + 1, 1, 1)) - x0 > 120: o.text((x0, y - 34), str(k0 // 12), "Inter-Bold.otf", 15, TEXT_DIM, ax * 0.95, "l", 1.0, shadow=False)
    # roter Balken
    if balken:
        ba, bb = balken[0], balken[1]; g = ramp(ta, balken[2], balken[3]) if len(balken) > 3 else 1.0; on = ramp(ta, balken[2] - 0.1, balken[2] + 0.3) if len(balken) > 3 else 1.0
        o.line([(xx(ba), y), (xx(ba + (bb - ba) * g), y)], RED, 7.0, ax * on)
        if len(balken) > 4 and balken[4]: o.text(((xx(ba) + xx(bb)) / 2, y - 62), balken[4], "Inter-Bold.otf", 24, RED, ax * ramp(ta, balken[3] - 0.9, balken[3] - 0.4), "m", 2.0)
    # Spannen: gestrichelte Klammer ueber der Linie (Dauer / ungefaehrer Zeitraum)
    for sp in spannen:
        sa, sb, st, ein = sp[:4]; col = sp[4] if len(sp) > 4 and sp[4] is not None else TEXT_DIM; al = ax * ramp(ta, ein, ein + 0.5); xa, xb = xx(sa), xx(sb); ys = y - 50
        if al <= 0.004: continue
        n = max(2, int((xb - xa) / 14))
        for k in range(n): o.line([(xa + (xb - xa) * k / n, ys), (xa + (xb - xa) * (k + 0.55) / n, ys)], col, 2.0, al * 0.9)
        o.line([(xa, ys - 6), (xa, ys + 8)], col, 2.0, al * 0.9); o.line([(xb, ys - 6), (xb, ys + 8)], col, 2.0, al * 0.9)
        o.text(((xa + xb) / 2, ys - 30), st, "Inter-Bold.otf", 17, col, al, "m", 1.8)
    # Marken
    for yr, lab, ein, col, sub in marken:
        al = ax * ramp(ta, ein, ein + 0.5); x = xx(yr); r = row[(yr, lab)]; c2 = col if col != TEXT else TEXT_DIM
        if subs and r == 1:                                                            # ueber der Linie: Datum oben, Ereignis darunter
            ys_ = y - 44 - fs2 - 5                                                      # Oberkante der Ereigniszeile
            o.line([(x, y - 42), (x, y + 14)], col, 3.0, al); o.text((x, (ys_ if sub else y - 44) - fs - 6), lab, "Inter-Bold.otf", fs, col, al, "m", 2.0)
            if sub: o.text((x, ys_), sub, "Inter-Bold.otf", fs2, c2, al, "m", 1.5)
        else:
            k = (1 if r == 2 else 0) if subs else r
            o.line([(x, y - 14), (x, y + 14 + rh * k)], col, 3.0, al); o.text((x, y + 26 + rh * k), lab, "Inter-Bold.otf", fs, col, al, "m", 2.0)
            if sub: o.text((x, y + 26 + rh * k + fs + 7), sub, "Inter-Bold.otf", fs2, c2, al, "m", 1.5)
    for yr, lab, ein, col in texte:
        o.text((xx(yr), y - 62), lab, "Inter-Bold.otf", 21, col or TEXT_DIM, ax * ramp(ta, ein, ein + 0.5), "m", 2.0)
    # jetzt
    if jw is not None:
        x = xx(jw); o.line([(x, y - 18), (x, y + 18)], AMBER, 3.0, ax); o.dot((x, y), 7.0, AMBER, ax)
        if jl:
            w = max(_width(jl, 24), _width(jetzt_sub, fs2, 1.5) if jetzt_sub else 0.0) / 2
            if jfrei:
                o.text((x, y + 26), jl, "Inter-Bold.otf", 24, AMBER, ax, "m", 2.0)
                if jetzt_sub: o.text((x, y + 26 + 24 + 7), jetzt_sub, "Inter-Bold.otf", fs2, AMBER, ax * 0.9, "m", 1.5)
            else:
                xl = min(max(x, x0 + w - 60), x1 - w + 60)
                o.text((xl, y - (100 if jetzt_sub else 70 if subs else 64)), jl, "Inter-Bold.otf", 24, AMBER, ax, "m", 2.0)
                if jetzt_sub: o.text((xl, y - 66), jetzt_sub, "Inter-Bold.otf", fs2, AMBER, ax * 0.9, "m", 1.5)
    return xx

def geschichte(o, ta, t0, t1, bisher=(), jetzt=None, fenster="lang", takt=0.35, **kw):
    """ZWEITE DARSTELLUNGSART: der Strahl der Fluchtgeschichte im engen Massstab. Immer derselbe Ausschnitt (fenster="lang": Januar 1978
    bis Oktober 1979 in Monaten; "sommer": Mitte Juni bis September 1979 in Wochen; "mauer": 1958–1993), darauf nur die Ereignisse,
    die der Zuschauer an dieser Stelle schon kennt (nichts vorwegnehmen) – jedes mit Datum UND Benennung, das aktuelle in Bernstein.
        bisher = Schluessel aus Z.D oder (schluessel, "EREIGNIS") oder (schluessel, "EREIGNIS", einblendzeit): fruehere Stationen (weiss,
                 erscheinen nacheinander ab t0 + 0,3 im Abstand takt)
        jetzt  = Schluessel | (schluessel, "EREIGNIS") | (schluessel, "EREIGNIS", "DATUMSTEXT"): die Station, um die es gerade geht
        **kw   = wie zeitstrahl: spannen=[(a, b, "≈ TEXT", ein)], balken=…, y=…, a=…, oben=["idee"] (Schluessel, die ueber der Linie stehen)
    Beispiele:
        Z.geschichte(o, ta, 650.4, 657.0, bisher=["idee"], jetzt="ballon1")                                   # „by the end of April…“
        Z.geschichte(o, ta, 1018.5, 1026.0, bisher=[("flug2", "LANDED 180 M SHORT")], jetzt="fund", fenster="sommer",
                     spannen=[(Z.D["flug2"], Z.D["fund"], "MORE THAN TWO WEEKS", 1019.0)])
    Gesichert sind nur die Daten in Z.D (siehe Modulkopf). Zeitraeume ohne gesprochenes Datum (Versuche mit dem zweiten Ballon, Bau
    des dritten) nur als Spanne mit „≈“ zeigen, nie als Marke mit Tag."""
    von, bis = FENSTER[fenster]; ms = []
    for i, b in enumerate(bisher):
        b = (b,) if isinstance(b, str) else tuple(b); ms.append(M(b[0], b[2] if len(b) > 2 else t0 + 0.3 + takt * i, TEXT, sub=b[1] if len(b) > 1 else None, kurz=fenster == "sommer"))
    jz = js = None
    if jetzt is not None:
        j = (jetzt,) if isinstance(jetzt, str) else tuple(jetzt); jz = (D[j[0]], j[2] if len(j) > 2 else (KURZ.get(j[0]) if fenster == "sommer" else None) or TXT[j[0]]); js = j[1] if len(j) > 1 else EVT.get(j[0])
    if "oben" in kw: kw["oben"] = [TXT.get(k, k) if fenster != "sommer" else KURZ.get(k, TXT.get(k, k)) for k in kw["oben"]]      # Schluessel -> Datumstext
    return zeitstrahl(o, ta, t0, t1, ms, jetzt=jz, von=von, bis=bis, jetzt_sub=js, **kw)


# =====================================================================================================================================
# DER FADEN (Rueckmeldung 7, Block 5: "macht weder Sinn noch ist leicht verstaendlich") – die Tafel, die ab jetzt ueberall steht.
# Eine Aussage je Einblendung: WO SIND WIR GERADE – UND WIE LANGE LAEUFT DAS SCHON. Regeln (fest, nicht je Szene aendern):
#   * hoechstens vier Stationen, alle UNTER der Linie, alle gleich gebaut: Titel gross (was geschah), Datum klein darunter
#   * Vergangenes gedimmt (heller Punkt), die aktuelle Station in Bernstein, groesser, mit Ring; Zukunft wird nie gezeigt
#   * die Strecke vom Anfang bis jetzt ist gefuellt und waechst mit den Stationen von links nach rechts; darueber EINE Zahl
#   * Skala nur als feine Striche; beschriftet sind allein die Jahresgrenzen (im Sommer-Ausschnitt die drei Monatsanfaenge)
#   * dieselben Namen fuer dieselben Ereignisse: THE DECISION -> BALLOON 1 -> BALLOON 2 -> BALLOON 3 (Z.NAME / Z.DAT)
#   * keine Schrift unter 20 px, nichts ragt aus der Tafel; liegen zwei Stationen dicht, ruecken ihre Texte seitlich auseinander
#     (der Punkt bleibt am richtigen Tag) – die Lage ist fest und haengt nicht von der Zeit ab, es springt also nichts
#   * Ungefaehres heisst ungefaehr ("END OF APRIL 1978", "AROUND MIDNIGHT"), kein "≈"
#
#     Z.faden(o, ta, t0, t1, stationen, zahl=None, fenster="lang", start=0, kopf=None, y=940, a=1.0, takt=0.4)
#         stationen  in zeitlicher Folge; die LETZTE ist "jetzt". Je Station: "schluessel" | Z.S(schluessel, ein, titel=…, datum=…,
#                    titel_ein=…, wert=…, bis=…). ein = Aufnahmezeit, zu der sie erscheint (Vorgabe: nacheinander ab t0 + 0,3 im
#                    Abstand takt); titel_ein = der Titel kommt spaeter als Punkt und Datum (aufs Wort des Sprechers);
#                    bis = Ende eines ungefaehren Zeitraums (statt Punkt ein Stueck Strecke, das nach rechts auslaeuft)
#         zahl       "15 MONTHS SINCE THE DECISION" | ("…", ein) – steht ueber der gefuellten Strecke
#         start      Index oder Schluessel der Station, bei der die gefuellte Strecke beginnt (Vorgabe: die erste)
#         kopf       ruhige Kopfzeile statt einer Zahl (c16: "NIGHT OF 15–16 SEPTEMBER 1979")
#         fenster    "lang" | "sommer" | "mauer" | (von, bis, [(wert, "TEXT" | None), …]) fuer eine eigene Skala (c16: Stunden)
NAME = dict(mauer="THE WALL IS BUILT", idee="THE DECISION", ballon1="BALLOON 1", juni79="MISTAKE FOUND", flug2="BALLOON 2", fund="FOUND",
            zeitung="IN THE NEWSPAPER", gewitter="THUNDERSTORM", flucht="BALLOON 3", mauerfall="THE WALL OPENS", einheit="ONE GERMANY")
DAT = dict(mauer="13 AUG 1961", idee="7 MARCH 1978", ballon1="END OF APRIL 1978", juni79="JUNE 1979", flug2="4 JULY 1979", fund="20 JULY 1979",
           zeitung="MID-AUGUST 1979", gewitter="15 SEPT 1979", flucht="16 SEPT 1979", mauerfall="9 NOV 1989", einheit="1990")
F_PAST, F_DATE, F_SCALE = (190, 198, 214), (150, 164, 188), (128, 142, 166)

def S(key, ein=None, titel=None, datum=None, titel_ein=None, wert=None, bis=None):
    """Eine Station des Fadens (siehe oben). key = Schluessel aus Z.D oder ein freier Name (dann wert=… angeben)."""
    return dict(key=key, ein=ein, titel=NAME.get(key, key) if titel is None else titel, datum=DAT.get(key, "") if datum is None else datum,
                titel_ein=titel_ein, wert=D[key] if wert is None else wert, bis=bis)

def _tw(s, fnt, size, sp):
    f = font(fnt, size); return (sum(f.getlength(ch) for ch in s) + sp * QS * (len(s) - 1)) / QS if s else 0.0

def faden(o, ta, t0, t1, stationen, zahl=None, fenster="lang", start=0, kopf=None, y=940, x0=330, x1=1590, a=1.0, takt=0.4):
    """Die Tafel "wo sind wir – wie lange schon" (Beschreibung ueber Z.NAME). Rueckgabe: Funktion wert -> x oder None."""
    ax = a * pulse(ta, t0, t1, 0.5, 0.5)
    if ax <= 0.004: return None
    st = [S(s) if isinstance(s, str) else dict(s) for s in stationen]; n = len(st)
    for i, s in enumerate(st):
        if s["ein"] is None: s["ein"] = (t0 + 0.3 + takt * i) if i == 0 else max(st[i - 1]["ein"] + takt, t0 + 0.3 + takt * i)
    if isinstance(fenster, str): von, bis = FENSTER[fenster]; skala = None
    else: von, bis, skala = fenster
    span = max(bis - von, 1e-9); xx = lambda v: x0 + (x1 - x0) * (v - von) / span
    i0 = start if isinstance(start, int) else next(i for i, s in enumerate(st) if s["key"] == start)
    TS, TN, DS = 26, 32, 20                                                         # Titel vergangen / Titel jetzt / Datum (px bei 1080p)
    # ---- feste Lage der Texte: mittig unter dem Punkt; wo zwei sich beruehren wuerden, ruecken beide gleich weit auseinander
    px = [xx(s["wert"]) if s["bis"] is None else (xx(s["wert"]) + xx(s["bis"])) / 2 for s in st]
    wd = [max(_tw(s["titel"], "Inter-Bold.otf", TN if i == n - 1 else TS, 1.5), _tw(s["datum"], "Inter-SemiBold.otf", DS, 1.0)) for i, s in enumerate(st)]
    cx = list(px); lo, hi = x0 - 62, x1 + 62; GAP = 34
    for _ in range(40):
        for i in range(n): cx[i] = min(max(cx[i], lo + wd[i] / 2), hi - wd[i] / 2)
        for i in range(n - 1):
            d = (cx[i] + wd[i] / 2 + GAP) - (cx[i + 1] - wd[i + 1] / 2)
            if d > 0: cx[i] -= d / 2; cx[i + 1] += d / 2
    for i in range(n): cx[i] = min(max(cx[i], lo + wd[i] / 2), hi - wd[i] / 2)
    # ---- Tafel, Linie, Skala
    o.plate((x0 - 80, y - (106 if zahl or kopf else 68), x1 + 80, y + 100), ax * 0.86)      # ohne Zahl/Kopfzeile faellt die obere Zeile weg (die Linie bleibt auf derselben Hoehe)
    o.line([(x0, y), (x1, y)], (96, 108, 130), 3.0, ax * 0.9)
    if skala is None:
        skala = []
        if span > 4.0:                                                              # Jahrzehnte: Strich je Jahr, Zahl je Jahrzehnt
            skala = [(float(j), str(j) if j % 10 == 0 else None) for j in range(int(math.ceil(von - 1e-6)), int(math.floor(bis + 1e-6)) + 1)]
        elif span > 0.4:                                                            # Monate: Strich je Monat, Zahl nur am Jahresanfang
            for k in range(int(math.ceil(von * 12 - 1e-6)), int(math.floor(bis * 12 + 1e-6)) + 1): skala.append((dez(k // 12, k % 12 + 1, 1), str(k // 12) if k % 12 == 0 else None))
        else:                                                                       # Wochen: Strich und Name je Monatsanfang
            for k in range(int(math.ceil(von * 12 - 1e-6)), int(math.floor(bis * 12 + 1e-6)) + 1): skala.append((dez(k // 12, k % 12 + 1, 1), ("JANUARY", "FEBRUARY", "MARCH", "APRIL", "MAY", "JUNE", "JULY", "AUGUST", "SEPTEMBER", "OCTOBER", "NOVEMBER", "DECEMBER")[k % 12]))
    for v, lab in skala:
        x = xx(v)
        if x < x0 - 1 or x > x1 + 1: continue
        o.line([(x, y - (14 if lab else 7)), (x, y)], F_SCALE, 2.0, ax * (0.95 if lab else 0.55))
        if lab: o.text((min(max(x, x0 + _tw(lab, "Inter-SemiBold.otf", 20, 1.5) / 2 - 8), x1 + 40 - _tw(lab, "Inter-SemiBold.otf", 20, 1.5) / 2), y - 46), lab, "Inter-SemiBold.otf", 20, F_SCALE, ax, "m", 1.5, shadow=False)
    # ---- gefuellte Strecke: der Kopf laeuft von Station zu Station und ist bei jeder genau dann, wenn sie erscheint
    ende = lambda s: xx(s["wert"])
    xs = [ende(s) for s in st[i0:]]; es = [s["ein"] for s in st[i0:]]; kopf_x = xs[0]
    for k in range(len(xs) - 1):
        if ta >= es[k]: kopf_x = xs[k] + (xs[k + 1] - xs[k]) * ease(ramp(ta, es[k], es[k + 1]))
    if kopf_x > xs[0] + 0.5: o.line([(xs[0], y), (kopf_x, y)], AMBER, 7.0, ax * ramp(ta, es[0], es[0] + 0.3))
    # ---- Stationen
    for i, s in enumerate(st):
        al = ax * ramp(ta, s["ein"], s["ein"] + 0.4); x = xx(s["wert"]); now = i == n - 1
        if al <= 0.004: continue
        col = AMBER if now else F_PAST; c2 = (226, 170, 78) if now else F_DATE; ts = TN if now else TS
        if s["bis"] is not None:                                                    # ungefaehrer Zeitraum: Stueck Strecke, laeuft nach rechts aus
            xa, xb = x, xx(s["bis"]); g = ease(ramp(ta, s["ein"], s["ein"] + 1.2)); m = 24
            for k in range(m):
                u0, u1 = k / m, (k + 1) / m
                if u0 >= g: break
                o.line([(xa + (xb - xa) * u0, y), (xa + (xb - xa) * min(u1, g) + 0.6, y)], col, 13.0, al * min(1.0, 3.2 * (1 - u0)))
            o.line([(cx[i], y + 6), (cx[i], y + 16)], col, 3.0, al)
        else:
            o.line([(x, y), (x, y + 16)], col, 3.0, al)
            if now: o.dot((x, y), 17.0, AMBER, al * 0.22); o.dot((x, y), 10.0, AMBER, al); o.dot((x, y), 3.6, (20, 26, 38), al)
            else: o.dot((x, y), 8.5, (14, 19, 30), al); o.dot((x, y), 6.0, F_PAST, al)
        at = al if s["titel_ein"] is None else ax * ramp(ta, s["titel_ein"], s["titel_ein"] + 0.4)
        o.text((cx[i], y + 24), s["titel"], "Inter-Bold.otf", ts, col, at, "m", 1.5)
        o.text((cx[i], y + 24 + TN + 6), s["datum"], "Inter-SemiBold.otf", DS, c2, al, "m", 1.0)
    # ---- die eine Zahl ueber der Strecke (oder eine ruhige Kopfzeile)
    if zahl:
        zt, ze = (zahl, st[-1]["ein"] + 0.3) if isinstance(zahl, str) else zahl; w = _tw(zt, "Inter-Bold.otf", 24, 2.0)
        xm = min(max((xs[0] + xs[-1]) / 2, lo + w / 2), hi - w / 2)
        o.text((xm, y - 90), zt, "Inter-Bold.otf", 24, AMBER, ax * ramp(ta, ze, ze + 0.5), "m", 2.0)
    elif kopf:
        o.text((x0 - 50, y - 90), kopf, "Inter-Bold.otf", 22, F_PAST, ax, "l", 2.0)
    return xx
