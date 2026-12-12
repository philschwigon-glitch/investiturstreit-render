"""Decode the whole film and locate unexpected discontinuities; compare original audio at several points."""
import cv2 as cv,numpy as np,sys,subprocess
from scipy.signal import correlate
from pathlib import Path
cv.setNumThreads(1)
def sample(p,t):
 return np.frombuffer(subprocess.check_output(['ffmpeg','-loglevel','error','-ss',str(t),'-i',str(p),'-t','9','-vn','-ar','16000','-ac','1','-f','f32le','-']),np.float32)
def measure(p,a):
 for t in (0,59,256,498,673,933,1011):
  x=sample(p,t);y=sample(a,t)
  print('Audio',t,len(x),correlate(x,y).argmax()-len(y)+1,np.corrcoef(x,y)[0,1],flush=True)
 lines=[];prev=None;u=[]
 args=['ffmpeg','-v','error','-i',p,'-an','-vf','scale=224:126:flags=area','-pix_fmt','bgr24','-f','rawvideo','-']
 with subprocess.Popen(args,stdout=subprocess.PIPE) as proc:
  j=0;thumbs=[]
  while True:
   data=proc.stdout.read(224*126*3)
   if not data:break
   im=np.frombuffer(data,np.uint8).reshape(126,224,3);v=cv.cvtColor(im,cv.COLOR_BGR2GRAY)
   if prev is not None:lines.append((j/30,cv.absdiff(v,prev).mean(),v.mean(),v.std()))
   if j%90==45:thumbs.append(im)
   prev=v;j+=1
  assert proc.wait()==0 and j==30600,j
 print('video frames',j)
 arr=np.array(lines);np.save('/tmp/deltas',arr)
 print('brightness',arr[:,2].min(),arr[:,2].max(),'low contrast',arr[arr[:,3].argmin()],'max change',arr[:,1].max(),'exact repeats',sum(arr[:,1]==0))
 for j in range(0,len(thumbs),30):
  part=thumbs[j:j+30];part+=[np.zeros_like(thumbs[0])]*(30-len(part))
  cv.imwrite('/tmp/qa%d.jpg'%(j//30),np.vstack([np.hstack(part[i:i+5]) for i in range(0,30,5)]))
if __name__=='__main__':measure(sys.argv[1],sys.argv[2])
