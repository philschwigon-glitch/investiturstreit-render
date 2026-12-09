"""Flimmermass je Zeitfenster (Rueckmeldung 29/31): Anteil der Bildpunkte, die in mehr als 25 % bzw. 10 % der Bilder des Fensters blinken
(Sprung um mehr als S und im naechsten Bild zurueck), fuer S = 24 und 12; dazu je Fenster ein Bild mit Karte, wo es blinkt.
Aufruf: python3 werkzeug/fenster.py VIDEO AUSGABEORDNER 0-2 47-49 ..."""
import sys, subprocess, numpy as np
from PIL import Image
v=sys.argv[1]; out=sys.argv[2]; w,h=960,540
for a,b in [tuple(map(float,x.split("-"))) for x in sys.argv[3:]]:
    p=subprocess.Popen(["ffmpeg","-loglevel","error","-ss",str(a),"-t",str(b-a),"-i",v,"-vf",f"scale={w}:{h}:flags=area","-f","rawvideo","-pix_fmt","rgb24","-"],stdout=subprocess.PIPE)
    F=np.frombuffer(p.stdout.read(),np.uint8).reshape(-1,h,w,3); g=F.astype(np.float32).mean(3)
    res=[]
    for S_ in (24,12):
        d1=g[1:-1]-g[:-2]; d2=g[2:]-g[1:-1]
        ev=(np.abs(d1)>S_)&(np.abs(d2)>S_)&(d1*d2<0)&(np.abs(g[2:]-g[:-2])<S_/2); fr=ev.mean(0)
        res.append("S%d: >25%%: %.2f %%, >10%%: %.2f %%, Promille %.2f"%(S_,100*(fr>0.25).mean(),100*(fr>0.10).mean(),1000*ev.mean()))
        if S_==12: Image.fromarray(np.concatenate([F[len(F)//2], np.repeat((np.clip(fr*5,0,1)*255).astype(np.uint8)[...,None],3,2)],1)).save(out+"/fl_%g.jpg"%a,quality=88)
    print("%.1f-%.1f  "%(a,b)+" | ".join(res))
