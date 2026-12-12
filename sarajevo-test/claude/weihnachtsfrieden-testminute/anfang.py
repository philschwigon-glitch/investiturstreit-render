"""Re-render the two desk shots with the new cap and eyes. Retain the checked V2 environment shots."""
from film import *
from buehne import makeRig
import brief
def cap(k,pos):
 _,h=list(makeRig('winter',False))[1]
 k.add(h.data(),(0,0,-1.62),sc=(1,1,1))
def caption(im,n,m,a):title(im,n,m,a)
def intro(path):
 D.W=1920;D.H=1080
 brief.head=cap;brief.stamp=caption
 v=cv.VideoCapture(str(path))
 desk=brief.Brief()
 def frame(t):
  ok,im=v.read()
  if not ok:raise ValueError(t)
  i=round(t*30)
  if i<329 or 564<=i<744:
   weight=1-ramp(i,315,328) if i<329 else ramp(i,564,583)*(1-ramp(i,728,743))
   im2=desk.frame(t)
   if weight==1:return im2
   m=cv.cvtColor(cv.resize(im,(W,H),interpolation=cv.INTER_AREA),cv.COLOR_BGR2RGB)
   return cv.addWeighted(m,1-weight,im2,weight,0)
  return cv.cvtColor(cv.resize(im,(W,H),interpolation=cv.INTER_AREA),cv.COLOR_BGR2RGB)
 return frame
if __name__=='__main__':
 if len(sys.argv)>2:
  D.W=1920;D.H=1080;brief.head=cap;brief.stamp=caption;d=brief.Brief()
  for f in sys.argv[2:]:Image.fromarray(d.frame(float(f))).resize((640,360)).save('/tmp/probe'+f+'.jpg',quality=95)
 else:movie(0,60,intro(sys.argv[1]))
