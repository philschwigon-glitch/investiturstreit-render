"""Per-tile flicker: 8x6 tiles, 1 s windows. Frame-to-frame diff of high-passed luma after global shift compensation (phase correlation).
Reports per tile: mean |hp diff| (M), and reversal amplitude R = mean over frames of max(-d1*d2,0)^0.5 averaged over pixels (sign-reversing flicker)."""
import sys, subprocess, numpy as np, cv2
v=sys.argv[1]; ranges=sys.argv[2:]; W,H=1920,1080; TX,TY=8,6
def frames(a,b):
    p=subprocess.run(["ffmpeg","-loglevel","error","-ss",str(a),"-t",str(b-a),"-i",v,"-f","rawvideo","-pix_fmt","gray","-"],stdout=subprocess.PIPE)
    return np.frombuffer(p.stdout,np.uint8).reshape(-1,H,W).astype(np.float32)
tw,th=W//TX,H//TY
allrows=[]
for r in ranges:
    a,b=map(float,r.split("-")); t=a
    while t<b-0.01:
        F=frames(t,min(t+1,b)); n=len(F)
        hp=[]; sh=[]
        for i in range(n):
            hp.append(F[i]-cv2.GaussianBlur(F[i],(0,0),2.0))
        for i in range(1,n):
            (dx,dy),resp=cv2.phaseCorrelate(hp[i-1],hp[i])
            M=np.float32([[1,0,dx],[0,1,dy]])
            al=cv2.warpAffine(hp[i],M,(W,H),flags=cv2.INTER_LINEAR)
            sh.append(al-hp[i-1])
        D=np.stack(sh)  # (n-1)
        rows=[]
        for ty in range(TY):
            for tx in range(TX):
                sl=(slice(None),slice(ty*th,(ty+1)*th),slice(tx*tw,(tx+1)*tw))
                d=D[sl]; m=np.abs(d).mean()
                rv=np.sqrt(np.clip(-d[:-1]*d[1:],0,None)).mean()
                rows.append((m,rv,tx,ty))
        print("== window %.1f-%.1f s (shift-compensated)"%(t,min(t+1,b)))
        for m,rv,tx,ty in sorted(rows,key=lambda x:-x[1])[:4]:
            print("   tile col%d row%d (x %d-%d, y %d-%d): mean|diff| %.3f  reversal %.3f"%(tx,ty,tx*tw,(tx+1)*tw,ty*th,(ty+1)*th,m,rv))
        allrows.append((t,rows))
        t+=1
