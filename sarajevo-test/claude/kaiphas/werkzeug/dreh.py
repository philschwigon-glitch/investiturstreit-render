"""Kamerapruefung (Rueckmeldung 31, P4): Tempo, Drehrate (Grad/s), Seiten- und Neigungsanteil, Drehbeschleunigung je Sekunde, Anteil der Bilder
ueber 15 Grad/s, Richtungswechsel der Seitendrehung und die Abweichung des Gimbal-Blicks vom geplanten. Aufruf aus dem Projektordner:
python3 werkzeug/dreh.py   (GIMBAL=0 zeigt die rohe Fahrt)
Rueckmeldung 32: dazu die Bodenbewegung im Bild in Bildpunkten je Bild bei 720p (Spalte px: groesste Verschiebung eines Bodenpunkts, Ebene z = 0,
ueber ein Raster von 9 x 7 Bildstellen; Spalte pxm: Mittel ueber das Raster) - Ziel unter etwa 30 - und die Tempogrenzen: hoechstens 25 m/s
unter 30 m Hoehe, hoechstens 45 m/s darueber. Waehrend einer Ueberblendung zaehlt der neue Zweig ab der Mitte."""
import sys; sys.path.insert(0,'code'); sys.argv=['x']
import numpy as np, math, c00_hof as C
z=C.Szene.nur_kamera(); ts=np.arange(0,z.DUR,1/30); z._zuege()
schnitt=list(C.WECHSEL)+[0.5*(a[1]+b[0]) for a,b in zip(z._zg,z._zg[1:]) if b[0]<a[1]]
ok=np.array([not (z.in_kammer(t) or z.karte(t) or any(t<=sn<t+1/30+1e-9 for sn in schnitt)) for t in ts])
cs=[z.cam(t) for t in ts]; E=np.array([c.eye for c in cs]); D=np.array([np.asarray(c.target)-np.asarray(c.eye) for c in cs]); D/=np.linalg.norm(D,axis=1)[:,None]
az=np.degrees(np.unwrap(np.arctan2(D[:,1],D[:,0]))); nk=np.degrees(np.arcsin(D[:,2]))
w=np.degrees(np.arccos(np.clip((D[1:]*D[:-1]).sum(1),-1,1)))*30; daz=np.diff(az)*30; dnk=np.diff(nk)*30; v=np.linalg.norm(np.diff(E,axis=0),axis=1)*30
acc=np.abs(np.diff(w))*30
def bodenpx(c0,c1):
    """groesste und mittlere Verschiebung (Bildpunkte bei 720p) von Bodenpunkten (z = 0) zwischen zwei Bildern"""
    iv=np.linalg.inv(c0.VP); gx,gy=np.meshgrid(np.linspace(-0.9,0.9,9),np.linspace(-0.9,0.9,7)); n=gx.size
    a=(iv@np.stack([gx.ravel(),gy.ravel(),-np.ones(n),np.ones(n)])).T; b=(iv@np.stack([gx.ravel(),gy.ravel(),np.ones(n),np.ones(n)])).T
    a=a[:,:3]/a[:,3:]; b=b[:,:3]/b[:,3:]; d=b-a; m=d[:,2]<-1e-9
    if not m.any(): return 0.0,0.0
    u=-a[m,2]/d[m,2]; m2=(u>0)&(u<1.0); P=a[m][m2]+d[m][m2]*u[m2,None]
    if len(P)==0: return 0.0,0.0
    q=(c1.VP@np.concatenate([P,np.ones((len(P),1))],1).T).T; q=q[:,:2]/q[:,3:]
    r=np.hypot((q[:,0]-gx.ravel()[m][m2])*640,(q[:,1]-gy.ravel()[m][m2])*360); return float(r.max()),float(r.mean())
BP=np.array([bodenpx(cs[i],cs[i+1]) if ok[i] and ok[i+1] else (0.0,0.0) for i in range(len(cs)-1)]); v=np.where(ok[:-1]&ok[1:],v,0.0); w=np.where(ok[:-1]&ok[1:],w,0.0)
print(' t   v m/s  dreh max  az/s   nk/s  beschl max  hoehe  px max  pxm')
for k in range(0,int(z.DUR)):
    m=slice(k*30,min(k*30+30,len(w)-1))
    if not ok[k*30+15]: print('%3d  (Kammer/Karte)'%k); continue
    gz=(v[m]>np.where(E[m][:,2]<30,25.0,45.0)+0.5).any() or BP[m,0].max()>30
    print('%3d  %5.1f  %5.1f   %6.1f %6.1f   %6.1f   %5.1f  %5.1f %5.1f %s'%(k,v[m].max(),w[m].max(),daz[m].mean(),dnk[m].mean(),acc[m].max(),E[k*30,2],BP[m,0].max(),BP[m,1].mean(),'  <-- ueber der Grenze' if gz else ''))
g=ok[:-1]&ok[1:]; gv=g; print('Tempo: ueber 25 m/s unter 30 m Hoehe in %.1f %% der Bilder, ueber 45 m/s in %.1f %%; Bodenbewegung ueber 30 px in %.1f %%, Maximum %.0f px'%(100*((v>25.5)&(E[:-1,2]<30))[gv].mean(),100*(v>45.5)[gv].mean(),100*(BP[gv,0]>30).mean(),BP[gv,0].max())); print('Anteil der Bilder ueber 15 Grad/s: %.1f %%, ueber 25: %.1f %%, Maximum %.1f'%(100*(w[g]>15).mean(),100*(w[g]>25).mean(),w[g].max()))
# Richtungswechsel der Seitendrehung (|az/s|>2 mit Vorzeichenwechsel)
s=np.sign(np.where(np.abs(daz)>2,daz,0)); last=None; lt=0
for i,x in enumerate(s):
    if x!=0 and g[i]:
        if last is not None and x!=last: print('Richtungswechsel az bei %.2f s (%.2f s nach dem vorigen)'%(ts[i],ts[i]-lt)); lt=ts[i]
        last=x
if hasattr(z,'_gimbal'):
    for g in [g_ for g_ in z._gimbal if g_ is not None]:
        print('Gimbal %.1f-%.1f: groesste Abweichung %.0f Grad, Mittel %.1f'%(g.t0,g.t1,g.abw.max(),g.abw.mean()))
        print('  je Sekunde: '+' '.join('%d'%g.abw[k:k+60].max() for k in range(0,len(g.abw),60)))
