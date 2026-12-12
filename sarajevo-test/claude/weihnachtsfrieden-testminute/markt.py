from welt import *
from scipy.interpolate import PchipInterpolator
def house(w,h,paint,roof,rng):
 k=Kit();d=10;cream='f6dfb1';tim='684133';glass='334451'
 k.box((0,d*.5,h*.5),(w,d,h),paint);k.box((0,d*.5,.34),(w+.11,d+.12,.68),'9b8166')
 top=h+w*.51
 for j in [-1,1]:
  k.g.tris([[[-w/2,-.01,h],[w/2,-.01,h],[0,-.01,top]]],rgb(paint))
  k.g.quads([[(0,-.36,top+.18),(j*(w/2+.24),-.36,h-.04),(j*(w/2+.24),d+.4,h-.04),(0,d+.4,top+.18)]],rgb(roof))
  k.rod((0,-.36,top+.13),(j*(w/2+.26),-.36,h-.106),.108,cream)
  for q in range(1,11):
   t=q/11;k.rod((j*(w/2+.24)*t,-.36,top+.198-(top+.22-h)*t),(j*(w/2+.24)*t,d+.4,top+.198-(top+.22-h)*t),.024,rgb(roof)*1.13,n=5)
 k.box((w*.27,6,top-.58),(.65,.71,3.8),'a96b4a');k.box((w*.27,6,top+1.32),(.78,.84,.18),cream)
 for z in [3.02,h-.12]:k.box((0,-.07,z),(w,.18,.18),cream)
 for z in [1.73,4.59]+([7.47] if h>7 else []):
  for i in [-1,0,1]:
   x=i*w*.31
   if i==0 and z<2:
    k.box((x,-.087,1.3),(1.54,.18,2.6),cream);k.box((x,-.19,1.19),(1.31,.10,2.38),tim)
    for v in [-1,1]:
     for m in [.67,1.72]:k.box((v*.307,-.251,m),(.51,.06,.82),'835137')
    continue
   k.box((x,-.048,z),(1.32,.132,1.83),cream);k.box((x,-.129,z),(1.09,.068,1.57),glass if rng.random()<.78 else 'b88950')
   k.box((x,-.175,z),(.066,.06,1.65),cream);k.box((x,-.175,z+.18),(1.143,.06,.058),cream)
   k.box((x,-.16,z-.89),(1.46,.36,.13),cream)
 k.ball((0,-.037,h+1.32),(.4,.062,.4),glass)
 if rng.random()<.54:
  for i in range(15):
   x0=-.39*w+w*.052*i;x1=x0+w*.052;c=cream if i%2 else rng.choice(['963a29','9f4528'])
   k.g.quads([[(x0,-.18,2.99),(x1,-.18,2.99),(x1,-1.34,2.55),(x0,-1.34,2.55)]],rgb(c));k.box(((x0+x1)/2,-1.33,2.45),(x1-x0,.04,.2),c)
 return k.data()
def church(k):
 k.box((1,43,6),(15,24,12),'c79359')
 for x in [-1,1]:
  k.g.quads([[(1,29,20),(1+x*8,29,11.86),(1+x*8,55,11.86),(1,55,20)]],rgb('853c29'))
 k.g.tris([[(-6.5,31,12),(8.5,31,12),(1,31,20)]],rgb('d8ac72'))
 k.box((0,29,11),(6,6,22),'d9b685')
 for z in [5,11,16.3,21.8]:k.box((0,29,z),(6.52,6.52,.38),'ead1a0')
 for x in [-2.77,2.77]:k.box((x,25.9,11),(.37,.26,22),'f3d9ac')
 for x in [-1,1]:
  k.box((x,25.93,13.68),(1,.19,2.66),'3c332b');k.ball((x,25.91,15),(.5,.12,.57),'3c332b')
  for j in range(6):k.box((x,25.79,12.58+j*.42),(1,.06,.12),'685040')
 for rad,y,c in [(1.74,25.91,'774328'),(1.50,25.74,'ffdf98')]:k.ball((0,y,19),(rad,.13,rad),c,n=28)
 for j in range(12):k.ball((1.28*sin(j*pi/6),25.59,19+1.28*cos(j*pi/6)),.085,INK)
 for x,z in [(0,1.1),(-.78,-.43)]:k.rod((0,25.53,19),(x,25.53,19+z),.073,INK)
 k.lathe((0,29,22),[(4.29,0),(2.93,1.88),(2.81,3),(.06,15)],'43474b',n=8)
 k.ball((0,29,37),.29,GOLD);k.rod((0,29,37),(0,29,38.9),.064,GOLD);k.rod((-.5,29,38.27),(.5,29,38.27),.064,GOLD)
