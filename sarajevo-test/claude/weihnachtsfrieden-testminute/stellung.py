from kulisse import *
RANGES=[(536,545),(545,555),(555,564),(564,574),(574,582),(582,595),(595,606),(606,619),(619,633),(642,652),(657,665),(669,681),(710,719),(729,737),(749,758),(764,768),(773,779),(779,785),(813,823),(829,835),(845,856),(879,890),(897,918),(918,939),(971,983),(989,1001)]
DARK=(235,181,99)
from boden import scars,planks
def ground(k,wet=.46,dec=False):
 scars(k,dec)
 rng=random.Random(741)
 for y in [0,42]:
  k.box((0,y,-1.84),(420,2.4,.36),'483529')
  k.box((0,y,-1.726+wet),(420,2.37,.121),'546266' if wet>.2 else '4a3e34')
  for sign in [-1,1]:
   planks(k,y,sign,wet)
   k.box((0,y+sign*1.225,-.89),(420,.32,1.78),'564134')
   for j in range(6):
    k.box((0,y+sign*1.056,-1.538+.26*j),(190,.054,.246),rng.choice(['6b4c37','73543d','604232']))
   for i in range(-40,41):
    x=1.57*i
    k.box((x,y+sign*.99,-.75),(.127,.131,1.72),'463327')
    k.box((x,y+sign*1.44,.004),(1.579,.93,.165),'70503b')
    for j in range(3):
     yy=y+sign*(1.34+.055*sin(i));xx=x+.52*j-.52
     h=rng.uniform(.16,.233)
     k.lathe((xx,yy,.068),[(.31,0),(.343,h*.42),(.286,h*.91),(.197,h)],rgb('877361')*rng.uniform(.74,1.06),n=7)
     if dec and rng.random()<.54:k.box((xx,yy,.079+h),(.37,.37,.034),'c5c6b6')
  if wet>.18:
   for j in range(31):
    x=rng.uniform(-17,17);sign=rng.choice([-1,1]);k.lathe((x,y+.94*sign,-1.55),[(.35,0),(.27,.53),(.051,rng.uniform(.60,.83))],'6a4b35',n=6)

   for j in range(94):
    x=rng.uniform(-15,15);yy=rng.uniform(-.91,.91)
    k.box((x,y+yy,-1.657+wet),(.11+.34*rng.random(),.017,.006),'98a49a')
 k.box((0,21,-.19),(440,39.54,.38),'827e65' if dec else '726947')
 for y in [-111.24,153.24]:k.box((0,y,-.19),(440,220,.38),'776f58')
 for i in range(93):
  x=rng.uniform(-52,52);y=rng.uniform(3.2,38.8);rad=rng.uniform(.41,1.64)
  if abs(x)<2.3:continue
  k.lathe((x,y,.004),[(rad,0),(.88*rad,.092),(.65*rad,.116),(.42*rad,.033)],'59483a',n=9)
  k.lathe((x,y,.011),[(.58*rad,0),(.49*rad,.055)],'454545',n=7)
 for j in range(275):
  x=rng.uniform(-34,34);y=rng.uniform(2,40)
  if abs(x)<1.9:continue
  for i in [-1,1]:k.rod((x,y,0),(x+.081*i,y+.07,rng.uniform(.11,.41)),.014,'584f35',n=4)
 for y in [4.1,37.9]:
  for x in range(-52,53,2):
   k.rod((x,y,0),(x+.146,y,.943),.052,'4e3826',n=5)
   for z in [.45,.78]:
    k.rod((x+.1,y,z),(x+1,y,z-.13),.017,'393834',n=4)
    k.rod((x+1,y,z-.13),(x+2.1,y,z),.017,'413832',n=4)
 for j in range(-8,9):
  x=j*5.7
  for y in [55,-17]:
   tree(k,x,y+rng.uniform(-3,3),rng.uniform(4.5,8.8),rng,True)
   if j%2==0:house(k,x,y+(-10 if y<0 else 10),rng.uniform(3.2,5.9),'74543d',5,True)
 for x,y in [(-8,14),(12,27),(-14,38),(-22,8),(17,6)]:tree(k,x,y,rng.uniform(4.3,6.2),rng,True)
def nightlights(k):
 for y in [0,42]:
  for x in [-12,-5.2,2.37,7.19,16.3]:
   k.lathe((x,y+.84,-.58),[(.132,0),(.13,.044),(.082,.081)],'765033')
   k.lathe((x,y+.84,-.501),[(.065,0),(.065,.19)],'f99f39',1.25)
   k.lathe((x,y+.84,-.313),[(.124,0),(.031,.114)],'483221')
