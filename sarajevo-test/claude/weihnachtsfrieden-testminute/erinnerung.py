from kulisse import *
from stellung import village
RANGES=[(633,642),(665,669),(681,710),(719,729),(737,744),(785,807),(823,829),(835,845),(856,879),(890,897),(983,989)]
def table(k):
 floor(k,'523829')
 for i in range(-10,11):
  k.box((i*.48,2.4,1.66),(.473,.19,3.32),['61432e','724f34','563927'][i%3])
 for i in [-1,1]:
  k.box((i*1.72,2.2,1.67),(.19,.32,3.34),'392d26')
  k.box((i*1.16,.22,.33),(.106,1.54,.66),'4a301d')
 for j in range(10):k.box((0,-.8+.161*j,.766),(3.38,.157,.128),rgb('8d5b39')*(.92+.08*sin(j*4)))
 for i in range(5):k.box((.92,.17,.854+i*.026),(.68,.53,.025),'dfbb80')
 k.box((.92,.17,1.003),(.06,.559,.034),LEA)
 k.box((.92,.17,1.008),(.707,.062,.025),LEA)
 k.lathe((-.96,.31,.827),[(.125,0),(.125,.098),(.067,.137),(.067,.184)],'27282b')
 k.rod((-.85,-.54,.852),(-.58,.22,.852),.017,'36332e')
 for i in range(3):
  b=Kit();b.box((0,0,0),(.46,.252,.007),'ccaa74')
  for j in [-1,1]:b.rod((j*.221,.115,.004),(0,-.041,.004),.003,'8c6543',n=4)
  b.lathe((0,-.047,.005),[(.034,0),(.031,.01)],'912923',n=10)
  k.add(b.data(),(-.923,.574,.846+i*.013),.3-.13*i)
 k.lathe((-.96,.31,1.008),[(.067,0),(.067,.017),(.036,.017)],'b38443')
 k.lathe((-.96,.31,1.023),[(.034,0),(.034,.004)],'14131c')
 k.rod((-.59,.19,.852),(-.556,.292,.852),.012,'cd9c4a')
 candle(k,-.779,-.211,.833)
 k.lathe((1.13,-.442,.836),[(.139,0),(.14,.223),(.133,.229),(.112,.195)],'768185')
 k.lathe((1.13,-.442,1.048),[(.114,0),(.114,.004)],'2b201a')
def medal(k):
 k.box((0,0,.848),(.73,.97,.033),'5b2524')
 k.box((0,0,.873),(.689,.918,.021),'3c2829')
 k.box((0,.199,.898),(.19,.434,.02),'25242a')
 for a in [-1,1]:k.box((a*.064,.199,.912),(.032,.435,.008),'e9e4da')
 for i in range(4):
  for j in range(2):
   x=Kit();w=.145-j*.025;L=.224-j*.017;z=.913+j*.01
   x.g.quads([[(-.056,0,z),(.056,0,z),(w,L,z),(-w,L,z)]],rgb('e5d7af' if not j else '211d20'));k.add(x.data(),(0,-.133,0),i*pi/2)
def parcel(k):
 k.box((0,0,0),(.52,.38,.31),'bd8a52')
 k.box((0,0,0),(.058,.402,.33),'9a412b');k.box((0,0,0),(.532,.053,.335),'973b25')
