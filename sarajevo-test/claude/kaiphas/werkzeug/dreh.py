"""Kamerapruefung (Rueckmeldung 31, P4): Tempo, Drehrate (Grad/s), Seiten- und Neigungsanteil, Drehbeschleunigung je Sekunde, Anteil der Bilder
ueber 15 Grad/s, Richtungswechsel der Seitendrehung und die Abweichung des Gimbal-Blicks vom geplanten. Aufruf aus dem Projektordner:
python3 werkzeug/dreh.py   (GIMBAL=0 zeigt die rohe Fahrt)"""
import sys; sys.path.insert(0,'code'); sys.argv=['x']
import numpy as np, math, c00_hof as C
z=C.Szene(); ts=np.arange(0,z.DUR,1/30)
ok=np.array([not (z.in_kammer(t) or z.karte(t)) for t in ts])
cs=[z.cam(t) for t in ts]; E=np.array([c.eye for c in cs]); D=np.array([np.asarray(c.target)-np.asarray(c.eye) for c in cs]); D/=np.linalg.norm(D,axis=1)[:,None]
az=np.degrees(np.unwrap(np.arctan2(D[:,1],D[:,0]))); nk=np.degrees(np.arcsin(D[:,2]))
w=np.degrees(np.arccos(np.clip((D[1:]*D[:-1]).sum(1),-1,1)))*30; daz=np.diff(az)*30; dnk=np.diff(nk)*30; v=np.linalg.norm(np.diff(E,axis=0),axis=1)*30
acc=np.abs(np.diff(w))*30
print(' t   v m/s  dreh max  az/s   nk/s  beschl max  hoehe')
for k in range(0,int(z.DUR)):
    m=slice(k*30,min(k*30+30,len(w)-1))
    if not ok[k*30+15]: print('%3d  (Kammer/Karte)'%k); continue
    print('%3d  %5.1f  %5.1f   %6.1f %6.1f   %6.1f   %5.1f'%(k,v[m].mean(),w[m].max(),daz[m].mean(),dnk[m].mean(),acc[m].max(),E[k*30,2]))
g=ok[:-1]; print('Anteil der Bilder ueber 15 Grad/s: %.1f %%, ueber 25: %.1f %%, Maximum %.1f'%(100*(w[g]>15).mean(),100*(w[g]>25).mean(),w[g].max()))
# Richtungswechsel der Seitendrehung (|az/s|>2 mit Vorzeichenwechsel)
s=np.sign(np.where(np.abs(daz)>2,daz,0)); last=None; lt=0
for i,x in enumerate(s):
    if x!=0 and g[i]:
        if last is not None and x!=last: print('Richtungswechsel az bei %.2f s (%.2f s nach dem vorigen)'%(ts[i],ts[i]-lt)); lt=ts[i]
        last=x
if hasattr(z,'_gimbal'):
    for g in z._gimbal:
        print('Gimbal %.1f-%.1f: groesste Abweichung %.0f Grad, Mittel %.1f'%(g.t0,g.t1,g.abw.max(),g.abw.mean()))
        print('  je Sekunde: '+' '.join('%d'%g.abw[k:k+60].max() for k in range(0,len(g.abw),60)))