def village(k):
 floor(k,'6b6154')
 rng=random.Random(39)
 for j in range(-4,5):
  house(k,7.5*j,15,rng.uniform(4.2,6.3),'86634b',7,True)
  if j%2:tree(k,j*7,9,6,rng,True)
 k.box((1,21,5),(5.4,6,10),'896f59')
 k.lathe((1,21,10),[(4.12,0),(.38,8)],'454244',n=4)
 for i in [-1,1]:
  for j in range(5):
   h=Kit();house(h,0,0,rng.uniform(4.3,7.1),'845842',6.25,True)
   k.add(h.data(),(i*15.3,8.7-6.46*j,0),-i*pi/2)
  for j in range(3):k.box((1+.96*i,17.92,7+j*1.12),(.39,.29,.88),'2f2c2f')
  k.box((1+2.65*i,17.81,5.02),(.69,1.02,10.33),'9a805e')
 for j in range(70):
  x=rng.uniform(-23,23);y=rng.uniform(4,9)
  h=Kit()
  for a in range(5):h.box((rng.random()*.67,rng.random()*.5,.087+a*.065),(.46,.22,.176),rng.choice(['684134','765444','59524a']))
  k.add(h.data(),(x,y,0),rng.random()*pi)
 for i in range(-10,11):
  k.box((i*1.71,0,.002),(1.69,3.8,.021),'8a7662')
def route(k):
 village(k);rng=random.Random(10)
 for i in range(1,38):
  y=-i+1
  k.box((0,y,.09),(3.8,.99,.14),'897053')
  for sign in [-1,1]:
   k.box((sign*2,y,.39),(.25,.97,.85),'5c4535')
   if i%5==1:tree(k,sign*rng.uniform(4,13),y,4,rng,True)
def mates(r,t,side=0,count=5,typ=None,mode='wait',cut=0):
 for j in range(-count,count+1):
  if abs(j)<=cut:continue
  if r.cam.dist<10 and 60<abs(r.cam.az)<133 and j*r.cam.eye[0]>0:continue
  x=j*1.41;y=side+.25*sin(j*3.71)
  b=mode=='clap';m=mode=='work';voice=mode=='song'
  r.man((x,y,-1.65),(-.95 if j>0 else .95) if mode=='wait' else (pi if side==0 else 0),typ or ('uk' if side else 'winter'),j,
   left=4.55+.45*sin(t*14+j) if b else .91+.35*sin(t*2+j) if m else .12, right=4.55+.45*sin(t*14+j) if b else .8 if m else .39*voice,
   look=.52*sin(t*.71+j*5.21),lean=-.49-.23*sin(t*2+j) if m else -.075,pitch=.21*sin(2*t+j) if voice else -.14,shadow=False,lod=abs(j)>3)
def over(u):return Cam((0,u*42.,.18),7.3+29*sin(pi*u),-26+52*u,36+10*sin(pi*u),44)
def call(im,c,pos,when,t,colour=gold):
 p=c.px(pos);a=pulse(t,when,when+1.6,.21,.53)
 if not p or not a:return
 x,y,z=p;x=int(x);y=int(y)
 layer=im.copy()
 for j in range(3):
  radius=round(13+(t-when)*14+12*j)
  cv.ellipse(layer,(x,y),(radius,radius),-27,-43,43,colour,3,cv.LINE_AA)
 cv.addWeighted(im,a,layer,1-a,0,im)
