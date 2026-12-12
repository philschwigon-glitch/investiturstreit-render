from kulisse import *
RANGES=[(201,211),(216,229),(229,242),(245,260),(260,270),(274,290),(294,304),(479,493)]
def track(k,y=0):
 k.box((0,y,.034),(320,3.55,.082),'574f47')
 for x in range(-85,86):k.box((x*.84,y,.089),(.216,2.52,.109),'4e3627')
 for i in [-1,1]:k.box((0,y+i*.74,.191),(320,.116,.111),'635e5b')
def coach(k):
 k.box((0,0,.901),(8.2,2.61,.26),'332823')
 for a in [-1,1]:
  k.box((a*3.94,0,2.26),(.115,2.51,2.52),'683e28')
  k.box((0,a*1.25,1.49),(8,.093,.956),'79412a')
  k.box((0,a*1.25,3.32),(8,.093,.38),'78402a')
  for l in [1.13,1.45,1.83,1.95,3.11]:k.box((0,a*1.32,l),(8.04,.086,.057),'d19b54' if l==1.95 else '472a20')
  for j in range(9):k.box((-3.9+j*.975,a*1.26,2.505),(.121,.15,1.23),'603724')
  for x in [-2.9,-1.98,1.98,2.9]:
   k.rod((x,a*.71,.617),(x,a*.93,.617),.364,'232125',n=14)
   k.rod((x,a*.939,.617),(x,a*.96,.617),.15,'78685d')
  k.box((a*4.15,0,.98),(.74,.32,.13),INK)
 for j in range(7):
  y=(j-3)*.417;k.box((0,y,3.57-.086*y*y),(8.33,.435,.169),'343238')
def engine(k):
 k.box((0,0,1.03),(7.94,2.47,.36),'632821')
 k.box((-2.68,0,2.03),(2.36,2.38,1.64),'203733')
 for a in [-1,1]:
  k.box((-2.67,a*1.21,2.59),(1.41,.056,.96),'d48d43',.34)
  for j in range(4):
   x=2.57-j*1.63;k.rod((x,a*.79,.846),(x,a*1.14,.846),.62,'2b2321',n=16)
   k.rod((x,a*1.15,.846),(x,a*1.18,.846),.479,'953823',n=16)
   k.rod((x,a*1.19,.846),(x,a*1.2,.846),.135,GOLD)
  k.box((-.04,a*1.22,.93),(5.56,.075,.103),'b6946c')
 k.box((-2.68,0,3.34),(2.75,2.67,.17),INK)
 k.rod((-1.87,0,2.048),(3.68,0,2.048),.91,'283333',n=18)
 for j in range(5):k.rod((-1+j*1.117,0,2.048),(-.934+j*1.117,0,2.048),.931,'7e7252',n=18)
 k.lathe((2.72,0,2.72),[(.39,0),(.27,.63),(.41,.89),(.41,1.03)],INK)
 k.rod((3.72,0,2.05),(3.97,0,2.05),.218,'ffcc74',1.8)
def line(k):
 floor(k,'6b7441');track(k)
 rng=random.Random(236)
 for j in range(-25,26):
  x=j*3.6
  if j%3==0:house(k,x,17+rng.uniform(-2,3),5.6,'b59868')
  tree(k,x,7+rng.uniform(0,4),rng.uniform(3.9,6.6),rng)
def station(k):
 floor(k,'796757');track(k,0);track(k,5.25)
 k.box((0,-3.93,.36),(160,4.59,.732),'9e8a70')
 for x in range(-36,37,6):
  k.lathe((x,8.16,0),[(.15,0),(.15,.55),(.072,.66),(.079,4.81),(.25,5.08)],'324142',n=8)
  for a in [-1,1]:k.rod((x,8.16,3.55),(x+a*1.6,8.16,5.1),.065,'344342',n=5)
 k.box((0,8.16,5.13),(81,3.97,.16),'434849')
 for i in range(-12,13):
  k.box((i*1.58,-1.8,.742),(1.57,.23,.033),'d3bc89')
  for j in range(2):
   x=7.6+i*.59;y=-4+.59*j
   k.box((x,y,.95),(.53,.43,.423),'925e35')
   for l in [-1,1]:k.box((x+l*.163,y,.958),(.043,.46,.434),'452f22')
 for x in range(-40,45,9):lamp(k,x,-5.24,.74);house(k,x,13,6,'935b3e',8.9,False,True)
