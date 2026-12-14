import subprocess,sys,numpy as np
def lade(p):
    r=subprocess.run(["ffmpeg","-v","error","-i",p,"-ac","1","-ar","8000","-f","s16le","-"],capture_output=True).stdout
    return np.frombuffer(r,np.int16).astype(np.float32)
a=lade(sys.argv[1]); b=lade(sys.argv[2])
def env(x): 
    n=len(x)//80; return np.abs(x[:n*80]).reshape(n,80).mean(1)   # 10 ms
ea,eb=env(a),env(b); print(len(ea)/100,len(eb)/100)
# Versatz je 5-s-Fenster der alten Datei in der neuen suchen
off=0
for t in range(0,int(len(ea)/100)-5,5):
    w=ea[t*100:(t+5)*100]; w=w-w.mean(); best=None
    for d in range(off-300,off+3000,1):
        s=t*100+d
        if s<0 or s+500>len(eb): continue
        v=eb[s:s+500]; v=v-v.mean(); c=float((w*v).sum()/(np.linalg.norm(w)*np.linalg.norm(v)+1e-9))
        if best is None or c>best[0]: best=(c,d)
    if best and best[0]>0.9: 
        if abs(best[1]-off)>5: print("ab alt %d s: Versatz %.2f s (c=%.2f)"%(t,best[1]/100,best[0]))
        off=best[1]
    elif best: print("alt %d s: kein sicherer Treffer c=%.2f d=%.2f"%(t,best[0],best[1]/100))
print("Endversatz",off/100)
