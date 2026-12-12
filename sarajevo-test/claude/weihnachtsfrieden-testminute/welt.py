import os,sys,math,random,time,subprocess
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'kaiphas-neu/code'))
os.environ['LP_NUM_THREADS']='7'
from math import sin,cos,pi
import numpy as np, cv2 as cv
cv.setNumThreads(1)
import drei as D
from drei import Geo,Cam,ramp,pulse
from PIL import Image,ImageDraw,ImageFont
from functools import lru_cache
# Film grain, timber and snow texture in world coordinates
D.FS=D.FS.replace('float fg =','''float n0=fract(sin(dot(floor(vp*105.),vec3(12.9898,78.233,37.719)))*43758.5453);
 float grain=sin(vp.y*242.+sin(vp.x*5.+vp.z*9.)+sin(vp.y*71.)*3.);
 col*=1.+(.032*grain*(1.-smoothstep(.4,2.,fwidth(vp.y)*242.)))*(1.-smoothstep(1.,5.,dist));
 float fg =''')
D.FINAL_FS=D.FINAL_FS.replace('c *= fade;', '''c=pow(max(c,vec3(0.)),vec3(.87,.86,.84))*vec3(1.02,1.0,1.01)+vec3(.009,.013,.024);
 c *= fade;''')
A=np.array
def rgb(v):return A([int(v[i:i+2],16)/255 for i in [0,2,4]]) if isinstance(v,str) else A(v)
def Rz(a):return A([[cos(a),-sin(a),0],[sin(a),cos(a),0],[0,0,1]])
def M(pos=(0,0,0),rot=0,sc=1):
 m=np.eye(4);m[:3,:3]=Rz(rot)*sc;m[:3,3]=pos;return m
class Kit:
 def __init__(s):s.g=Geo()
 def box(s,p,size,c,e=0):
  a=A(size)*.5;s.g.box(A(p)-a,A(p)+a,rgb(c),e)
 def ball(s,p,r,c,e=0,n=12):
  g=Geo();g.sphere((0,0,0),1,rgb(c),e,n,8);s.add(g.data(),p,sc=r)
 def add(s,d,p=(0,0,0),a=0,sc=1,rot=None):
  T=Rz(a) if rot is None else rot; x=d[:,:3]*sc@T.T+p;nn=d[:,3:6]/sc@T.T
  s.g.p.append(x);s.g.n.append(nn);s.g.c.append(d[:,6:9]);s.g.e.append(d[:,9])
 def lathe(s,p,pr,c,e=0,n=20):s.g.revolve(pr,n,rgb(c),e,p,cap=True)
 def rod(s,p,q,r,c,e=0,n=9):
  d=A(q)-p;h=np.linalg.norm(d);z=d/h;x=np.cross(z,[0,0,1] if abs(z[2])<.95 else [1,0,0]);x/=np.linalg.norm(x)
  y=np.cross(z,x); g=Geo();g.revolve([(r,0),(r,h)],n,rgb(c),e,cap=True);s.add(g.data(),p,rot=A([x,y,z]).T)
 def data(s):return s.g.data()
 def mesh(s,r):return r.mesh(s.data())
def mix(a,b,u):return A(a)*(1-u)+A(b)*u
def camera(a,b,u):
 v=mix(a,b,u);return Cam(v[:3],*v[3:])
def matlight(r,day=False):
 r.env.update(sunDir=(-.78,-.44,.52),sunCol=(1.03,.79,.51) if day else (.46,.58,.81),skyCol=(.36,.41,.54) if day else (.24,.32,.49),gndCol=(.23,.16,.12) if day else (.11,.13,.21),fogCol=(.89,.69,.52) if day else (.47,.58,.72),zenith=(.24,.43,.61),stars=0.)
