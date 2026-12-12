from buehne import *
def floor(k,c='88715b',z=0):k.box((0,0,z-.151),(700,700,.302),c)
def house(k,x,y,h,c,w=6,ruin=False,lit=False):
 a=w*.5;d=2.8
 k.box((x,y,h*.5),(w,2*d,h),c)
 k.box((x,y-d,h-.2),(w+.2,.27,.25),'dbc099')
 if not ruin:
  for z in [.26,h-.48]:
   k.box((x,y-d-.09,z),(w,.18,.16),'b69471')
  for sign in (-1,1):
   for j in range(int(h/2.5)):
    for i in [-1,1]:
     k.box((x+sign*(a+.017),y+i*1.35,1.48+2.52*j),(.058,.95,1.55),'293239')
  k.box((x,y,h+2.4),(w+.34,.23,.17),'71382b')
  k.box((x+1,y+.3,h+3.5),(.74,.67,.24),'623925')
  for b in (-1,1):
   k.g.quads([[(x-a-.13,y+b*3,h),(x+a+.13,y+b*3,h),(x+a+.13,y,h+2.4),(x-a-.13,y,h+2.4)]],rgb('873e2d'))
   k.g.tris([[(x+b*a,y-d,h),(x+b*a,y+d,h),(x+b*a,y,h+2.4)]],rgb(c))
  k.box((x+1,y+.3,h+1.9),(.62,.54,3.3),'824633')
 else:
  for i in range(5):k.box((x-a+.39+i*w*.2,y-d,h),(.74,.37,.72+.63*sin(i*3+x)),'654334')
 for j in range(int(h/2.5)):
  for l in [-1,0,1]:
   p=x+l*w*.312;z=1.46+j*2.52
   if j==0 and l==0:
    k.box((p,y-d-.11,1.14),(1.22,.23,2.28),'45342b')
    for b in (-1,1):k.box((p+b*.649,y-d-.16,1.17),(.11,.23,2.38),'d2b289')
    k.box((p,y-d-.21,2.36),(1.54,.28,.16),'cab097')
    k.box((p,y-d-.21,.116),(1.57,.79,.23),'99816a')
    k.box((p,y-d-.24,1.94),(.98,.069,.34),'2b323a')
    k.ball((p+.41,y-d-.274,1.03),.05,'e4ae58',n=5)
    continue
   k.box((p,y-d-.062,z),(1.18,.15,1.78),'d4b992' if not ruin else '544034')
   k.box((p,y-d-.148,z-.9),(1.34,.33,.109),'d4bc98')
   if not ruin and int(abs(x)*2)%3==1:
    for side in (-1,1):k.box((p+side*.8,y-d-.088,z),(.41,.104,1.73),'435752')
   glowing=lit and (int(x+j+l)%3!=0)
   k.box((p,y-d-.15,z),(.94,.07,1.57),'fdab49' if glowing else '243543',.69 if glowing else 0)
   k.box((p,y-d-.21,z),(.069,.07,1.6),'655449')
   k.box((p,y-d-.216,z+.15),(1,.075,.078),'655449')
def tree(k,x,y,h,rng,bare=False):
 k.rod((x,y,0),(x+.11,y,h*.82),.037*h,'4a382c',n=6)
 for i in range(5):
  a=i*2.41;q=(x+h*.24*cos(a),y+h*.19*sin(a),h*rng.uniform(.63,.98))
  k.rod((x,y,h*.37),q,h*.015,'493933',n=5)
  if bare:
   for j in [-1,1]:k.rod(q,(q[0]+j*.106*h,q[1]+.067*h,q[2]+h*.22),h*.006,'44362b',n=4)
  else:k.lathe(q,[(.052*h,-.27*h),(.197*h,-.049*h),(.146*h,.126*h),(.02*h,.228*h)],rng.choice(['696b32','717738','545f30','838143']),n=6)
def lamp(k,x,y,z=0):
 k.lathe((x,y,z),[(.15,0),(.15,.43),(.057,.61),(.057,3.12),(.23,3.2)],'2e2925',n=8)
 k.lathe((x,y,z+3.2),[(.17,0),(.234,.345)],'ffc475',.72,n=6)
 k.lathe((x,y,z+3.54),[(.32,0),(.031,.22)],'393125',n=6)
def bench(k,x,y,h=.86,w=2,d=1):
 k.box((x,y,h-.05),(w,d,.10),'865335')
 for i in [-1,1]:
  for j in [-1,1]:k.box((x+i*(w*.5-.11),y+j*(d*.5-.09),h*.5),(.087,.087,h),'573426')
def candle(k,x,y,z):
 k.lathe((x,y,z),[(.081,0),(.074,.042),(.053,.055)],'ad7f3f')
 k.lathe((x,y,z+.055),[(.032,0),(.032,.21)],'eecb89',.21)
 k.lathe((x,y,z+.265),[(.023,0),(.029,.032),(.003,.101)],'ffae39',1.8,n=7)
