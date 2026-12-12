"""Prüfung auf kurzzeitige Helligkeitssprünge. Kein Ersatz für eine visuelle Abnahme."""
import cv2 as cv,numpy as np,sys,subprocess
from pathlib import Path
cv.setNumThreads(1)
def test(p):
 args=['ffmpeg','-v','error','-threads','3','-i',p,'-an','-vf','scale=480:270:flags=area','-pix_fmt','gray','-f','rawvideo','-']
 a=b=None;changes=[];k=0
 with subprocess.Popen(args,stdout=subprocess.PIPE) as proc:
  while True:
   data=proc.stdout.read(480*270)
   if not data:break
   c=np.frombuffer(data,np.uint8).reshape(270,480)
   if a is not None:
    # count pixels with a large, reversing, single-frame luminance excursion
    diff=cv.min(cv.absdiff(a,b),cv.absdiff(c,b))
    mask=cv.bitwise_and(cv.compare(diff,36,cv.CMP_GT),cv.compare(cv.absdiff(a,c),12,cv.CMP_LT))
    changes.append(((k-1)/30,cv.countNonZero(mask)/mask.size,cv.mean(diff)[0]))
   a,b=b,c;k+=1
  assert proc.wait()==0 and k==30600
 arr=np.array(changes);np.save('/tmp/impulse',arr)
 print('Frames > 2% transient pixels:',sum(arr[:,1]>.02),'peak times and fractions',arr[arr[:,1].argsort()[-8:]])
if __name__=='__main__':test(sys.argv[1])