def water(k):
 floor(k,'5e8991');k.box((0,0,-.015),(320,6,.138),'70674c');track(k)
 rng=random.Random(86)
 for i in range(-23,24):
  x=i*2.7
  k.rod((x,33,0),(x,58,14+4*sin(x*.11)),2.4,'657038',n=6)
  for yy in (36,40,44,48,52):
   if abs(x)>6:tree(k,x+rng.uniform(-1,1),yy,(yy-33)*.57+rng.uniform(3.1,5.6),rng)
  y=rng.uniform(8,28);k.box((x,y,.011),(rng.uniform(1,7),.079,.023),'b0b6a0')
 for j in range(8):k.box((0,55,j*.87),(330,45-j*3,.91),'686839')
 for i in range(12):k.box((0,47,7.3+i*.63),(31-i*.89,19-i*.48,.71),'80754e')
 for j in range(6):k.box((0,43,15+j*.76),(11-j*.96,6-.32*j,.83),'cfb284')
 k.lathe((0,43,19),[(2.75,0),(2.6,.72),(1.56,1),(1.32,4),(.77,5.66)],'506654',n=8)
 k.ball((0,43,25),.77,'576548')
 for i in range(-19,20):
  x=i*4
  if abs(x)>8:tree(k,x,33,rng.uniform(3,6),rng)
def broken(k):
 floor(k,'654d41');track(k)
 rng=random.Random(65)
 for i in range(-8,9):
  x=i*9;house(k,x,13.3,rng.uniform(3,7),'714b36',8.53,True,False)
  tree(k,x+2,7,5,rng,True)
 for j in range(110):
  x=rng.uniform(-42,45);y=rng.uniform(5,10)
  k.box((x,y,.24),(.64,.55,rng.uniform(.22,1)),rng.choice(['6b5743','79563e','5a4841']))
 for i in range(7):
  x=-2+i*1.16;k.box((x,4.5,.51),(.104,.095,1.03),'b79972');k.box((x,4.5,.776),(.55,.103,.083),'b79972')
def oldtown(k):
 yard(k,True)
 for x in range(-8,9,2):
  k.lathe((x,7.84,0),[(.43,0),(.27,.51),(.246,4.51),(.4,4.73)],'b79b7f')
  if x<6:k.box((x,7.84,4.87),(2,.61,.41),'9a7963')
def court(k):
 yard(k,False,True)
 for i in range(-4,5):
  k.box((i*2.13,7.8,1.65),(.55,.92,3.3),'c78b51')
  for j in range(10):
   u=j*pi/9;k.box((i*2.13+1.065+1.065*cos(u),7.8,3.1+sin(u)),(.43,.88,.57),'d4b989')
 k.box((0,7.8,4.31),(20,.94,.55),'c58a55')
def compartment(k):
 k.box((0,0,-.11),(8,3,.22),LEA)
 for i in [-1,1]:
  k.box((i*3.74,0,1.37),(.19,3,2.74),'72432b')
  k.box((i*2.08,.24,.28),(.97,2.23,.56),'633524')
  k.box((i*2.53,.24,.85),(.13,2.25,1.21),'52312a')
 for j in range(-3,4):
  x=j*1.21
  for a in [-1,1]:
   k.box((x+a*.547,1.323,1.624),(.049,.057,1.36),'b17d49')
   k.box((x+a*.547,1.27,1.16),(.074,.067,.136),'c89a5c')
  k.box((x,1.332,2.184),(1.15,.087,.064),'a37845')
  k.box((x,1.221,2.37),(1.18,.24,.048),'503728')
  k.box((x,1.237,2.53),(.71,.275,.26),'937049')
  for l in [-1,1]:k.box((x+l*.21,1.22,2.54),(.054,.305,.278),'422921')
 for j in range(7):
  x=(j-3)*1.21;k.box((x,1.43,1.39),(.114,.162,2.78),'39251d')
  k.box((x,1.43,.49),(1.21,.166,.982),'704734')
  k.box((x,1.43,2.51),(1.21,.16,.54),'5e3926')
 k.box((0,1.41,.976),(7.5,.33,.109),'ac7740')
 for j in range(3):k.box((0,1.337,.18+j*.27),(7.34,.04,.034),LEA)
 k.box((0,0,2.84),(8,3,.16),'40281c')