class Line(Base):
 def __init__(s):
  super().__init__();s.kit('lights',nightlights)
  s.kit('meal',lambda k:k.lathe((0,0,0),[(.18,0),(.232,.28),(.24,.325)],'aea086'))
  s.kit('still',lambda k:(k.ball((0,0,.15),(.32,.79,.148),'625848'),k.ball((0,-.72,.13),.161,'716451')))
 def __call__(s,t):
  r=s.r;a,b=next((x,y) for x,y in RANGES if x<=t<y)
  if 578.3<t<580.82:
   s.setup(t,'dusk','village',village,578.3,580.82,(0,3,1.44,15,-18,31,37),(0,3,1.21,11,-7,26,37))
   group(r,t,5,2,typ='winter')
   im=r.finish();fade(im,t,578.32,580.82,'4 DAYS','IN THE VILLAGE');return im
  if a in (536,555,779):
   road=a!=536;day=a==779
   s.setup(t,'snow' if day else 'night' if road else 'dusk','path' if road else 'village',route if road else village,a,b,*(((0,-1,1,16,-32,37,38),(0,-14,1.1,10,19,17,38)) if a==555 else ((0,-11,1.1,13,-21,25,38),(0,-2,1.3,12,11,17,38)) if day else ((0,1.36,1.7,18,21,23,36),(0,0,1,7,-24,14,39))),fog=.022)
   if road:
    for j in range(10):
     y=(-15+(t-a)*1.59-j*1.35) if day else (2.6-(t-a)*1.58+j*1.39)
     if y>4:continue
     for i in [-1,1]:r.man((i*.59,y,.17 if y<1.46 else .018),pi if day else 0,'winter',j+i,step=t*6+j*.19,lean=-.16,lod=j>3)
   else:group(r,t,7,3,typ='winter')
   im=r.finish('snow' if day else '')
   fade(im,t,536,542,'MESSINES','EARLY DECEMBER');fade(im,t,553,560,'NIGHT RELIEF','MESSINES');fade(im,t,779,784.79,'23 DEC 1914','MESSINES');return im
  uk=a in (657,669,989);wet=.79 if a==669 else .41 if t<740 or 845<=t<856 else .13
  mode='rain';camera=None;side=42 if uk else 0;wx='';f=.032
  C=(0,side,-.45,5.4,71,22,38);D=(0,side,-.46,2.71,83,10,37)
  if a==545:mode='dusk';C=(0,0,-.33,9.3,44,35,37);D=(0,0,-.29,3.27,86,18,35)
  if a in (564,669):
   C=(0,side,-.84,2.85,86,21,38);D=(0,side,-.45,3.78,78,17,38);wx='rain'
  if a==574:mode='night';C=(.12,0,-.47,3.9,71,26,38);D=(0,0,-.53,8.28,38,38,38)
  if a in (582,624,975):camera=over(ramp(t,581.19,595.6))
  if a in (595,710,749):
   mode='mist' if a==595 else 'dusk';f=.005
   C=(0,21,0,78,-14,66,42);D=(0,21,0,67,6,77,44)
  if a==606:
   if t<613:C=(0,0,-.36,4.62,88,8,33);D=(0,0,-.33,2.74,84,5,33)
   else:side=42;uk=True;C=(0,42,-.33,3.25,94,5,36);D=(0,42,-.38,4.92,84,9,38)
  if a==619:
   mode='dusk' if t<625 else 'night';f=.017
   if t<625:camera=Cam((1,18,0),40,-61+3*(t-a),19,40)
   else:camera=over(ramp(t,624.3,633.5))
  if a==642:mode='night';C=(.08,0,-.22,3.29,-84,11,32);D=(0,0,-.33,2.31,-74,9,36)
  if a==657:mode='mist';C=(0,42,-.43,7.43,127,30,39);D=(0,42,-.429,3.48,92,19,37)
  if a==729:mode='dawn' if t<733 else 'night';camera=over(ramp(t,728.23,737.72))
  if a in (764,773,845,879,918):
   mode='dusk' if a in (764,773,845) else 'night'
   if (a==773 and t<776) or (a==845 and t<849) or 885<t<890 or 930<=t:
    C=(0,4,.34,8,-39,28,38);D=(0,4,.37,11,12,25,34)
   elif a==764:C=(0,13,1,16,-22,27,38);D=(0,6,.86,13,9,24,36)
   elif a==773:C=(0,5,.3,9,-11,28,39);D=(-1,6,.1,15,12,33,39)
   elif a==879:camera=over(ramp(t,879,885))
   elif a==918 and 924<=t<930:camera=Cam((0,19,.1),47,-17+(t-924)*4,30,38)
   if a==918 and t>=935:camera=Cam((0,0,-.28),3.55-(t-935)*.23,82,12,35)
  if a>=813 and a!=845:mode='night'
  if a==897:
   if 900<=t<904 or 910.9<t<913.3:side=42;uk=True
   C=(0,side,-.25,4.7,80,17,37);D=(0,side,-.36,4.28,100,14,36)
  if a==829: C=(0,0,-.5,2.67,-82,11,34);D=(0,0,-.33,4.43,-75,18,38)
  if a==971:
   if t>=975:side=42;uk=True;camera=over(ramp(t,974,979.1)) if t<979.1 else Cam((0,42,-.33),5.46-.49*(t-979),88,18,37)
   elif t>973:side=42;uk=True;C=(0,42,-.18,5,112,25,37);D=(0,42,-.18,7,87,27,38)
  if a==971 and t<975:
   C=(0,side,-.41,3.8,84,12,35);D=(0,side,-.46,4.76,90,16,36)
  if a==989:C=(0,42,-.44,6.1,96,23,38);D=(0,42,-.41,3.61,76,15,39)
  key='field'+str(wet)+str(t>740);s.kit(key,lambda k:ground(k,wet,t>740))
  s.c=c=camera or cam(C,D,(t-a)/(b-a))
  r.begin(t,c,mode,(-1.3 if t<642 or t>=652 and a!=829 else 1.3,side-.39,.36),fog=f if c.dist<45 else .005)
  r.put(key)
  if mode in ('dusk','night'):r.put('lights')
  if a in (773,845,879,918):
   for j in range(4):r.put('still',(-5+j*3,5.91+.77*sin(j),.02),.97*j)
  if a==764:
   for j in range(-3,4):r.man((j*1.31,13-(t-764)*1.51,.01),0,'uk',j,step=t*7+j,lean=-.28)
  if a in (574,729):r.put('meal',(.46,side+.25,-1.24))
  for team in [0,42]:
   if abs(team-c.target[1])>22 and c.dist<10 and 60<abs(c.az)<133:continue
   people='uk' if team else 'sax' if t>806 else 'winter'
   flag='clap' if a==971 else 'work' if a==845 else 'song' if a in (619,989) else 'wait'
   mates(r,t,team,12 if a in (595,710,749,619,729,582,879,971,918) else 5,people,flag,cut=1)
   if True:
    for i in [-1,1]:
     if 60<abs(c.az)<133 and i*c.eye[0]>0:continue
     r.man((i*1.69,.36*(i)+team,-1.65),-i*pi/2,people,i,look=.34*sin(t+i),pitch=-.11,left=4.55+.45*sin(t*14+i) if a==971 else .1,right=4.55+.45*sin(t*14+i) if a==971 else .14,shadow=False)
   officer=(813<=t<835 or 918<=t<939) and not team
   yaw=-pi*.41 if c.eye[0]<0 else pi*.41
   if a==642:yaw=1.24
   hand=pulse(t,897.33,900,.65,.53)*1.78+1.17*pulse(t,908,911,.4,.7)
   if a==918 and t>=935:hand=.86*ramp(t,936.5,938.6)
   r.man((0,team,-1.65),yaw,'off' if officer else people,seed=3,look=.39*sin(t*.98)+.39*ramp(t,a+2,a+4),pitch=-.22+.22*sin(t*1.24),left=4.55+.45*sin(t*14) if a==971 and t<975 else hand,right=4.55+.45*sin(t*14) if a==971 and t<975 else (.75 if a==574 else .16),lean=-.2 if a in (669,845) else -.04,shadow=False)
  im=r.finish(wx)
  if a in (595,710,749):
   for j in [0,42]:
    p1,p2=[c.px((x,j,.13)) for x in [-12,12]]
    tint=(239,174,79) if j==0 else (108,190,224)
    la=im.copy()
    for x in range(-13,14):
     px,py,_=c.px((x*1.41,j,.23))
     cv.circle(la,(round(px),round(py)),7,tint,-1,cv.LINE_AA)
    v=.69*pulse(t,a+.24,b-.24,.8,.69);cv.addWeighted(im,1-v,la,v,0,im)
  if mode in ['night','dusk'] and c.dist<15:glow(im,c,(2.37,side+.84,-.41),50,.65)
  if a in (595,710,749):
   for j,n in [(0,'GERMAN'),(42,'BRITISH')]:
    x,y,_=c.px((0,j,0));mini(im,(x,y+(33 if not j else -33)),n,1,gold if not j else white)
   if a==595:mini(im,(960,540),'< 100 M',ramp(t,597.72,598.58),gold,30)
  if a==619:
   for w in [620.22,622,623.67]:glow(im,c,(-8+4*(w-620),20,.5),140,pulse(t,w,w+.62,.14,.45))
   call(im,c,(0,42,.06),630.14,t)
  if a==897:
   for w in [898.12,900.74,909.44,911.19]:call(im,c,(0,side,-.03),w,t)
  for lo,hi,n,m in [(545.76,551,'JOSEF WENZL','2ND COMPANY'),(575.65,578.91,'3–4 DAYS','IN THE LINE'),(578.91,581.44,'4 DAYS','IN THE VILLAGE'),(658.87,664.82,'HENRY WILLIAMSON','19  /  LONDON'),(676.64,680.8,'50 HOURS','PLOEGSTEERT'),(764.36,768,'19 DEC 1914','ST. YVON'),(817.4,822.98,'KURT ZEHMISCH','24  /  LIEUTENANT'),(851.66,855.98,'24 DEC 1914','ST. YVON'),(903.93,908.7,'MÖCKEL','SAXONY'),(913.23,917.75,'MÖCKEL & HUSS','ST. YVON'),(992.87,997.75,'22:00','BRITISH LINE')]:fade(im,t,lo,hi,n,m)
  return im
if __name__=='__main__':shoot(Line(),RANGES)
