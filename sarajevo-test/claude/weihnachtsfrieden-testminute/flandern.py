from kulisse import *
RANGES=[(369,392),(405,418),(418,439),(439,454),(454,464),(493,514),(514,529)]
def mill(k):
 k.lathe((0,0,0),[(2.75,0),(2.47,1.3),(1.72,8.35)],'af997a',n=12)
 k.lathe((0,0,8.28),[(2.06,0),(.16,2.38)],'493326',n=12)
 k.box((0,-2.62,1.26),(1,.16,2.52),'463128')
 for j in range(4):
  a=j*pi*.5+.66
  def p(l,d):return (l*sin(a)+d*cos(a),-2.95,7.36+l*cos(a)-d*sin(a))
  k.rod(p(0,0),p(6.7,0),.108,LEA)
  k.g.quads([[p(2,0),p(6.5,0),p(6.5,.87),p(2,.87)]],rgb('a99879'))
  for i in range(8):k.rod(p(2+i*.64,0),p(2+i*.64,.91),.043,'493128',n=4)
 k.rod((0,-1.34,7.36),(0,-3.39,7.36),.33,LEA)
def air(k):
 k.rod((-2,0,0),(1.54,0,0),.32,'886843')
 for z in [-.27,.64]:
  k.box((.28,0,z),(1.33,8.46,.096),'c5b789')
  for i in [-1,1]:
   k.box((.25,i*3,z-.053),(.26,1.21,.021),INK);k.box((.25,i*3,z-.054),(1.06,.27,.024),INK)
 for i in [-3,-1,1,3]:k.box((0,i,.16),(.049,.04,.913),INK)
 k.box((-1.86,0,0),(.91,2.54,.136),'93704a');k.box((-1.94,0,.389),(.72,.12,.87),'93704a')
def rolling(x,y):return .98*cos(y*.24)+.34*sin(x*.14+y*.15)
def landscape(k):
 r=random.Random(44)
 x,y=np.meshgrid(np.arange(-110,111,2),np.arange(-90,131,2))
 a=np.stack([x,y,.98*np.cos(y*.24)+.34*np.sin(x*.14+y*.15)],2)
 Q=np.stack([a[:-1,:-1],a[:-1,1:],a[1:,1:],a[1:,:-1]],2).reshape(-1,4,3)
 cols=rgb('777042')*(.85+.049*np.sin(Q[:,0,0,None]*.72)+.08*np.cos(Q[:,0,1,None]))
 k.g.quads(Q,cols)
 for i in range(620):
  xx=r.uniform(-48,48);yy=r.uniform(-29,55)
  if abs(xx)<6:continue
  k.lathe((xx,yy,rolling(xx,yy)-.21),[(.4,0),(.22,.35),(.033,.56)],r.choice(['6b6731','756942','8e7741']),n=5)
 for i in range(110):
  x=r.uniform(-66,66);y=r.uniform(12,65)
  if abs(x)<14:continue
  if i%4==0:house(k,x,y,4.1,r.choice(['a47345','93704b','a78f6c']))
  elif i%3==0:tree(k,x,y,r.uniform(4.2,7.8),r,True)
 for j in [-1,1]:
  for i in range(-16,29):
   x=j*(6+.7*sin(i*.27));y=i*1.14
   k.lathe((x,y,rolling(x,y)-.39),[(.77,0),(.88,.9),(.62,r.uniform(1.33,2.06))],r.choice(['4c5730','565633','666136']),n=6)
 for i in range(650):
  x=r.uniform(-20,20);y=r.uniform(-7,28);z=rolling(x,y)
  k.lathe((x,y,z-.06),[(.077,0),(.016,r.uniform(.16,.38))],r.choice(['7b723f','514f2d','9a814c']),n=4)
 m=Kit();mill(m);k.add(m.data(),(3.2,26,rolling(3,26)-.26))
def duskroad(k):
 lanes(k,True)
 for x in range(-8,10,2):
  k.box((x,2.62,.68),(.114,.1,1.36),'9c774e');k.box((x,2.62,.926),(.74,.11,.08),'9c774e')
  k.lathe((x,2.62,1.36),[(.197,0),(.145,.147),(.038,.19),(.018,.28)],'28292b')
 for x in [-12,-4,4,11]:
  for j in [-1,1]:
   k.rod((x+1.21*j,8.59,3.8),(x+1.91*j,9.97,5.36),.086,'302729',n=5)
   k.rod((x+2.1*j,8.55,3.72),(x+.18*j,9.86,5.27),.089,'302729',n=5)
  house(k,x,11.36,3.86,'48332a',5.81,True,True)