def glow(im,c,pt,radius=45,energy=1):
 a=c.px(pt)
 if not a:return
 x,y,z=a;x=round(x);y=round(y);r=int(radius*1.5)
 l=max(0,x-r);u=max(0,y-r);b=min(H,y+r);d=min(W,x+r)
 if l>=d or u>=b:return
 yy,xx=np.mgrid[u:b,l:d];a=((xx-x)**2+(yy-y)**2)/r**2
 tile=im[u:b,l:d];cv.add(tile,np.uint8(np.clip((np.exp(-5*a)*.28+np.exp(-48*a)*.47)[:,:,None]*[250,154,47]*energy,0,255)),tile)
def tag(im,c,pt,txt,opacity=1,dx=76,dy=-75):
 if opacity<.01:return
 a=c.px(pt)
 if a is None:return
 x,y,_=a;x=round(x);y=round(y)
 if not (0<x<W and 0<y<H and 107<x+dx<W-107 and 25<y+dy<H-25):return
 m=im.copy();cv.line(m,(x,y),(x+dx,y+dy),gold,2,cv.LINE_AA);cv.circle(m,(x,y),5,gold,-1,cv.LINE_AA);mini(m,(x+dx,y+dy),txt,1,gold,19)
 cv.addWeighted(im,1-opacity,m,opacity,0,im)
def yard(k,ruin=False,lit=False):
 rng=random.Random(44);floor(k,'86715e' if not ruin else '584b43')
 for j in range(-6,7):house(k,j*6.3,12,rng.choice([5.5,8,8.5]),rng.choice(['d6aa73','ae724d','bc906c','c7965c']) if not ruin else '695042',6.26,ruin,lit)
 for x in [-9.9,9.9]:
  for j in range(5):
   b=Kit();house(b,0,0,8,rng.choice(['ab774f','b08a69','d2b58a']) if not ruin else '705349',6.3,ruin,lit)
   k.add(b.data(),(x*1.29,6-j*6.35,0),-math.copysign(pi/2,x))
  lamp(k,x*.78,3);lamp(k,x*.78,-6)
 for b in (-1,1):
  k.box((b*8.98,-6,.07),(1.85,29,.14),'a48d72')
  for i in range(-14,7):k.box((b*8.05,i*1.41,.09),(.22,1.394,.18),'ad987c')
 for z in range(0):
  y=-15+z*1.12;k.box((0,y,.003),(19,.027,.008),'655445')
 for j in [-1,1]:
  tree(k,j*6,5.8,5.2,rng,ruin)
  for n in range(4):k.box((j*(5+.33*n),6,.32),(.32,.68,.64),'93643d')
 if ruin:
  for j in range(125):
   x=rng.uniform(-12,12);y=rng.uniform(4.3,9)
   k.box((x,y,.17),(.57,.48,rng.uniform(.16,.76)),rng.choice(['684134','765444','59524a']))
def lanes(k,bare=False):
 rng=random.Random(91);floor(k,'827c50' if not bare else '6b6053')
 k.box((0,0,-.045),(300,5,.11),'987c60' if not bare else '75624f')
 for i in range(32):
  x=i*4-64;y=rng.uniform(5,15)
  if i%3==0:house(k,x,y+14,rng.choice([3.8,5.5]),'bc986c',6,bare,bare)
  if i%2:tree(k,x,y,rng.uniform(3.2,6),rng,bare)
 for i in range(-30,31):
  k.box((i*1.31,3.31,.45),(.115,.13,.90),'49372b')
 for z in [.26,.68]:k.box((0,3.3,z),(81,.084,.085),'72533a')
def group(s,t,w=7,n=4,typ='de',x=0,y=0,space=1.09,yaw=0,walk=0,z=.012):
 for j in range(n):
  for i in range(w):
   seed=1+i+j*w
   s.man((x+(i-(w-1)/2)*space,y+j*1.26,z),yaw,typ,seed,step=t*6+seed*.12 if walk else None,look=.119*sin(seed+t)+.28*pulse(t%7,1+.33*(seed%7),4+.33*(seed%7),.7,.6)*cos(seed*2.35),lod=j>2 or abs(i-w/2)>4)
class Base:
 def __init__(s):s.r=Studio()
 def kit(s,name,fn):
  if name not in s.r.pool:
   k=Kit();fn(k);s.r.store(name,k)
 def setup(s,t,env,model,fn,start,end,C,D,light=(-1.5,-1,2.4),fog=None):
  s.kit(model,fn);u=min(1,max(0,(t-start)/(end-start)));s.c=cam(C,D,u);s.r.begin(t,s.c,env,light,fog);s.r.put(model)
