import subprocess,numpy as np,sys
p=subprocess.Popen(['ffmpeg','-v','error','-i',sys.argv[1],'-vf','scale=160:90','-f','rawvideo','-pix_fmt','gray','-'],stdout=subprocess.PIPE)
a=np.frombuffer(p.stdout.read(),np.uint8).reshape(-1,90,160).astype(float)
d=np.abs(np.diff(a,axis=0)).mean((1,2)); t0=float(sys.argv[2])
print(' | '.join('%.1f: %.1f'%(t0+s/30,d[s:s+30].mean()) for s in range(0,len(d),30) if d[s:s+30].mean()>9))