def fire(k):
 k.lathe((0,0,0),[(.58,0),(.71,.56),(.43,1.19),(.14,1.72),(.018,2.12)],'f36a24',1.04,n=7)
 k.lathe((0,-.42,0),[(.34,0),(.328,.77),(.009,1.81)],'ffb43c',1.4,n=6)
def empty(k):
 lanes(k,True);bench(k,0,-.8,.72,2.25,.84)
 for i in range(3):k.lathe((-.65+i*.65,-.88,.73),[(.093,0),(.186,.107),(.171,.121),(.078,.021)],'85847a',n=14)
def memorial(k):
 floor(k,'655442')
 r=random.Random(7)
 for j in range(8):
  for i in range(-6,7):
   x=i*1.44;y=j*2.7
   k.box((x,y,.546),(.124,.109,1.097),'977d5b');k.box((x,y,.79),(.659,.122,.102),'997654')
   k.lathe((x,y,.007),[(.554,0),(.34,.134)],'4b4032',n=8)
 for x in range(-16,22,4):tree(k,x,25,r.uniform(5,9),r,True)
def trenchbed(k):
 from boden import scars
 scars(k)
 floor(k,'5e5742');rng=random.Random(7)
 for j in range(160):
  x=rng.uniform(-36,36);y=rng.uniform(-7,58)
  if min(abs(y),abs(y-42))<2:continue
  rad=rng.uniform(.36,1.67)
  k.lathe((x,y,.004),[(rad,0),(.82*rad,.066),(.65*rad,.071),(.5*rad,.013)],'423c2e',n=8)
 for x in range(-40,41,5):tree(k,x,57,4,rng,True)
def cutting(k):
 k.box((0,0,.12),(1.14,1.81,.235),'2b2724')
 for y in [-.97,.97]:k.box((0,y,.19),(1.14,.36,.38),'795c45')