def paper(news):
 rng=random.Random(44);w,h=800,1000
 im=Image.new('RGB',(w,h),(229,207,165) if news else (251,224,175));d=ImageDraw.Draw(im);ink=(46,32,25)
 def line(x,y,x1,y1,t=3):d.line((x,y,x1,y1),fill=ink,width=t)
 def txt(y,st,n):
  f=ImageFont.truetype('/usr/share/fonts/truetype/artifacts/playfair-display/PlayfairDisplay_700Bold.ttf',n)
  d.text((400,y),st,anchor='mm',font=f,fill=ink)
 d.rectangle((19,20,781,980),outline=ink,width=4)
 if news:
  txt(107,'Zeitung',112);line(42,199,758,199,6);txt(247,'Das Attentat in Sarajevo',51);line(42,312,755,312)
 else:
  txt(85,'Bekanntmachung',63);line(51,157,749,157,5);txt(226,'Mobilmachung',86);line(51,310,749,310,4)
 for j in range(3 if news else 2):
  x=53+j*(235 if news else 354);width=216 if news else 329
  if j:line(x-11,345,x-11,905,2)
  for i in range(44):
   y=350+i*13;u=x
   while u<x+width-18:
    v=min(x+width,u+rng.randint(12,58));line(u,y,v,y,rng.randint(3,6));u=v+7
 txt(944,'1914' if news else '1. August 1914',32)
 return np.asarray(im)
def printplane(im,c,p,data):
 target=np.float32([c.px(pt)[:2] for pt in p]);x,y,w,h=cv.boundingRect(target)
 x=max(x,0);y=max(y,0);w=min(1920-x,w);h=min(1080-y,h)
 if w<2 or h<2:return
 H=cv.getPerspectiveTransform(np.float32([[0,0],[799,0],[799,999],[0,999]]),target-np.float32([x,y]))
 cv.warpPerspective(data,H,(w,h),dst=im[y:y+h,x:x+w],borderMode=cv.BORDER_TRANSPARENT)
