from welt import *
class Frost:
 def __init__(s):
  rng=random.Random(67);r=s.r=D.Renderer();k=Kit();matlight(r)
  r.env.update(sunDir=(.68,.7,.27),sunCol=(1.34,.88,.51),skyCol=(.33,.435,.62),fogCol=(.81,.71,.64),zenith=(.17,.29,.45))
  # Parallel lines as a schematic model on the two sides of the field
  snow='cecfc4';mud='524039'
  for xi in range(-120,120):
   for j in range(12):
    k.box((xi+0.5,2+j*4,-.15),(1,4,.3),rgb(snow)*rng.uniform(.975,1))

  for sign,y in [(-1,0),(1,48)]:
   for xi in range(-120,120):k.box((xi+.5,y+sign*116,-.15),(1,228,.30),snow)
   for xi in range(-120,120):k.box((xi+.5,y+sign,-1.23),(1,2.01,.26),mud)
   for i in range(-102,103):
    x=i*1.12
    for side in [0,2]:
     for j in range(3):k.box((x,y+sign*side,-.89+.33*j),(1.115,.13,.32),rgb('6f5340')*rng.uniform(.68,1.1))
     k.box((x-.46,y+sign*(.09 if side==0 else 1.91),-.47),(.11,.11,1.2),'493428')
     k.box((x,y+sign*side,.052),(1.12,.59,.109),mud)
     for b in range(2):
      h=rng.uniform(.14,.21);p=(x+b*.55,y+sign*side,.085+h*.5)
      k.ball(p,(.33,.29,h*.67),rgb('857662')*rng.uniform(.64,1.13),n=7)
      if rng.random()<.57:k.ball((p[0],p[1],p[2]+h*.48),(.27,.238,.033),snow,n=7)
    if abs(x)<14:
     for step in range(4):k.box((x+step*.28,y+sign,-1.075),(.239,1.19,.065),'68503c')
  for i in range(165):
   x=rng.uniform(-78,78);y=rng.uniform(1,47);rad=rng.uniform(.15,1.47)
   k.ball((x,y,-.021),(rad,.72*rad,.03),rgb('959489')*rng.uniform(.69,1.22),n=8)
  for i in range(128):
   x,y=rng.uniform(-80,80),rng.choice([rng.uniform(56,100),rng.uniform(-61,-13)])
   s0=rng.uniform(.4,1.4)
   k.rod((x,y,0),(x,y,3.8*s0),.116*s0,'3c3430',n=6)
   for j in range(5):
    u=rng.uniform(0,6.28);z=rng.uniform(1.3,3);q=(x+cos(u)*s0,y+sin(u)*s0,(z+1.4)*s0)
    k.rod((x,y,z*s0),q,.055*s0,'493a35',n=5)
    k.rod(q,(q[0]+sin(u)*s0*.5,q[1],q[2]+s0*.85),.024,'493a35',n=5)
  for i in range(23):
   x=rng.uniform(-96,92);y=rng.uniform(76,132)
   k.box((x,y,1.6),(6,4,3.2),'98654c')
   for d in [-1,1]:k.g.quads([[(x-3.3,y+d*2.35,3.2),(x+3.3,y+d*2.35,3.2),(x+3.3,y,5),(x-3.3,y,5)]],rgb('67534f'))
  # tiny distant figures
  for i in range(83):
   x=rng.uniform(-59,59);y=rng.choice([49,-1])
   if y<0 and abs(x)<6:continue
   z=rng.uniform(-1.06,-.77)
   k.lathe((x,y,z),[(.15,0),(.215,1.25),(.125,1.4)],'67523b' if y>0 else COAT,n=7)
   k.ball((x,y,z+1.54),.18,FACE,n=8);k.lathe((x,y,z+1.57),[(.19,0),(.183,.13)],'54422f' if y>0 else COAT,n=8)
  for x in [-4.6,-2.16,2.65,4.28]:
   p=Kit();man(p,turn=rng.uniform(-.24,.24));k.add(p.data(),(x,-.89,-1.04),pi+rng.uniform(-.24,.24))
  # Bare field trees, brush, cart ruts and churned slush
  for x0,y0 in [(-11,11),(15,29),(-30,25),(27,7),(-8,40),(38,38)]:
   k.rod((x0,y0,0),(x0+.38,y0,4.7),.135,'423631')
   for j in range(12):
    a=j*2.39;z0=rng.uniform(1,4);q=(x0+cos(a)*1.57,y0+sin(a)*1.3,z0+1.57)
    k.rod((x0+.17,y0,z0),q,.054,'372f2a')
    for b in [-1,1]:k.rod(q,(q[0]+b*.57,q[1]+.28,q[2]+rng.uniform(.36,1.2)),.022,'493b31')
  for j in range(470):
   x=rng.uniform(-68,68);y=rng.choice([rng.uniform(1,6),rng.uniform(42,47),rng.uniform(3,44)])
   for i in range(4):
    k.rod((x,y,.0),(x+rng.uniform(-.27,.27),y+rng.uniform(-.21,.21),rng.uniform(.09,.4)),.015,'776351',n=4)
  for y in [-3.6,51.4]:
   for i in range(-203,203):
    k.ball((i*.32,y+.33*sin(i*.27)+.14*(-1)**i,.005),(.165,.084,.013),'746557',n=6)
  # deform the long edges together without changing which side the cast stands on
  d=k.data();x=d[:,0];d[:,1]+=np.clip((abs(x)-5)/7,0,1)*(1.95*np.sin(x*.29)+.82*np.sin(x*.69))
  s.fixed=r.mesh(d);r.sonne([s.fixed],center=(0,10,0),radius=108,size=4096,soft=1.35)
  s.snow=A([[rng.uniform(-14,14),rng.uniform(-5,47),rng.uniform(0,11)] for i in range(650)])
 def frame(s,t):
  r=s.r;u=ramp(t,23.96,36.73)
  d=4.25*(26**u);c=Cam((0,-.8+23.4*u**3,.46-.19*u),d,-24+23*u,10+51*u,39)
  k=Kit();man(k,wave=.035*sin(2*t),turn=.25*sin(1.9*t))
  h=k.data()
  if not hasattr(s,'hero'):s.hero=r.mesh(h)
  else:r._vbo[id(s.hero[0])].write(h.tobytes())
  r.begin(c,fog=.014-.007*u)
  r.draw(s.fixed)
  r.draw(s.hero,M((0,-.88,-1.051),pi),glow=(.06,.032,.01))
  im=r.end(bloom=.45,thr=1.1,vig=.42).copy()
  q=s.snow.copy();q[:,2]=(q[:,2]-.63*t)%11;q[:,0]+=.2*(t-24)+.12*np.sin(q[:,1]+2*t)
  v=q@c.VP[:,:3].T+c.VP[:,3];v=v[v[:,3]>.3];px=v[:,:2]/v[:,3:4]*[960,-540]+[960,540]
  for (x,y),z in zip(px,v[:,3]):
   if 0<x<1920 and 0<y<1080:cv.circle(im,(int(x*16),int(y*16)),max(10,int(84/z)),(221,219,200),-1,cv.LINE_AA,4)
  stamp(im,'26 DEC 1914','TWO DAYS EARLIER',pulse(t,24.63,29,.46,.58))
  a=pulse(t,28,33.71,.59,.56)
  if a:
   x,y,d=c.px((0,-.88,.84));x,y=round(x),round(y)
   layer=im.copy();cv.circle(layer,(x,y),10,gold,-1,cv.LINE_AA)
   cv.line(layer,(x,y),(x+40,y-55),gold,3,cv.LINE_AA)
   tile=layer[y-103:y-54,x+37:x+253];img=Image.fromarray(np.uint8(tile*.1+[8,14,24]))
   ImageDraw.Draw(img).text((108,24),'WENZL',font=font(26),fill=gold,anchor='mm')
   tile[:]=np.asarray(img);cv.addWeighted(im,1-a,layer,a,0,im)
  for pos,name in [((0,-1,.7),'BAVARIANS'),((0,49,.7),'BRITISH')]:
   a=ramp(t,33.69,34.41)
   if a>0:
    x,y,_=c.px(pos); v=1 if pos[1]<0 else -1
    x=int(x); y=int(y)+v*57
    if y<25 or y>1055:continue
    tile=im[y-24:y+24,x-104:x+104];m=Image.fromarray(np.uint8(tile*.1+[8,14,24]));g=ImageDraw.Draw(m)
    g.text((104,24),name,font=font(25),fill=gold if v>0 else white,anchor='mm')
    cv.addWeighted(tile,1-a,np.asarray(m),a,0,tile)
  return im
if __name__=='__main__':main(Frost,[(728,1092,'frost')])
