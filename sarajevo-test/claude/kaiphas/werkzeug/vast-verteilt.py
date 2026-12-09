#!/usr/bin/env python3
"""Verteilter Vast-Lauf mit Zeitlimit und automatischem Neustart (Rueckmeldung 9.12.2026: nicht passiv warten).
Aufruf: python3 werkzeug/vast-verteilt.py COMMIT PRAEFIX "0 1" "2 3" ...   -> je Gruppe eine RTX-4090-Maschine, Ergebnis-Branch PRAEFIX-<k>.
Eine Maschine wird zerstoert und die Gruppe auf dem naechsten Angebot neu gestartet, wenn sie FEHLER meldet, nach START_S Sekunden (8 min) noch
nicht geklont hat, ihr Protokoll seit STILL_S (3 min) still ist oder sie nach GESAMT_S (18 min) nicht fertig ist (Rueckmeldung 32: gesunde
Maschinen nicht ersetzen; vast-lauf.sh meldet sich alle 30 s). Am Ende sind alle eigenen Maschinen zerstoert. Umgebung: SZENE, DAUER, TEILE, SCALE, KLEIN, CRF."""
import sys, os, json, subprocess, threading, time, urllib.parse
W = os.path.dirname(os.path.abspath(__file__)); C, PRAE = subprocess.run(["git", "rev-parse", sys.argv[1]], capture_output=True, text=True).stdout.strip() or sys.argv[1], sys.argv[2]; GRUPPEN = sys.argv[3:]
START_S, GESAMT_S, STILL_S = int(os.environ.get("START_S", 480)), int(os.environ.get("GESAMT_S", 1080)), int(os.environ.get("STILL_S", 180)); MEIDE = set(os.environ.get("MEIDE", "").split())
SK = os.environ.get("SKRIPT", C)             # Commit, aus dem vast-lauf.sh kommt (Vorgabe: derselbe; so laesst sich ein alter Stand mit dem neuen Startskript rendern)
API = "https://console.vast.ai/api/v0"; H = ["-H", "Authorization: Bearer dummy"]; sperre = threading.Lock(); benutzt = set()
def sh(*a, t=90): return subprocess.run(a, capture_output=True, text=True, timeout=t).stdout
def angebote():
    q = {"gpu_name": {"eq": "RTX 4090"}, "rentable": {"eq": True}, "cpu_cores_effective": {"gte": 16}, "inet_down": {"gte": 800}, "reliability2": {"gte": 0.98}, "order": [["dph_total", "asc"]], "type": "on-demand"}
    return [str(o["id"]) for o in json.loads(sh("curl", "-s", *H, API + "/bundles/?q=" + urllib.parse.quote(json.dumps(q)))).get("offers", [])[:24]]
def weg(v): sh("curl", "-s", "-X", "DELETE", *H, f"{API}/instances/{v}/")
def log(v): return sh("bash", os.path.join(W, "vast-protokoll.sh"), str(v), "120", t=120)
def gruppe(k, nur):
    n = len(nur.split())
    for versuch in range(6):
        with sperre:
            a = next((x for x in angebote() if x not in benutzt and x not in MEIDE), None); benutzt.add(a)
        if a is None: print(f"[{k}] kein Angebot", flush=True); return
        env = dict(SZENE=os.environ.get("SZENE", "c00_hof"), DAUER=os.environ.get("DAUER", "87.6"), TEILE=os.environ.get("TEILE", "12"), PAR=str(n), PROBE="1.5", NUR=nur, ZIEL=f"{PRAE}-{k}",
                   SCALE=os.environ.get("SCALE", "2"), KLEIN=os.environ.get("KLEIN", "1"), CRF=os.environ.get("CRF", "15"), STAND=C, **{x: os.environ[x] for x in ("JIT", "LOD", "FILTER") if x in os.environ})
        url = f"https://raw.githubusercontent.com/philschwigon-glitch/investiturstreit-render/{SK}/sarajevo-test/claude/kaiphas/werkzeug/vast-lauf.sh"
        r = sh("bash", os.path.join(W, "vast-miete.sh"), a, url, json.dumps(env), f"kaiphas-v-{k}", "30", "300")
        try: v = eval(r.strip().splitlines()[-1]).get("new_contract")
        except Exception: v = None
        if not v: print(f"[{k}] Miete {a} fehlgeschlagen: {r.strip()[-120:]}", flush=True); continue
        print(f"[{k}] Vertrag {v} (Angebot {a}), Stuecke {nur}", flush=True); t0 = time.time(); ok = False; alt = ""; t_neu = None; klon = 0
        while True:
            time.sleep(20); L = log(v); dt = time.time() - t0
            if L.strip() and "MASCHINE LAEUFT" not in L and " s] " not in L: L = alt          # Abfrage fehlgeschlagen (Fehlertext statt Protokoll): nicht als Stillstand oder fehlenden Klon werten
            if L.count("FERTIG Stueck") >= n: ok = True; break
            if "FEHLER" in L or "rc 100" in L or "rc 127" in L: print(f"[{k}] {v} Fehler nach {dt:.0f} s: {[z for z in L.splitlines() if 'FEHLER' in z or ' rc ' in z][-2:]}", flush=True); break
            if L.strip() and L != alt: alt = L; t_neu = time.time()
            if "Klon fertig" in L and not klon: klon = 1; print(f"[{k}] {v} geklont nach {dt:.0f} s: {[z for z in L.splitlines() if 'Klon fertig' in z or 'erstes Bild' in z]}", flush=True)
            if t_neu and time.time() - t_neu > STILL_S: print(f"[{k}] {v} Protokoll seit {time.time() - t_neu:.0f} s still", flush=True); break
            if dt > START_S and not klon and "Stand " not in L: print(f"[{k}] {v} nach {dt:.0f} s nicht gestartet", flush=True); break
            if dt > GESAMT_S: print(f"[{k}] {v} Zeitlimit {dt:.0f} s", flush=True); break
        weg(v); print(f"[{k}] {v} zerstoert, {'fertig' if ok else 'Neustart'} nach {time.time() - t0:.0f} s", flush=True)
        if ok: return
    print(f"[{k}] AUFGEGEBEN: {nur}", flush=True)
T = [threading.Thread(target=gruppe, args=(k + 1, g)) for k, g in enumerate(GRUPPEN)]
[t.start() for t in T]; [t.join() for t in T]; print("ALLE GRUPPEN BEENDET", flush=True)