def presents(k):
 bench(k,0,0,.821,3.75,1.05)
 for i in range(9):
  x=-.82+i%3*.19;y=-.13+i//3*.174+.03*cos(i)
  k.ball((x,y,.919),.091,['ab3422','af4422','cb8932'][i%3],n=10)
  k.rod((x,y,.99),(x+.017,y,1.049),.008,LEA,n=5)
 for j in range(3):k.box((-.04,.24,.857+j*.059),(.321,.212,.049),'87431f')
 for i in range(18):k.ball((-.24+i%6*.099,-.423+i//6*.094,.862),(.049,.041,.039),'bc8953',n=6)
 for i in range(5):k.box((.79,.21,.853+.053*i),(.429,.261,.052),'95522c')
 k.ball((.92,-.22,.943),(.409,.199,.132),'d89a57')
 k.ball((.92,-.22,.996),(.36,.178,.102),'ffe6be')
 for i in [-1,1]:candle(k,i*1.46,0,.823)
def tannenbaum(k):
 k.rod((0,0,0),(0,0,3.7),.12,'674323')
 for j in range(6):
  z=.5+.46*j;a=1.27-j*.163
  k.lathe((0,0,z),[(a,0),(.047,1.47-j*.085)],['234630','2f5b39','385931'][j%3],n=12)
  for i in range(17):
   th=i*2*pi/17+j*.32
   for sign in (-1,1):
    x,y=cos(th+sign*.057),sin(th+sign*.057)
    k.rod((x*a*.37,y*a*.37,z+.57),(x*a*1.04,y*a*1.04,z+.018*cos(i*4)),.048*a,'31583f' if i%2 else '2b5038',n=4)
  for i in range(9):
   t=i*2*pi/9+j*.63;x=a*.94*cos(t);y=a*.94*sin(t)
   k.ball((x,y,z+.089),.066,'ffb94b' if i%2 else 'b3391d',.87 if i%2 else .21,n=6)
 for i in range(8):
  a=i*pi/4;k.rod((0,0,3.96),(.27*sin(a),0,3.96+.27*cos(a)),.044,'ffb535',1.06)
def gifts(k):
 for j in range(-7,8):
  k.box((j*.65,2.5,.87),(.641,.19,1.74),'644332' if j%2 else '78513a')
  k.box((j*.65,2.5,1.82),(.638,.39,.255),'836949')
 floor(k,'45372d')
 for x in [-3.6,3.6]:k.box((x,.68,.99),(.236,4.7,1.98),'6a4e39')
 presents(k)
@lru_cache(None)
def page(name,sub,kind):
 p=Image.new('RGB',(800,1060),(236,211,162));d=ImageDraw.Draw(p);ink=(70,47,37)
 script='/usr/share/fonts/opentype/urw-base35/Z003-MediumItalic.otf';serif='/usr/share/fonts/truetype/artifacts/playfair-display/PlayfairDisplay_700Bold.ttf'
 def write(y,st,n,face=serif,col=ink):
  while True:
   f=ImageFont.truetype(face,n)
   if f.getlength(st)<688 or n<25:break
   n-=2
  d.text((400,y),st,font=f,anchor='mm',fill=col)
 if kind==1:
  d.rectangle((19,22,780,1040),outline=ink,width=4);d.line((71,96,731,96),fill=ink,width=4)
  write(171,name,83);d.line((71,253,731,253),fill=ink,width=4);write(312,sub,50)
 elif kind==2:
  p.paste((72,56,53),(0,0,800,1060));d.rectangle((27,27,773,1033),outline=(189,145,85),width=7)
  d.rectangle((57,266,743,624),fill=(234,207,160));write(383,name,81);write(507,sub,55,script);return np.asarray(p)
 elif kind==3:
  write(116,name,66,script);write(224,sub,52,script)
  for i in range(4):
   x=121+164*i;z=583+46*sin(i);d.ellipse((x-47,z-172,x+47,z-62),outline=ink,width=5)
   d.line([(x-65,z-152),(x+59,z-152),(x+40,z-196),(x-57,z-192),(x-65,z-152)],fill=ink,width=6)
   d.line([(x-69,z+158),(x-56,z-43),(x-26,z-66),(x+42,z-58),(x+58,z+140)],fill=ink,width=6)
   for e in [-1,1]:d.ellipse((x+e*16-4,z-127,x+e*16+3,z-118),fill=ink)
   for side in (-1,1):
    d.line([(x+side*44,z-42),(x+side*62,z+6),(x+side*21,z+55)],fill=ink,width=4)
    d.line([(x+side*14,z-59),(x,z-28),(x+side*28,z+8)],fill=ink,width=3)
    for l in range(9):d.line([(x+side*(45-l*2),z+67+l*8),(x+side*55,z+50+l*8)],fill=ink,width=2)
   for l in range(4):d.ellipse((x-3,z+20*l,x+3,z+20*l+6),fill=ink)
  for i in range(6):d.line([(67,718+27*i),(726,766+21*i)],fill=ink,width=4)
  for i in range(11):
   x=54+64*i;d.line([(x,712),(x+33,922),(x+56,906)],fill=ink,width=3)
  return np.asarray(p)
 else:
  write(143,name,81,script);write(254,sub,62,script)
 rng=random.Random(44)
 for i in range(13):
  x=84;y=417+i*40
  for j in range(rng.randint(6,10)):
   w=rng.randint(37,103)
   if x+w>727:break
   p0=[(x+u,y+rng.randint(-6,6)) for u in range(0,w,5)]
   d.line(p0,fill=(122,91,67),width=4);x+=w+18
 return np.asarray(p)
def diary(t):
 p=Image.fromarray(page('Heiligabend','24. Dezember 1914',0).copy())
 d=ImageDraw.Draw(p);d.rectangle((45,345,766,1030),fill=(236,211,162))
 f=ImageFont.truetype('/usr/share/fonts/opentype/urw-base35/Z003-MediumItalic.otf',57)
 for j,line in enumerate(['„heute am Heiligen Abend','und an den Weihnachtsfeiertagen','kein Schuss von unserer Seite','abgegeben wird, wenn es','zu umgehen ist“']):
  write=Image.new('L',(700,110));g=ImageDraw.Draw(write);g.text((5,9),line,font=f,fill=244)
  amount=min(1.,max(0.,(t-869.15-j*1.41)/1.31))
  write.paste(0,(int(700*amount),0,700,110));p.paste((62,38,25),(59,370+105*j,759,480+105*j),write)
 return np.asarray(p)
@lru_cache(None)
def fibre():
 y,x=np.ogrid[0:1060,0:800]
 grain=np.random.default_rng(42).standard_normal((1060,800))*2.45
 falloff=1.09-.29*(x/800)**1.37-.08*((y-701)/720)**2
 edge=1-.26*np.exp(-x/24)-.135*np.exp(-(800-x)/18)
 return np.uint8(np.clip((falloff*edge*217+grain)[:,:,None]*[1,.965,.91],0,255))
def printpage(im,c,data):
 data=cv.multiply(data,fibre(),scale=1/217)
 src=np.float32([(0,0),(799,0),(799,1059),(0,1059)])
 dst=np.float32([A(c.px((x,y,.863))[:2]) for x,y in [(-.42,.556),(.42,.556),(.42,-.557),(-.42,-.557)]])
 Hm=cv.getPerspectiveTransform(src,dst);p=cv.warpPerspective(data,Hm,(1920,1080))
 mask=p[:,:,0]>0
 cv.copyTo(p,mask.astype('uint8'),im)
def farmhouse(k):
 floor(k,'645942');house(k,0,4.8,4.9,'c5a475',9,False,True)
 for j in [-1,1]:
  house(k,j*10,8,4.5,'a67d57',6,False,True);tree(k,j*6,1,6,random.Random(1),True)
 for i in range(13):k.box((0,1.51-i*.85,.008),(3,.83,.03),'957754')
 lamp(k,-2.91,1.23)
def monastery(k):
 village(k);tannenbaum(k)
 for j in range(-3,4):
  k.box((j*2.85,4,2),(.613,.61,4),'aa8c68')
  if j<2:
   for m in range(11):
    theta=m*pi/10;k.box((j*2.85+1.425+1.425*cos(theta),4,3.93+sin(theta)*1.6),(.524,.59,.63),'ae9470')
 for j in [-1,1]:
  for i in range(6):
   q=Kit();parcel(q);k.add(q.data(),(j*(.67+i%3*.59),-.64+i//3*.54,.189))
class Archive(Base):
 def __init__(s):
  super().__init__();s.caps={}
  s.kit('cross',medal);s.kit('parcel',parcel)
 def old(s,t,start,src):
  if start not in s.caps:
   fn=next(f for f in OUT.glob('????-????.mp4') if 'part' not in f.name and int(f.name[:4])<=src<int(f.name[5:9]))
   v=cv.VideoCapture(str(fn));v.set(cv.CAP_PROP_POS_FRAMES,round((src-int(fn.name[:4]))*30));s.caps[start]=v
  v=s.caps[start];ok,p=v.read()
  if not ok:raise ValueError(t)
  return cv.cvtColor(p,cv.COLOR_BGR2RGB)
 def __call__(s,t):
  r=s.r
  if t<642 or 681<=t<689:
   for lo,hi,src in [(633,635.8,73.1),(635.8,638.24,253.4),(638.24,639.8,333),(639.8,642,456),(681,685,231),(685,689,217.2)]:
    if lo<=t<hi:return s.old(t,lo,src)
  if 689<=t<703:
   a,b=(689,696) if t<696 else (696,703)
   s.setup(t,'dusk','farm',farmhouse,a,b,*(((0,2,2,23,-31,31,34),(0,2,1.59,11,0,13,39)) if a==689 else ((0,-.3,1.1,5,21,16,34),(0,-5,1.28,7,-28,13,38))),(-2.87,.82,2.3))
   if t>=696:
    r.man((0,1.09-(t-696)*1.44,.023),0,'winter',2,step=t*6.67,lean=-.17,right=.77)
   for j in [-1,1]:r.man((j*2.34,1.21,.01),j*-.85,'de',j,pitch=-.12)
   im=r.finish();glow(im,s.c,(-2.91,1.23,3.38),64);fade(im,t,690,696,'REGIMENTAL HQ','MESSINES');return im
  if 785<=t<799:
   a,b=(785,792) if t<792 else (792,799)
   s.setup(t,'night','christmas',monastery,a,b,*(((0,0,1.81,10.6,-19,21,38),(0,0,1.07,5.7,14,15,37)) if a==785 else ((0,.03,1.81,6.45,14,13,36),(0,.3,1.63,19,-19,29,39))),(0,-1.7,2.3))
   for j in range(14):
    u=-1.05+5.25*j/13
    r.man((3.11*cos(u),2.73*sin(u),.022),u-pi/2,'winter',j,look=.29*sin(t+j),pitch=.19+.13*sin(t*2+j))
   im=r.finish('snow')
   for j in range(6):
    for i in [3,5,7]:
     v=i*2*pi/9+j*.63;z=.59+.46*j;h=(1.27-.163*j)*.94
     if sin(v)<-.16:glow(im,s.c,(h*cos(v),h*sin(v),z),22,.63)
   glow(im,s.c,(0,0,3.96),48,.74)
   fade(im,t,785.1,788.8,'MESSINES','23 DEC 1914');fade(im,t,791,795.74,'STILLE NACHT');return im
  if 856<=t<868:
   a,b=(856,862.7) if t<862.7 else (862.7,868)
   s.setup(t,'room','gifts',gifts,a,b,*(((0,0,1.02,6.8,-19,26,38),(.03,.0,1.12,3.54,13,21,34)) if a==856 else ((.12,.3,1.32,3.06,17,13,35),(0,.46,1.35,4.63,-11,11,36))),(-1,-.28,1.5))
   for j in range(-2,3):r.man((j*.847,.872+.09*cos(j),.01),-.17*j,'sax' if j else 'off',j,look=.34*sin(t+j),pitch=-.31+.46*ramp(t,862+j*.23,864+j*.23),right=.87*pulse(t,864,867,.52,.71) if not j else 0)
   im=r.finish()
   for x in [-1.46,1.46]:glow(im,s.c,(x,0,1.142),72)
   return im
  rows=[(665,669,'Dear Mother,','December 1914',0),(703,706.7,'IRON CROSS','2 DEC 1914',4),(706.7,710,'München','Dezember 1914',0),(719,724,'Headquarters','British Army',2),(724,729,'5 DEC 1914','II CORPS',1),(737,744,'Orders','5 December 1914',1),(799,807,'24 DEC 1914','18:30',1),(823,826,'English','Grammar',2),(826,829,'Français','Grammaire',2),(835,840,'Tagebuch','K. Zehmisch',2),(840,845,'24. Dezember','1914',0),(868,879,'Heiligabend','24. Dezember 1914',0),(890,894,'Armeebefehl','Oktober 1914',1),(894,897,'Heiligabend','24. Dezember 1914',0),(983,989,'B. Bairnsfather','December 1914',3)]
  a,b,n,sub,kind=next(row for row in rows if row[0]<=t<row[1])
  A0,B0=(0,0,.87,2.71,-18,51,36),(0,.044,.86,1.86,7,72,37)
  if kind==2:A0,B0=(0,.05,.87,2.47,12,65,39),(0,.12,.87,1.64,-12,56,37)
  if kind==1:A0,B0=(0,.225,.87,1.56,6,71,38),(0,.04,.86,2.35,-8,61,36)
  if kind==3:A0,B0=(0,.16,.87,2.45,-11,48,38),(0,-.055,.87,1.51,1,77,39)
  if n=='Heiligabend':A0,B0=(0,.11,.87,2.21,-10,62,38),(0,-.098,.87,1.55,0,84,38)
  s.setup(t,'room','papers',table,a,b,A0,B0,(-.68,-.38,1.46+.022*sin(4*t)))
  if kind==4:r.put('cross')
  if kind==2:
   s.kit('spine',lambda k:(k.box((0,0,.842),(.86,1.12,.032),'b99a66'),k.box((-.43,0,.855),(.04,1.13,.052),'482922')))
   r.put('spine')
  im=r.finish()
  if kind!=4:
   paper=diary(t if t<879 else 878) if n=='Heiligabend' else page(n,sub,kind)
   if kind==3:
    paper=paper.copy()
    progress=ramp(t,983.25,987.68)
    paper[322:,int(800*progress):]=(236,211,162)
   printpage(im,s.c,paper)
  glow(im,s.c,(-.779,-.211,1.144),118)
  for lo,hi,label,desc in [(703,706.7,n,sub),(719,724,'HORACE SMITH-DORRIEN','BRITISH ARMY'),(736.92,743.68,'5 DEC 1914','II CORPS'),(799,807,'BRITISH HQ','24 DEC 1914'),(834.9,839.28,'KURT ZEHMISCH','DIARY'),(868,877.6,'24 DEC 1914','ST. YVON'),(983,989,'BRUCE BAIRNSFATHER','27  /  ILLUSTRATOR')]:fade(im,t,lo,hi,label,desc)
  return im
if __name__=='__main__':shoot(Archive(),RANGES)
