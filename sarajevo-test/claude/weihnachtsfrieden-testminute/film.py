from welt import *
from pathlib import Path
import cv2 as cv
import sys, time
OUT=Path(os.environ.get('FILMDIR','/workspace/film'));OUT.mkdir(exist_ok=True,parents=True)
W,H=1920,1080
FPS=30
@lru_cache(None)
def plate(name,sub='',color=gold):
 w=int(max(font(39).getlength(name),font(23).getlength(sub)))+60
 p=Image.new('RGB',(w,108 if sub else 68),(13,22,32));g=ImageDraw.Draw(p);g.rectangle((0,0,4,p.height),fill=color)
 g.text((22,7),name,font=font(39),fill=white)
 if sub:g.text((23,62),sub,font=font(23),fill=color)
 return np.asarray(p)
def title(im,name,sub='',a=1,x=54,y=None,col=gold):
 if not name or a<=0:return
 p=plate(name,sub,col);h,w=p.shape[:2];y=H-48-h if y==None else y
 tile=im[y:y+h,x:x+w];cv.addWeighted(tile,1-.94*a,p,.94*a,0,tile)
def fade(im,t,lo,hi,name,sub='',**kw):
 title(im,name,sub,pulse(t,lo,hi,.36,.33),**kw)
def mini(im,pos,label,a=1,col=white,sz=18):
 if a<=0:return
 sz=round(sz*1.35);f=font(sz);w=round(f.getlength(label))+26;h=sz+18
 x=int(pos[0]-w/2);y=int(pos[1]-h/2)
 if x<0 or y<0 or x+w>W or y+h>H:return
 tile=im[y:y+h,x:x+w];m=Image.new('RGB',(w,h),(14,24,34));ImageDraw.Draw(m).text((w/2,h/2),label,anchor='mm',font=f,fill=col)
 cv.addWeighted(tile,1-a*.93,np.asarray(m),a*.93,0,tile)
def movie(a,b,scene):
 dst=OUT/f'{a:04d}-{b:04d}.mp4'
 if dst.exists() and not os.getenv('REDO'):return
 temp=dst.with_suffix('.part.mp4');t0=time.time()
 cmd=f'ffmpeg -v error -y -f rawvideo -s {W}x{H} -r 30 -pix_fmt rgb24 -i - -an -c:v libx264 -preset veryfast -crf 15 -threads 3 -pix_fmt yuv420p -g 60 -bf 2'.split()+[str(temp)]
 with subprocess.Popen(cmd,stdin=subprocess.PIPE) as p:
  for i in range(a*30,b*30):
   im=scene(i/30)
   assert im.shape==(H,W,3) and im.dtype==np.uint8
   p.stdin.write(im.tobytes())
   if i%300==0:print('at',i/30, round(time.time()-t0,1),flush=True)
  p.stdin.close()
  if p.wait():raise RuntimeError('encode')
 temp.replace(dst);print(dst,round(time.time()-t0,1),flush=True)
def shoot(sc,ranges):
 if len(sys.argv)>1 and sys.argv[1]!='render':
  for n in sys.argv[1:]:
   t=float(n);im=sc(t);Image.fromarray(im).resize((640,360)).save('/tmp/probe'+n+'.jpg',quality=95)
 else:
  for a,b in ranges:
   if len(sys.argv)<3 or int(sys.argv[2])<=a<int(sys.argv[3]):movie(a,b,sc)