def baggage(k):
 floor(k,'756349');bench(k,0,0,.87,2.6,1.25)
 k.box((-.34,0,1.03),(.88,.52,.33),'655440')
 for j in [-1,1]:k.box((-.34+j*.27,0,1.056),(.07,.53,.35),LEA)
 for j in range(3):
  x=.34+j*.24;y=.08*cos(j*4);k.ball((x,y,.977),.102,'b3391d');k.rod((x,y,1.054),(x+.017,y,1.106),.011,LEA)
 for j in range(6):k.box((.13+j*.107,-.36,.91),(.07,.12,.074),['d0a04a','cd633f','e3d293'][j%3])
def slider(s,x,y,t,typ='de',occupied=True,z=0):
 s.put('coach',(x,y,z))
 if occupied:
  for i in range(6):
   yoke=(i-2.5)*.974;s.man((x+yoke,y-.761,1.04+z),0,typ,i,look=.47*sin(t*.71+i*1.37),right=.68 if i%2 else 0,lod=abs(x+yoke)>6,shadow=False)
def orchard(k):
 rng=random.Random(741)
 for i in range(-11,12):
  x=i*3.33
  if i%4==0:house(k,x,13,rng.choice([5.4,8]),'b68b65')
  tree(k,x,rng.uniform(3,8),rng.uniform(4.3,7.1),rng)
  k.rod((x,-1,-1.4),(x,-1,1.02),.085,'544235')
  for z in [.48,.87]:k.box((x,-1,z),(3.36,.097,.083),'67402a')
 for j in range(6):k.box((0,j*6+18,j*.86),(160,7,2.4),'717b4f')
def lonelycap(k):
 k.lathe((0,0,0),[(.18,0),(.189,.109),(.161,.133)],'869084')
 k.lathe((0,0,.006),[(.184,0),(.186,.037)],'743f39')
 k.ball((0,-.188,.032),.016,'cdab79')
 k.box((-.16,-.02,.002),(.52,.246,.007),'ccad7b')