class Battle(Base):
 def __init__(s):
  super().__init__();s.kit('air',air);s.kit('cut',cutting)
  s.kit('fallen',lambda k:k.lathe((0,0,.014),[(.2,0),(.205,.062),(.21,.149),(.15,.168)],'8e938a',n=12))
 def __call__(s,t):
  r=s.r
  if t<378:
   s.setup(t,'day','road',lambda k:lanes(k,True),369,378,(0,0,1,10,-16,13,38),(0,0,4.1,14,21,6,40))
   for j in range(13):
    x=(j%7-3)*1.13;r.man((x,j//7*1.32,.017),.27,'de',j,pitch=.74*ramp(t,371+j*.04,373+j*.04),look=.82*sin((t-374)*.57),right=1.94*pulse(t,373,376.23,.7,.83) if j==3 else 0)
   r.put('air',((t-374.39)*4,4,5.86),-.08,.84)
   im=r.finish();fade(im,t,369,372.2,'GHELUVELT','OCTOBER 1914');return im
  if t<384:
   s.setup(t,'dusk','hungry',empty,378,384,(0,-.46,1.17,6.33,25,24,38),(0,-.54,1.,3.01,-16,20,37))
   for j in range(3):r.man(((j-1)*.84,0,.024),0,'de',j,pitch=-.55,lean=-.17,look=.34*sin(t+j))
   return r.finish()
  if t<392:
   s.setup(t,'night','fires',duskroad,384,392,(-4,1,1.72,10,7,7,38),(3,1,1.34,7,-5,7,36),(-4,9,4),.02)
   for j in range(13):
    x=(t-388)*1.17+(j-6)*1.31
    r.man((x,-.3,.032),pi/2,'de',j,step=t*6+j*.11,pitch=-.2,lean=-.14)
   s.kit('flame',fire);s.kit('smoke',lambda k:k.ball((0,0,0),1,'45373b',n=8))
   for x in [-12,-4,4,11]:
    for j in range(6):
     r.put('flame',(x-1.76+j*.704,9.71+.28*cos(j),3.52),0,.71+.34*sin(3.2*t+j*4.12+x)+.15*cos(t*5.2+x))
     r.put('smoke',(x+.43*j,11+.25*j,5.98+.91*j+.18*sin(2*t+j)),0,1.11+.193*j)
   im=r.finish()
   for x in [-12,-4,4,11]:
    for j in range(34):
     f=(j*.414+t*(.21+.048*sin(j)))%1
     pt=s.c.px((x+2.3*sin(47*j)+f*f*2,8.76,3.7+4.3*f))
     if pt:cv.circle(im,(int(16*pt[0]),int(16*pt[1])),int(33*sin(f*pi)),(255,176,65),-1,cv.LINE_AA,4)
   for x in [-12,-4,4,11]:glow(im,s.c,(x,8,4.05),174,1.42+.18*sin(t*4+x))
   fade(im,t,384.2,389,'29 OCT 1914','BEFORE DAWN');return im
  if 454<=t<464 or 493<=t<504:
   a,b=(454,464) if t<464 else (493,504)
   s.setup(t,'dusk' if a==454 else 'mist','mem',memorial,a,b,*(((0,.3,.64,3.4,22,10,34),(0,5,.31,19,-9,45,36)) if a==454 else ((2,4,1,22,38,38,35),(0,0,.86,5,12,16,34))))
   for i in [-2,0,1,3]:r.put('fallen',(i*1.44,-.36,.137))
   if t>493:r.man((-.66,-.81,0),pi,'uk',pitch=-.4,lean=-.13)
   im=r.finish();fade(im,t,455,461,'349 DEAD','29 OCT 1914');return im
  if t>=504:
   a,b=(504,514) if t<514 else (514,521) if t<521 else (521,529)
   s.setup(t,'dusk' if a==504 else 'mist','soil',trenchbed,a,b,*(((0,21,0,66,-11,68,43),(0,21,0,74,7,78,43)) if a==504 else ((0,-.4,1,5,9,11,38),(0,2,1,14,-13,28,37)) if a==514 else ((0,1,1,14,-13,28,37),(0,20,0,73,-3,75,44))),fog=.008)
   for j in [0,42]:
    for i in range(-46,47):
     x=i*1.12;f=1 if t<514 else .09+.91*ramp(t,521+.042*abs(i),526+.033*abs(i))
     r.put('cut',(x,j+.33*sin(i*.51),0),0,f)
    for i in range(-7,8):
     x=i*2.24;r.man((x,j+.29*sin(i*1.02),.23 if t<514 or t>524 else .022),pi if not j else 0,'de' if not j else 'uk',i,lean=-.41 if a==521 else 0,lod=abs(i)>3)
   im=r.finish()
   if a==504:
    for j in range(4):
     z=(t-504-j*2.36)/1.93
     if 0<z<1:
      x,y,_=s.c.px((0,42*(z if j%2==0 else 1-z),1.3));cv.circle(im,(int(x),int(y)),10,(224,101,64),-1,cv.LINE_AA)
   fade(im,t,514.1,518.8,'30 DAYS','TO CHRISTMAS EVE');return im
  a,b=next((x,y) for x,y in [(405,410),(410,418),(418,425),(425,430),(430,439),(439,446),(446,450),(450,454)] if x<=t<y)
  C,D={
   405:((0,0,2,4,19,7,37),(0,0,2.29,3.48,-18,8,37)),
   410:((0,2,1,14,-9,28,39),(0,18,2,31,16,41,38)),
   418:((0,2,2,6,25,16,35),(0,2,2,3.41,-5,14,37)),
   425:((0,0,2,7,169,11,37),(0,6,1,10,192,14,37)),
   430:((3,26,6,22,-31,17,38),(0,20,2,12,-4,11,37)),
   439:((0,2,1,20,34,41,34),(0,3,1,12,-4,21,38)),
   446:((0,1,2.3,4,-21,6,34),(0,1,2.48,2.53,7,7,36)),
   450:((0,0,2,6,164,9,38),(0,0,2,4,185,11,38))}[a]
  s.setup(t,'mist','hills',landscape,a,b,C,D,fog=.022 if a in [410,430,439] else .057)
  for j in range(-3,4):
   x=j*1.32+.14*sin(j*6.37+t*.17)
   for i in [0,1]:
    typ='de';y=1.15+i*1.1+.31*sin(j*4.32)
    if a==430:typ='uk';y=20+i*1.2+.22*sin(j*4.32)
    if a in (425,439):y+=max(0,t-a-.74)*1.06
    if a==439 and i==0:typ='spike';y-=6
    if a==450:typ='spike'
    r.man((x,y,rolling(x,y)),pi if a in (410,425,439,446,450) else 0,typ,j*2+i,step=t*6+.14*j if a in (425,439) else None,lean=-.18 if a==425 else 0,look=.34*sin(j+t),lod=i==1)
  im=r.finish()
  if a==430:tag(im,s.c,(3,26,8),'GHELUVELT',pulse(t,430.2,434,.38,.31),125,-63)
  return im
if __name__=='__main__':shoot(Battle(),RANGES)