INK='1a1718';COAT='545d51';LEA='492d20';RED='922e20';FACE='d99760';GOLD='dd9d46'
def head(k,p,style='mil',turn=0):
 h=Kit();h.ball((0,0,0),(.163,.16,.202),FACE,n=24);h.ball((0,.047,.067),(.17,.148,.164),'553626',n=20)
 for side in (-1,1):h.ball((side*.154,0,-.013),(.027,.035,.045),FACE)
 for a in [-1,1]:
  h.ball((a*.065,-.145,-.013),(.013,.012,.018),INK)
  h.ball((a*.065-.003,-.156,-.009),.0035,'ffe3aa')
 if style=='mil':
  h.lathe((0,0,0),[(.174,.058),(.181,.133),(.199,.175),(.192,.197),(.015,.207)],COAT,n=28)
  h.lathe((0,0,0),[(.177,.059),(.181,.109)],RED,n=30)
  h.lathe((0,0,0),[(.195,.191),(.195,.199)],RED,n=30)
  for y,r,c in [(-.182,.022,'ded0a5'),(-.198,.011,'3a4046')]:h.ball((0,y,.09),r,c)
 elif style=='hat':
  h.lathe((0,0,0),[(.23,.081),(.235,.097),(.163,.106),(.153,.214),(.123,.237)],'41342d')
  h.lathe((0,0,0),[(.166,.104),(.164,.138)],INK)
 else:h.ball((0,-.018,.133),(.19,.20,.097),'694635')
 k.add(h.data(),p,turn)
def man(k,coat=COAT,style='mil',walk=0,wave=0,turn=0):
 for a in [-1,1]:
  k.rod((a*.102,0,.84),(a*.105,a*walk,.13),.089,'34373b');k.ball((a*.105,a*walk-.042,.093),(.095,.168,.093),INK)
 k.lathe((0,0,0),[(.233,.69),(.2,1.04),(.237,1.33),(.21,1.4),(.126,1.46)],coat)
 k.lathe((0,0,1.423),[(.143,0),(.14,.081)],RED if style=='mil' else 'e6d3ac')
 k.lathe((0,0,1),[(.214,0),(.214,.073)],LEA)
 k.box((0,-.215,1.035),(.087,.012,.055),GOLD)
 for j in range(4):k.ball((0,-.226,1.13+j*.078),.016,GOLD)
 head(k,(0,-.016,1.65),style,turn)
 for a in [-1,1]:
  b=(a*.22,0,1.325);u=wave if a==1 else 0
  l=(a*(.305+u*.17),-a*walk,1.065+.36*u);f=(a*(.29+u*.26),-.095-a*walk,.821+.89*u)
  k.rod(b,l,.087,coat);k.ball(b,.087,coat);k.ball(l,.086,coat);k.rod(l,f,.078,coat);k.ball(f,.081,FACE)
@lru_cache(None)
def font(sz,bold=True):
 path='/usr/share/fonts/truetype/artifacts/inter/Inter_'+('700Bold' if bold else '400Regular')+'.ttf'
 return ImageFont.truetype(path if Path(path).exists() else 'DejaVuSans.ttf',sz)
gold=(255,190,92);white=(250,244,225)
def stamp(im,title,sub,alpha,x=92,y=864):
 if alpha<.003:return
 w=max(round(font(43).getlength(title)),round(font(24).getlength(sub)))+86
 h=126; patch=im[y:y+h,x:x+w];p=Image.fromarray(np.uint8(patch*.12+[9,16,24]));g=ImageDraw.Draw(p)
 g.rectangle((0,0,5,h),fill=gold);g.text((34,14),title,font=font(43),fill=white);g.text((36,75),sub,font=font(24),fill=gold)
 cv.addWeighted(patch,1-alpha,np.asarray(p),alpha,0,patch)
def render(fn,a,b,path):
 with subprocess.Popen(['ffmpeg','-loglevel','error','-y','-f','rawvideo','-s','1920x1080','-r','30','-pix_fmt','rgb24','-i','-','-c:v','libx264','-preset','veryfast','-threads','3','-crf','15','-pix_fmt','yuv420p',path],stdin=subprocess.PIPE) as p:
  for i in range(a,b):
   im=fn(i/30);p.stdin.write(im.tobytes())
   if i%60==0:print(i,time.time(),flush=True)
def main(scene,parts):
 f=scene()
 if len(sys.argv)>1:
  for t in sys.argv[1:]:
   im=f.frame(float(t));Image.fromarray(im).resize((640,360)).save('/tmp/v'+t+'.jpg',quality=95)
 else:
  for a,b,n in parts:render(f.frame,a,b,'/tmp/'+n+'.mp4')