class Train(Base):
 def __init__(s):
  super().__init__();s.kit('coach',coach);s.kit('loco',engine)
  s.kit('steam',lambda k:k.ball((0,0,0),1,'948e83',.41,n=8))
  s.kit('outside',lambda k:[house(k,x*7.9,0,6,'844837',7.77,True,False) for x in range(-5,6)])
  s.kit('grove',orchard)
 def train(s,x,t):
  r=s.r;r.put('loco',(x,0,0))
  for j in range(1,7):slider(r,x-j*8.46,0,t,occupied=False)
  for j in range(38):
   v=(j*.497+t*4.9)%18.886
   r.put('steam',(x+2.72-.91*v,.39*sin(2.3*v-t),4.01+.39*v+.34*sin(.85*v-t)),0,(.43+.097*v+.19*cos(v*3.1))*min(1,v+.22,18.886-v),tone=(.82+.13*sin(v*.41),)*3)
 def __call__(s,t):
  r=s.r
  if 233<=t<242:
   from erinnerung import table,page,printpage
   s.setup(t,'room','archive',table,233,242,(0,0,1,2.76,18,45,38),(0,0,.94,2.19,-17,63,38),(-.72,-.27,1.34))
   im=r.finish();printpage(im,s.c,page('1. Kompanie','Oktober 1914',2));glow(im,s.c,(-.779,-.211,1.144),87)
   return im
  if t<206:
   s.setup(t,'dawn','station',station,201,206,(0,-2,1.6,14,-28,24,37),(0,-1.5,1.72,7.4,9,11,38))
   for j in [-1,0,1]:slider(r,j*8.46,0,t,occupied=j==0)
   for i in range(8):r.man((i*1.27-4.6,-2.83+.18*(i%2),.73),pi,'de',i,look=.54*sin(t+i),right=.72*ramp(t,202+i*.22,203+i*.22))
   im=r.finish();fade(im,t,201,206,'21 OCT 1914','FREIGHT STATION');return im
  if t<211:
   s.setup(t,'dawn','bag',baggage,206,211,(0,0,1.04,3,26,38,33),(.21,-.05,1,1.77,-9,24,31))
   r.man((-.48,.84,0),0,'de',pitch=-.49,lean=-.12,right=.91)
   im=r.finish();fade(im,t,209,211,'64 DAYS','TO CHRISTMAS EVE');return im
  if t<223:
   s.setup(t,'dawn','rhine',water,216,223,(-4,17,8,73,6,16,36),(3,12,7,60,-6,13,35),fog=.008)
   s.train(-11+5*(t-216),t);im=r.finish()
   fade(im,t,216.27,221.3,'NIEDERWALD','RHINE VALLEY');return im
  if 245<=t<251:
   s.setup(t,'day','station',station,245,251,(0,1.6,1.5,17,-32,23,36),(0,1.65,2.03,9,16,19,37))
   for j in [-1,0,1]:
    slider(r,(t-248)*1.65+8.46*j,0,t,'de',j==0)
    slider(r,-(t-248)*2.65+8.46*j,5.25,t,'uk',j==0)
   im=r.finish();fade(im,t,245,249,'NEAR AACHEN','OCTOBER 1914');return im
  if 265<=t<270:
   s.setup(t,'night','broken',broken,265,270,(-8,4,1.61,8,-9,11,38),(10,4,1.51,8,4,12,39),(-2,1,2))
   r.put('loco',(-8,3.75,.2),.19,.76);return r.finish()
  if 274<=t<284:
   s.setup(t,'dusk','library',oldtown,274,284,(-2,6,2.1,14,23,18,37),(1,7,3.52,8,-18,8,36),(-4,7,2))
   im=r.finish();fade(im,t,274,279,'LOUVAIN','UNIVERSITY LIBRARY');return im
  if 294<=t<304:
   s.setup(t,'night','court',court,294,304,(0,1,.6,13,-21,46,37),(0,.7,1,6.6,13,13,36),(-2,0,2.6))
   for i in range(-4,5):
    for j in range(3):
     s.kit('blanket',lambda k:(k.ball((0,.20,.205),(.291,.856,.208),'545644'),k.ball((0,-.62,.229),.181,FACE),k.lathe((0,-.71,.23),[(.199,0),(.194,.098)],COAT)))
     r.put('blanket',(i*1.21,j*2.25-2,.01),.11*sin(i*3+j),1+.011*sin(i+t*2))
   im=r.finish();fade(im,t,294,299,'LILLE','VIEILLE BOURSE');return im
  if 479<=t<484:
   s.setup(t,'mist','graves',broken,479,484,(0,4.5,.78,8,-12,14,34),(1.74,4.41,.72,5,24,7,34))
   im=r.finish();fade(im,t,479,482.4,'1 IN 4','BY LATE NOVEMBER');return im
  a,b=next((x,y) for x,y in [(223,229),(229,236),(236,242),(251,260),(260,265),(284,290),(484,493)] if x<=t<y)
  across=a==251;empty=a==484;dark=a in [260,284]
  C,D=((-.8,.6,1.34,3.18,-21,12,38),(.26,.8,1.38,3.01,12,8,37)) if not across else ((-.34,1,1.58,2.50,11,1,32),(.21,1,1.58,2.35,-7,1,32))
  if empty:C,D=((-1,.62,1.34,3.15,-21,12,38),(.44,1.24,1.109,1.43,12,17,35))
  if a==229:C,D=((-.75,.7,1.51,1.68,42,6,36),(-.67,.82,1.55,1.47,66,8,35))
  s.setup(t,'night' if dark else 'dusk' if empty else 'day','cab',compartment,a,b,C,D,(1,0,2) if not dark else (-2,1.2,1.1))
  if across:
   for j in [-1,0,1]:slider(r,-(t-255)*1.21+j*8.46,4.97,t,'uk',True,z=-1.04)
  else:r.put('outside' if dark else 'grove',(-(t-a-4)*3.81,10,0))
  if not across:
   s.kit('earth',lambda k:k.box((0,21,-1.7),(120,42,1.66),'64633d'));r.put('earth')
  for j,x in enumerate([-1.57,-.77,.68,1.54]):
   if empty and j!=0:continue
   if across and j not in (0,1):continue
   r.man((x,.75+.08*j,0),pi+(.22 if j%2 else -.2),'de',j,look=.23*sin(t+j)+.48*ramp(t,a+2,a+4),lean=-.12,pitch=.19*sin(t*.9+j),right=.87)
  if empty:
   s.kit('cap',lonelycap)
   r.put('cap',(.47,1.35,1.035))
  im=r.finish()
  if a==223:fade(im,t,223.1,227.7,'DIE WACHT AM RHEIN')
  if a==229:fade(im,t,229,234,'1ST COMPANY')
  if a==260:fade(im,t,260,264.5,'BELGIUM','NIGHT')
  return im
if __name__=='__main__':shoot(Train(),RANGES)
