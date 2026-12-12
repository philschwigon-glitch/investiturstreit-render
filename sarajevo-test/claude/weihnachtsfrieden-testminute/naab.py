"""Coordinates in metres east/north relative to 49.327 N, 12.109 E. Height datum 350 m."""
from welt import *
from scipy.interpolate import PchipInterpolator
from scipy.ndimage import gaussian_filter
import io
D.FS=D.FS.replace('uniform vec3 eye;', 'uniform sampler2D land; uniform int terrain; uniform vec3 eye;').replace('float fg =','''
 if(terrain==1)col*=texture(land,vec2(.5)+vp.xy/4096.).rgb;
 float fg =''')
MARK=A([-92.,369.]);F=A([.63,.777]);B=A([.777,-.63])
def loc(a,b):return MARK+a*F+b*B
def smooth(p):
 p=A(p);return PchipInterpolator(np.arange(len(p)),p)(np.linspace(0,len(p)-1,len(p)*9))
def skycam(t):
  u=ramp(t,35.22,41.59);v=1-(1-u)**1.1
  return Cam(mix([-231,263,18],[-90,371,15],v),1490*(.183**u),16+22*u,52-12*u,39)
class Valley:
 def __init__(s):
  rng=random.Random(93);rr=rng.uniform
  r=s.r=D.Renderer();matlight(r,True)
  r.env.update(sunDir=(-.83,-.35,.49),sunCol=(1.34,.93,.58),skyCol=(.44,.52,.62),fogCol=(.98,.8,.58))
  data=Path('../weihnachtsfrieden-1914/data/gelaende-schwandorf.npz')
  buf=data if data.exists() else io.BytesIO(subprocess.check_output(['git','show','HEAD:./'+str(data)]))
  z=gaussian_filter(np.load(buf)['z'],1)-350
  def h(x,y):
   i,j=x*.1+400,y*.1+400;a,b=int(i),int(j);u,v=i-a,j-b
   return float((z[b,a]*(1-u)+z[b,a+1]*u)*(1-v)+(z[b+1,a]*(1-u)+z[b+1,a+1]*u)*v)
  s.h=h
  grid=np.arange(-2040,2041,10);X,Y=np.meshgrid(grid,grid)
  P=np.stack([X,Y,z[196:605,196:605]],-1);g=Geo()
  g.quads(np.stack([P[:-1,:-1],P[:-1,1:],P[1:,1:],P[1:,:-1]],2),[1,1,1])
  s.surface=r.mesh(g)
  tex=np.full((4096,4096,3),[138,152,79],np.uint8)
  for i in range(-18,20):
   for j in range(-37,37):
    x,y=120*i+rr(-12,12),60*j+rr(-3,3)
    col=rng.choice(['909343','bc9e4a','77843e','7b9942','c8af60','a8ac54','b78943','818f48'])
    cv.fillConvexPoly(tex,np.int32(cv.boxPoints(((x+2048,y+2048),(rr(84,127),rr(32,58)),rr(-23,-9)))),tuple(rgb(col)*255))
  def line(p,w,c):cv.polylines(tex,[np.int32(A(p)+2048)],False,tuple(rgb(c)*255),w,cv.LINE_AA)
  rivers=[(smooth([(1770,1920),(680,1590),(380,1310),(158,1155),(7,1280),(-104,1180),(-23,912),(-121,700),(-327,538),(-608,414),(-915,461),(-1160,627),(-1280,538),(-1023,367),(-923,119),(-984,-166),(-1238,-501),(-917,-683),(-935,-1024),(-1220,-1791)]),59),
   (smooth([(276,1242),(241,1026),(79,812),(-95,594),(-206,484),(-376,410),(-557,408)]),22),
   (smooth([(-743,430),(-972,380),(-1040,458),(-1150,480)]),25)]
  for p,w in rivers:
   for dw,col in [(21,'637943'),(7,'a9a173'),(0,'437b89'),(-6,'356d85')]:line(p,w+dw,col)
  rail=smooth([(-1550,1330),(-1260,820),(-879,432),(-635,251),(-412,-72),(-338,-451),(-218,-990),(-120,-2000)])
  for d,c in [(15,'74604c'),(9,'3e3933'),(4,'a99e89')]:line(rail,d,c)
  for i in range(6):line([(-449+i*6,-176),(-416+i*6,-54),(-374+i*6,39)],4,'574738')
  market=[loc(-87,0),loc(106,0)]
  cv.fillConvexPoly(tex,np.int32(A([loc(-79,-24),loc(105,-8),loc(105,8),loc(-79,25)])+2048),(192,161,123))
  streets=[market,[(-1080,1520),(-629,958),(-486,740),(-370,567),(-226,389),loc(-60,0)],[loc(-78,0),(-164,155),(-159,35),(-112,-226),(-66,-591),(-137,-950)], [(-376,-65),(-278,56),(-209,182),loc(-78,0)], [(-311,380),(-256,256),(-158,155),(-35,153)], [(-350,316),(-265,164),(-172,94),(-18,61)], [(-394,256),(-330,171),(-292,69),(-218,-101),(-125,-168)], [(-313,391),(-211,431),(-89,488),(-40,536)], [(-220,388),(-193,413),(-94,476)], [(-273,71),(-161,34),(-29,13)], [loc(-38,6),(-92,235),(-38,173)], [(-349,208),(-232,268),(-180,338),(-85,421),(-44,468)], [(-108,-216),(2,-474),(197,-688),(461,-870),(1380,-1042)], [(-387,15),(-320,-163),(-332,-476)]]
  streets.extend([[(-344,362),(-292,332),(-242,323),(-154,245),(-52,194)],[(-349,287),(-283,263),(-220,207),(-150,180)],[(-340,148),(-273,198),(-202,350),(-169,418)],[(-367,24),(-264,4),(-122,6),(-39,35)],[(-40,65),(-21,162),(-24,262),(11,346),(-33,411)], [(-148,282),(-73,324),(-3,411),(-34,472)], [(-190,236),(-224,125),(-207,22),(-246,-92)], [(-270,67),(-263,140),(-122,267),(-13,348)], [(-158,365),(-99,436),(-53,485)], [(-548,570),(-439,670),(-299,828)], [(-115,-168),(-210,-83),(-314,-50)]])
  for road in streets:line(road,9,'b8996b')
  k=Kit()
  for a,b,w in [((-449,663),(-256,426),9),((-986,538),(-765,349),10)]:
   k.rod((*a,8.7),(*b,8.7),w*.47,'79634e',n=6)
   for t in np.arange(.06,1,.085):
    x,y=mix(a,b,t);k.box((x,y,5.6),(5,5,8),'82755e')
  occupied=np.zeros((4096,4096),np.uint8)
  for p,w in rivers:cv.polylines(occupied,[np.int32(p+2048)],False,1,w+11)
  for p in streets:cv.polylines(occupied,[np.int32(A(p)+2048)],False,1,13)
  def home(x,y,ang,w,d,h0,c=None):
   a=Kit();e=w*rr(.32,.54);color=rgb(c or rng.choice(['eac59a','e9d8b7','e1b076','c8a47a','cda687','dad4bc']))
   roof=rgb(rng.choice(['953a25','7b3323','ac5131','9e492d','774238','803023']))
   a.box((0,0,h0*.5-2),(w,d,h0+4),color)
   for j in [-1,1]:
    a.g.quads([[(0,-d*.52,h0+e),(j*w*.53,-d*.52,h0),(j*w*.53,d*.52,h0),(0,d*.52,h0+e)]],roof)
    a.g.tris([[(0,j*d/2,h0+e),(-w*.5,j*d/2,h0),(w*.5,j*d/2,h0)]],color)
    if abs(x+100)+abs(y-365)<235:
     for o in [-.29,0,.29]:
      for z0 in [2,5.4]:a.box((o*w,j*d*.5,z0),(1.2,.18,1.71),'57483c')
   if d>9:a.box((w*.22,d*.22,h0+e*.72),(1.1,1.12,3.8),'b98966')
   k.add(a.data(),(x,y,h(x,y)),ang)
   cv.ellipse(tex,(round(x)+2048,round(y)+2048),(int(w),int(d*.9)),-ang*57.3,0,360,(139,117,86),-1)
   cv.circle(occupied,(int(x+2048),int(y+2048)),int(w*.89),1,-1)
  for i in range(18):
   for side in [-1,1]:
    t=i*9.5-72;x,y=loc(t,side*(22-.088*t))
    home(x,y,-.68+side*.087,9.3,14,rr(6.7,10.6))
  cv.fillConvexPoly(occupied,np.int32(A([loc(-79,-24),loc(105,-8),loc(105,8),loc(-79,25)])+2048),1)
  for road in streets[1:]:
   for a,b in zip(road,road[1:]):
    v=A(b)-a;L=np.linalg.norm(v);d=v/L
    for side in [-1,1]:
     for dist in np.arange(6,L,12):
      x,y=A(a)+d*dist+side*rr(12,15)*A([d[1],-d[0]])
      if occupied[int(y+2048),int(x+2048)] or h(x,y)>37 or (abs(x+155)+abs(y-275)>415 and rr(0,1)<.64):continue
      home(x,y,math.atan2(d[1],d[0])+rr(-.064,.064),rr(7,11),rr(9,15),rr(5.2,9.7))
  for j in range(670):
   x=rr(-436,54);y=rr(-238,482)
   if (x+173)**2/210**2+(y-180)**2/302**2>1.12 or occupied[round(y)+2048,round(x)+2048] or h(x,y)>36:continue
   if rr(0,1)<.27: continue
   home(x,y,rng.choice([-.68,.49,-.33,.16])+rr(-.12,.12),rr(5,8),rr(6,10),rr(3,5))
  for j in range(32):
   x=rr(-54,50);y=rr(254,408)
   if not occupied[round(y)+2048,round(x)+2048] and math.hypot(x-16,y-350)>17:home(x,y,-.55,7,9,5)
  home(-383,-66,-.32,15,56,10,'dcb078')
  for i in range(6):home(-404+i*16,-235+i*3,-.24,11,29,6)
  x,y=loc(93,0);H=h(x,y);s.jak=(x,y,H+40)
  home(-22,457,-1.23,18,37,15,'e8c89f')
  for x,y,z0,d,col in [(x,y,32,8,'414239'),(16,350,18,8,'983b23')]:
   Z=h(x,y);k.box((x,y,Z+z0*.5-2),(d,d,z0+4),'f2d6a5')
   k.lathe((x,y,Z+z0),[(6.3,0),(4,2),(.18,17 if z0>25 else 8)],col,n=8 if z0>25 else 4)
   for q in [.64,.96]:k.box((x,y,Z+z0*q),(d+.8,d+.8,.84),'f8eaca')
   for j in [-1,1]:k.box((x+j*1.6,y-4,Z+z0*.83),(1.54,.28,4),'47382b')
  s.cast=k.mesh(r)
  tree=Kit();tree.lathe((0,0,0),[(.61,-2),(3.3,3.1),(2.6,6),(.6,9.8)],'465a29',n=5)
  ins=[]
  for pts,w in rivers[:2]:
   for _ in range(520):
    idx=rng.randrange(len(pts)-1);p=pts[idx];q=pts[idx+1];v=q-p
    x,y=mix(p,q,rr(0,1))+rng.choice([-1,1])*A([v[1],-v[0]])/np.linalg.norm(v)*rr(.55*w+5,.55*w+14)
    if occupied[int(y+2048),int(x+2048)]:continue
    ins.append([x,y,h(x,y),rr(.48,1.02),.97,1.18,.74])
  for j in range(7700):
   x,y=rr(-485,200),rr(-194,624)
   if occupied[int(y+2048),int(x+2048)] or h(x,y)<5 or rng.random()>.34:continue
   ins.append([x,y,h(x,y),rr(.48,1.16),1,1.16,.83])
  for j in range(68000):
   x=rr(-1620,1700);y=rr(-1170,1970);a=h(x,y)
   if occupied[int(y+2048),int(x+2048)] or a<5 or (a<43+12*sin(.014*y)+9*sin(.015*x) and rr(0,1)>.075):continue
   u=rr(.68,1.5);l=rr(.64,1.26);ins.append([x,y,a,u,l,l,rr(.71,1.18)])
   cv.circle(tex,(int(x+2048),int(y+2048)),int(5*u),(78,98,44),-1)
  s.trees=r.mesh(tree.data(),ins)
  s.tex=r.ctx.texture((4096,4096),3,tex.tobytes());s.tex.build_mipmaps();r.prog['land'].value=7
  r.sonne([s.cast,s.surface],center=(-155,303,18),radius=655,size=4096,soft=1.5)
 def frame(s,t):
  c=skycam(t)
  r=s.r;r.begin(c,fog=.00029);s.tex.use(7);r.prog['terrain'].value=1;r.draw(s.surface);r.prog['terrain'].value=0
  r.draw(s.cast);r.draw(s.trees)
  im=r.end(bloom=.36,thr=1.11,vig=.42).copy()
  for pt,name,dx,dy in [((-455,458,5),'NAAB',-59,-78),(s.jak,'ST. JAKOB',-113,-86),((16,350,s.h(16,350)+23),'BLASTURM',125,-70)]:
   a=pulse(t,36.38,38.48,.52,.46)
   if a<.002:continue
   x,y,_=c.px(pt);x,y=round(x),round(y);xx,yy=x+dx,y+dy
   if not (115<xx<1805 and 35<yy<1045):continue
   m=im.copy();cv.line(m,(x,y),(xx,yy),white,2,cv.LINE_AA);cv.circle(m,(x,y),6,gold,-1,cv.LINE_AA)
   tile=m[yy-22:yy+22,xx-98:xx+98];p=Image.fromarray(np.uint8(tile*.14+[7,13,22]))
   ImageDraw.Draw(p).text((98,22),name,font=font(25),fill=white,anchor='mm');tile[:]=np.asarray(p);cv.addWeighted(im,1-a,m,a,0,im)
  stamp(im,'SCHWANDORF','BAVARIA',pulse(t,35.96,40.46,.5,.5))
  return im
if __name__=='__main__':main(Valley,[(1068,1231,'valley')])