class Market:
 def __init__(s):
  rng=random.Random(12);k=Kit();r=s.r=D.Renderer();matlight(r,True)
  r.env.update(sunDir=(-.37,-.89,.41),sunCol=(1.03,.76,.44),skyCol=(.44,.45,.53),fogCol=(.98,.8,.58))
  k.box((0,0,-.105),(400,420,.2),'a98e70')
  for x in [-8.45,8.45]:
   k.box((x,0,.068),(2.96,158,.14),'bca68d')
   for j in range(-27,35):k.box((x*.833,j*1.1,.125),(.21,1.078,.12),'d3b99a')
  for x in [-1,1]:
   for i in range(-4,7):
    h=rng.choice([6.3,9,9.3]);p=rng.choice(['ce975c','efd6ae','a3b097','d99b7f','e6c286','c1b19d'])
    k.add(house(8.35,h,p,rng.choice(['893a28','703828','924a33']),rng),(x*10,i*8.46,0),-x*pi/2)
  church(k)
  for i in range(29):
   x=rng.choice([-1,1])*rng.uniform(22,80);y=rng.uniform(-15,94)
   k.box((x,y,4),(8,9,8),'cfad83');k.box((x,y,8.31),(8.3,9.3,.7),'8e4737')
  for x,y in [(-6,13),(6,18),(-6,3),(6,-14),(-6,-18)]:
   k.rod((x,y,0),(x,y,4.5),.126,'594032')
   for j in range(28):
    a=j*2.39;h=rng.uniform(3.2,5.9);rad=1.43-.45*abs(4.4-h)
    k.ball((x+rad*sin(a),y+rad*cos(a),h),rng.uniform(.68,1.16),rng.choice(['6b8034','7b9038','475f2c','48652a']),n=7)
  for x,y in [(-6.4,8),(6.4,9),(-6.4,-5),(6.4,-9)]:
   k.lathe((x,y,0),[(.19,0),(.16,.42),(.07,.6),(.059,3.1),(.26,3.19)],INK)
   k.lathe((x,y,3.19),[(.18,0),(.25,.39)],'f8be74',.37,n=6);k.lathe((x,y,3.58),[(.34,0),(.04,.24)],INK,n=6)
  # public noticeboard
  for x in [-1.46,1.46]:
   k.box((x,0,1.73),(.17,.18,3.46),'45281d');k.ball((x,0,3.46),.123,GOLD)
  for j in range(18):k.box((-1.306+j*.154,0,2.076),(.151,.145,2.14),rgb('623920')*rng.uniform(.7,1.18))
  for z in [1,3.146]:k.box((0,-.07,z),(3.27,.23,.116),LEA)
  k.box((0,0,3.288),(3.59,.66,.118),'5c3726')
  s.pages=[]
  for x,z,w,h,news in [(-.59,2.32,1.1,1.39,False),(.647,2.27,1,1.26,True)]:
   k.box((x,-.087,z),(w+.03,.02,h+.03),'f6d79d')
   s.pages.append(([(x+dx*w/2,-.1,z+dz*h/2) for dx,dz in [(-1,1),(1,1),(1,-1),(-1,-1)]],paper(news)))
  s.people=[]
  for i,(x,y) in enumerate([(-1.88,-1.4),(1.94,-1.55),(-.76,-1.97),(.53,-1.8),(-2.39,-2.36),(1.4,-2.78),(-.1,-3.52),(2.72,-2.03),(-1.59,-3.51),(3.2,-3.3),(-3.48,-1.3)]):
   u=Kit();man(u,rng.choice(['365065','85614b','46383a','40534c','785144','956032']) if i!=2 else 'b07238','hat' if i%3==0 else 'cap')
   k.lathe((x,y,.006),[(.225,0),(.215,.006)],'745942',n=16)
   s.people.append((u.mesh(r),x,y,pi+math.atan2(x,-y),.96 if i!=3 else .82))
  for j in range(29):
   x=rng.choice([-1,1])*rng.uniform(3.9,6.3);y=rng.uniform(4.5,24)
   u=Kit();man(u,rng.choice(['7a4440','3c5361','704738','806c58']),'hat' if j%2 else 'cap')
   k.add(u.data(),(x,y,0),rng.uniform(-1.2,1.2))
  s.fixed=k.mesh(r);r.sonne([s.fixed],center=(0,4,0),radius=42,size=3072,soft=1.15)
  s.path=PchipInterpolator([35,37.7,40.5,43.5,46.6,48,50.7,52],[
    [0,6,8,66,21,34,40],[0,6,7,48,13,28,40],[0,2,4,25,5,21,40],[0,-.7,1.9,12,-8,17,39],
    [-.56,0,2.26,3.4,-8,6,37],[-.56,0,2.27,3.13,-6,5,36],[.637,0,2.29,2.47,3,4,35],[.64,0,2.29,2.34,4,4,35]])
 def frame(s,t):
  a=s.path(t);c=Cam(a[:3],*a[3:]);r=s.r
  poses=[]
  for i,(g,x,y,b,h) in enumerate(s.people):
   m=M((x,y,0),b+.091*sin(i*3+t*1.8),h);m[0,2]=.027*sin(.95*t+i);m[2,2]+=.004*sin(2*t+i)
   poses.append((g,m))
  r.begin(c,fog=.004,sky=1)
  r.draw(s.fixed)
  for g,m in poses:r.draw(g,m)
  im=r.end(bloom=.36,thr=1.1,vig=.42).copy()
  for p,tex in s.pages:printplane(im,c,p,tex)
  stamp(im,'SCHWANDORF','BAVARIA',pulse(t,35.88,39.73,.67,.41))
  stamp(im,'1 AUG 1914','SATURDAY EVENING',pulse(t,39.76,43.77,.41,.58))
  stamp(im,'MOBILIZATION','1 AUG 1914',pulse(t,46.54,48.69,.46,.39))
  return im
if __name__=='__main__':main(Market,[(1068,1543,'market')])
