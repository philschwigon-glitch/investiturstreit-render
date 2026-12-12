from welt import *
D.SKY_FS=D.SKY_FS.replace('f = vec4(col * amount','''float dd=length(d-normalize(vec3(-.26,1.,.049)));
 col+=vec3(1.,.58,.22)*(.65*exp(-dd*8.)+.45*exp(-dd*19.));
 f = vec4(col * amount''')
D.FS=D.FS.replace('float fg =','''
 if(abs(vp.z)<.001){
  vec2 q=vp.xy;
  float n=sin(q.x*.74+sin(q.y*.53)*3.)+cos(q.y*1.1+sin(q.x*.51)*2.)+.5*sin(q.y*4.+q.x*1.89)+.14*sin(q.x*13.-q.y*9.);
  float soil=1.-smoothstep(1.,4.7, min(abs(q.y),abs(q.y-48.))+.72*n);
  col*=mix(vec3(.81,.88,.97),vec3(.99,1.,1.),smoothstep(-2.,1.4,n))*(1.-soil*.48);
 }
 float fg =''')
class Frost:
 def __init__(s):
  rng=random.Random(67);r=s.r=D.Renderer();k=Kit();matlight(r)
  r.env.update(sunDir=(-.91,-.36,.21),sunCol=(1.32,.81,.46),skyCol=(.29,.418,.65),fogCol=(.92,.675,.49),zenith=(.17,.29,.45))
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
  # broken orchard hedge and a winding farm track
  for i in range(-134,135):
   x=.47*i;y=17+x*.26+1.35*sin(.21*x)
   for j in [-1,1]:
    if rng.random()<.84:k.ball((x,y+j*.63,.004),(.31,.123,.009),rng.choice(['98918a','a6a399','ada69a']),n=6)
   if not -8<x<4 and rng.random()<.74:
    h=rng.uniform(.31,1.18);k.rod((x,y+2,0),(x+.07,y+2,h),.043,'5f493e',n=5)
    for j in range(3):k.rod((x,y+2,h*.33),(x+rng.uniform(-.48,.48),y+2+rng.uniform(-.25,.25),h*rng.uniform(.5,1.4)),.023,'614d40',n=5)
  for j in range(29):
   x=rng.uniform(-34,34);y=rng.uniform(2,46);r0=rng.uniform(.55,1.95)
   for radius,z,color in [(1,.041,'bcb8b1'),(.78,.069,'8d8174'),(.62,.088,'51443c'),(.46,.104,'726c66')]:
    k.ball((x+.14*radius*cos(y),y+.21*radius*sin(x),.0),(radius*r0,radius*r0*(.73+.16*sin(x)),z),color,n=8)
  for x,y in [(-3.85,8.5),(7.7,15),(-18,24),(12,37)]:
   p=(x+.14,y,3.8);k.rod((x,y,0),p,.17,'382e2a')
   for j in range(6):
    a=j*2.39;end=(x+1.4*cos(a),y+sin(a),rng.uniform(4.5,6.6))
    k.rod((x+.1,y,2.4+j*.22),end,.078,'463a36')
    for b in range(5):
     v=mix((x+.1,y,2.4+j*.22),end,.32+.148*b);tip=v+[cos(a+b)*.69,sin(a-b)*.66,.97]
     k.rod(v,tip,.027,'523e33',n=5)
     for l in [-1,1]:k.rod(tip,tip+[.33*l,.13,.43],.012,'55443d',n=4)
  # deform the long edges together without changing which side the cast stands on
  d=k.data();x=d[:,0];d[:,1]+=np.clip((abs(x)-5)/7,0,1)*(1.44*np.sin(x*.29+d[:,1]*.031)+1.15*np.sin(x*.13)+.58*np.sin(x*.65+d[:,1]*.072))
  s.fixed=r.mesh(d);r.sonne([s.fixed],center=(0,10,0),radius=108,size=4096,soft=1.35)
  s.snow=A([[rng.uniform(-14,14),rng.uniform(-5,47),rng.uniform(0,11)] for i in range(220)])
 def frame(s,t):
  r=s.r;u=ramp(t,24.45,35.86)
  d=2.56*(46**u);c=Cam((0,-.8+23.4*u**3,.515-.19*u),d,-8+7*u,5+60*u,39)
  k=Kit();man(k,wave=.062*sin(1.7*t),turn=.05-.74*ramp(t,25,26.24)+.62*ramp(t,26.7,28.46))
  k.lathe((0,0,1.39),[(.168,0),(.194,.041),(.18,.091)],'795242')
  for x in [-.135,.135]:
   k.rod((x,.137,.99),(-x,.177,1.382),.022,'49362b')
  k.box((0,.215,1.123),(.308,.133,.216),'5f5345')
  k.box((0,.216,1.204),(.319,.15,.058),'807564')
  for x in [-.106,.106]:k.box((x,.3,1.16),(.025,.01,.129),'3c2a20')
  h=k.data()
  if not hasattr(s,'hero'):s.hero=r.mesh(h)
  else:r._vbo[id(s.hero[0])].write(h.tobytes())
  r.begin(c,fog=.011-.0076*u)
  r.draw(s.fixed)
  r.draw(s.hero,M((0,-.88,-1.051),pi),glow=(.06,.032,.01))
  im=r.end(bloom=.65,thr=1.1,vig=.42).copy()
  q=s.snow.copy();q[:,2]=(q[:,2]-.63*t)%11;q[:,0]+=.2*(t-24)+.12*np.sin(q[:,1]+2*t)
  v=q@c.VP[:,:3].T+c.VP[:,3];v=v[v[:,3]>.3];px=v[:,:2]/v[:,3:4]*[960,-540]+[960,540]
  for (x,y),z in zip(px,v[:,3]):
   if 0<x<1920 and 0<y<1080 and z>1.3:cv.circle(im,(int(x*16),int(y*16)),max(9,int(54/z)),(221,219,200),-1,cv.LINE_AA,4)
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
