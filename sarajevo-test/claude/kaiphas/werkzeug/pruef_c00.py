#!/usr/bin/env python3
# Mengenpruefung an der echten Szene c00_hof: sichtbare Spruenge (>2,2 m/s), Engstellen, Abstand zu Kaiphas und zur Kamera in Kopfhoehe.
# Aufruf aus dem Projektordner: python3 werkzeug/pruef_c00.py
import sys,os; sys.path.insert(0,'code')
import numpy as np, importlib
from scipy.spatial import cKDTree
import menge, welt, tempel2 as T
sz=importlib.import_module('c00_hof'); SZ=sz.Szene(); F=SZ.reise
class _R: pass
m=SZ.m
vornm=9; nahl=[]; kmin=9; alt=None; bad=[]; engs=[]
for i in range(0,int(87.6*30),3):
    t=i/30; c=F.cam(t); x,y,rot,ph,amp=m.orte(t,c)
    dk=np.hypot(x-c.eye[0],y-c.eye[1]); vornm=min(vornm,dk.min())
    if dk.min()<0.8 and c.eye[2]<3.2: nahl.append((t,round(dk.min(),2),int(dk.argmin())))
    dkk=np.hypot(x[:m.ng]-sz.KX,y[:m.ng]-sz.KY); kmin=min(kmin,dkk.min())
    if alt is not None:
        v=np.hypot(x-alt[0],y-alt[1])*10
        j=np.where(v>2.2)[0]
        for k in j:
            vis = not (T.im_schacht(np.array([x[k]]),np.array([y[k]]),0.5)[0] or T.in_halle(np.array([x[k]]),np.array([y[k]]))[0]) or not (T.im_schacht(np.array([alt[0][k]]),np.array([alt[1][k]]),0.5)[0] or T.in_halle(np.array([alt[0][k]]),np.array([alt[1][k]]))[0])
            bad.append((t,k,round(v[k],1),round(alt[0][k]),round(alt[1][k]),round(x[k]),round(y[k]),vis))
    if i%90==0:
        d,ix=cKDTree(np.stack([x,y],1)).query(np.stack([x,y],1),2)
        k=d[:,1].argmin(); engs.append((round(d[k,1],2),t,k,ix[k,1],round(x[k]),round(y[k]), (d[:,1]<0.4).sum()))
    alt=(x,y)
print(len(bad), sum(b[-1] for b in bad)); print([b for b in bad if b[-1]][:34])
import collections

print(sorted(engs)[:4]); print('Kaiphas naechster', kmin); print(nahl[:60]); print(sorted(set(round(b[0]) for b in bad if b[-1])), max([b[2] for b in bad if b[-1]] or [0])); print('nah Kamera', vornm); print(m.ng, m.n)
