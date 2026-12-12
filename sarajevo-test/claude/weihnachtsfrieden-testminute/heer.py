from kulisse import *
RANGES=[(70,80),(84,106),(111,127),(127,151),(155,171),(171,185),(185,201),(304,323),(323,347),(392,405),(464,479)]
def lectern(k):
 bench(k,0,-.52,1.02,1.8,.66)
 k.box((0,-.53,1.032),(.52,.38,.015),'e7d4a0')
 for j in range(7):k.box((0,-.65+j*.041,1.044),(.37-.025*(j%3),.007,.003),'39271e')
 candle(k,.65,-.53,1.02)
def boards(k):
 for x in [-1.45,1.45]:k.box((x,0,1.57),(.14,.16,3.14),'553721')
 k.box((0,0,2.10),(3,.16,2),'6b4026')
 k.box((0,0,3.15),(3.48,.57,.17),'532e18')
 k.box((0,-.10,2.08),(1.39,.06,1.75),'f6dfb1')
 for i in range(22):
  for j in [-1,1]:
   k.box((.31*j,-.139,1.34+.048*i),(.53-.08*(i%3),.009,.017),'5b412e')
def printword(im,c,txt,a):
 f=ImageFont.truetype('/usr/share/fonts/truetype/artifacts/playfair-display/PlayfairDisplay_700Bold.ttf',88)
 p=Image.new('L',(870,204));g=ImageDraw.Draw(p);g.text((435,95),txt,font=f,anchor='mm',fill=255)
 g.line((42,179,826,179),fill=240,width=5)
 dst=np.float32([A(c.px((x,-.145,z))[:2]) for x,z in [(-.63,2.85),(.63,2.85),(.63,2.46),(-.63,2.46)]])
 M=cv.getPerspectiveTransform(np.float32([(0,0),(870,0),(870,204),(0,204)]),dst)
 mask=cv.warpPerspective(np.asarray(p),M,(W,H))
 x,y,w,h=cv.boundingRect(mask)
 if w*h:
  r=im[y:y+h,x:x+w];m=mask[y:y+h,x:x+w,None]*(a/255)
  r[:]=r*(1-m)+A([94,27,17])*m
def field(k):lanes(k,True)
def hall(k):
 floor(k,'946f44')
 for j in range(-7,8):
  k.box((j*1.0,6,2.5),(.984,.22,5),'916844')
  if j%3==0:
   k.box((j*1.,5.8,2.76),(1.87,.17,2.86),'343238')
   for i in [-1,1]:
    for l in [-1,1]:k.box((j+i*.431,5.68,2.76+l*.67),(.774,.08,1.21),'85a9bc',.28)
 for x in [-7,7]:k.box((x,0,2.5),(.25,12,5),'764f34')
 for i in range(-3,4):
  for j in range(3):
   x=i*1.8;y=j*2.32-1
   if abs(i)<1:continue
   k.box((x,y,.19),(1.34,2,.34),'655338');k.box((x,y,.416),(1.29,1.972,.122),'c0ad7b')
   k.box((x,y+.6,.53),(1,.55,.18),'d9c79a')
   for l in range(6):k.box((x,y-.85+l*.18,.521),(1.32,.178,.098),'6b725d')
def numeral(im,t):
 # A block of 100 marks represents the full regiment
 start=471.1;n=round(3000-2275*ramp(t,472.5,475.01))
 layer=im.copy()
 for j in range(10):
  for i in range(10):
   col=gold if (j*10+i)*30<n else (62,67,72)
   cv.circle(layer,(1134+i*57,267+j*57),16,col,-1,cv.LINE_AA)
 v=pulse(t,470.9,479,.55,.55);cv.addWeighted(im,1-v,layer,v,0,im)
 if v:mini(im,(1388,873),f'{n:,} / 3,000',v,gold,28)
class Army(Base):
 def __call__(s,t):
  r=s.r
  if t<87 or 337<=t<342 or 171<=t<177:
   if t<80:a,b=70,80
   elif t<87:a,b=84,87
   elif t<177:a,b=171,177
   else:a,b=337,342
   if t<76 or a in (171,337):
    s.setup(t,'eve' if a!=337 else 'night','yard',yard,a,min(b,a+6),(0,-.34,1.95,6,-13,14,36),(0,-.05,2.56,2.08,4,4,33))
    s.kit('notice',boards);r.put('notice')
    im=r.finish();printword(im,s.c,'Der Feind' if t>=74 else 'Zeitung',ramp(t,74,74.77) if 74<=t<76 else (1-ramp(t,73.64,74) if t<74 else 1))
    if 74<=t<76:fade(im,t,74.28,76,'THE ENEMY')
    return im
   s.setup(t,'eve','yard',yard,76,87,(0,0,1.34,3.3,23,9,36),(0,.03,1.48,2.28,-17,6,36))
   for j in [-2,-1,0,1,2]:r.man((j*.91,.38*abs(j),.02),.06*j,'boy' if not j else 'civ' if j%2 else 'old',j,look=.48*ramp(t,76.8+.2*j,78.6+.2*j)-.62*ramp(t,83.8,86.2),pitch=.19-.38*ramp(t,76.1,78.9))
   return r.finish()
  if t<106:
   s.setup(t,'day' if t<95 else 'eve','yard',yard,87 if t<95 else 95,95 if t<95 else 106,*(((0,.3,1.32,6,31,15,37),(0,0,1.38,4,-6,9,36)) if t<95 else ((0,0,1,8,15,27,37),(0,0,1.15,4.2,-25,11,36))))
   if t<95:
    s.kit('desk',lectern);r.put('desk')
    r.man((0,0,.02),.13,'off',pitch=-.25,left=.95)
    d=2.4*(1-ramp(t,87,91.6));r.man((-.23,-1.25-d,.02),pi,'boy',1,step=t*6 if d>.1 else None,right=.97*ramp(t,91,93.1))
    for j in range(4):r.man((-1.38-j*.88,-1.95,.016),1.81,'civ',j)
   else:
    for j in range(5):
     x=(j-2)*1.22;r.man((x,.27,.018),0,'de',j,look=.38*sin(t*.71+j),right=.87*pulse(t,96+j*.4,101+j*.34,.71,.65))
     r.man((x,-1.19,.02),pi,['woman','old','boy','woman','civ'][j],j+6,right=.74*pulse(t,97+j*.29,103,.87,.82))
   im=r.finish();fade(im,t,87.6,90.23,'20','CONSCRIPTION AGE');fade(im,t,90.5,94.9,'18','VOLUNTEER');fade(im,t,101.95,106,'145 DAYS','TO CHRISTMAS EVE');return im
  if 122.7<=t<127:
   from muster import parade
   return parade(s,t)
  if t<127:
   if t<118:
    s.setup(t,'day','yard',yard,111,118,(0,2,1.3,17,-22,38,38),(0,1,1.18,7.3,12,15,38))
    group(r,t,9,5,y=-2);r.man((0,-3.76,.013),pi,'off',pitch=.16,right=.78)
    im=r.finish();fade(im,t,111,115.9,'16TH BAVARIAN','RESERVE INFANTRY REGIMENT');return im
   s.setup(t,'day','yard',yard,118,122.7,(0,0,1.3,4.2,22,12,36),(0,.36,1.43,2.68,-13,6,37))
   group(r,t,8,5,x=-.35,y=0);im=r.finish()
   fade(im,t,118,122.4,'2ND COMPANY','DECEMBER 1914');fade(im,t,123.7,127,'3,000 MEN','MUNICH');return im
  if t<151:
   if t<132:
    s.setup(t,'room','school',hall,127,132,(0,.6,1,8,-14,22,37),(0,1.6,1.04,5,21,16,39))
    for j in range(4):r.man((-.17,4-j*1.55-(t-127)*.59,.01),0,'boy' if j==1 else 'civ',j,step=t*5+j,look=.41*sin(t+j))
    im=r.finish();fade(im,t,127,131.7,'MUNICH','SCHOOL QUARTERS');return im
   if t<141:
    s.setup(t,'day','yard',yard,132,141,(0,0,1,8,10,31,38),(0,0,1.23,5,-11,11,37))
    for j in range(10):
     r.man(((j%5-2)*1.035,j//5*1.51,.018),0,'de' if j>=7 else ['old','boy','civ'][j%3],j,look=.29*sin(t+j),right=.61*ramp(t,133+.17*j,134+.17*j) if j<7 else 0)
    im=r.finish();fade(im,t,132.7,137.6,'7 IN 10','NO PRIOR TRAINING');fade(im,t,137.76,141,'25','TYPICAL AGE');return im
   s.setup(t,'eve','yard',yard,141,151,(0,0,1.27,5,32,14,33),(0,0,1.57,2.0,-19,16,36))
   group(r,t,5,3);im=r.finish();fade(im,t,144,148,'OILCLOTH CAP','GREY COVER');fade(im,t,148,151,'8 OCT 1914','MUNICH');return im
  if t<171 or 514<=t<529:
   if t<171:
    a,b=(155,162) if t<162 else (162,171)
    s.setup(t,'rain' if t<162 else 'night','road',field,a,b,*(((0,0,.88,6.8,-18,9,39),(0,.1,1.25,4,19,10,38)) if a==155 else ((0,0,1,20,-28,31,35),(0,0,1,10,19,18,37))))
    for j in range(3):
     for i in range(-6,7):
      x=i*1.29+1.17*(t-(a+b)/2)
      r.man((x,(j-1)*1.31,.023),pi/2,'de',i*3+j,step=t*5.96+.29*j+.08*i,lean=-.11,lod=j>0 or abs(x)>4)
    im=r.finish('rain');fade(im,t,155.48,161.93,'06:30 – 17:00','LECHFELD');fade(im,t,162,165.75,'40 KM','NIGHT MARCH');fade(im,t,166.3,171,'3 DAYS','BEFORE DEPARTURE');return im
   a,b=(514,521) if t<521 else (521,529)
   s.setup(t,'mist','road',field,a,b,*(((0,0,1,4,28,12,37),(0,0,1.13,8,-14,26,38)) if a==514 else ((0,0,1,12,-16,45,38),(0,0,1,37,11,68,35))))
   group(r,t,8,2,y=-.7)
   im=r.finish();fade(im,t,514,518,'30 DAYS','TO CHRISTMAS EVE');return im
  if t<201:
   if t<185:
    s.setup(t,'mist','road',field,177,185,(0,0,1.28,4,-23,14,38),(0,-1,.86,10,20,19,38))
    r.man((0,0,.022),0,'cleric',left=.8+.24*sin(t),right=.89,look=.38*sin(t*.8))
    for i in range(-4,5):r.man((i*.94,-2.16,.021),pi,'de',i)
    return r.finish()
   if t<190:
    s.setup(t,'dusk','road',field,185,190,(0,0,1,6,17,18,36),(0,0,1,3.7,-13,12,36))
    for j in range(3):r.man((j-1,0,.02),0,'de',j,pitch=-.29,lean=-.17)
    s.kit('coil',lambda k:[k.lathe((0,0,.03+i*.037),[(.24,0),(.24,.029),(.19,.035),(.19,0)],'aa8956',n=24) for i in range(5)])
    r.put('coil',(0,-.66,0));return r.finish()
   if t<196:s.setup(t,'dusk','yard',yard,190,196,(0,7,2.1,13,22,16,35),(0,8.6,4.1,6,-8,5,38))
   else:s.setup(t,'dusk','yard',yard,196,201,(0,7,1.34,6.6,-21,10,37),(0,7,1.46,2.51,13,5,34),(-1.3,5.86,1.92))
   for i in range(5):r.man((2-i,7,.01),0,['woman','old','boy','woman','civ'][i],i,look=.43*sin(i+t),pitch=.26-.39*ramp(t,196+.22*i,198.8+.22*i))
   im=r.finish();fade(im,t,190.44,195,'BELGIUM','OCTOBER 1914');return im
  if 464<=t<479:
   s.setup(t,'dusk','lost',lambda k:yard(k,True),464,479,(-1,1,1,6,-18,18,36),(-1,1,1,15,13,39,37))
   for i in range(14):r.man((-4.6+i%4*1.03,i//4*1.12,.018),.21,'de',i,pitch=-.23)
   im=r.finish();fade(im,t,466,471,'GHELUVELT','31 OCT 1914');numeral(im,t);return im
  a,b=next((x,y) for x,y in [(304,311),(311,318),(318,325),(325,332),(332,337),(342,347),(392,398),(398,405)] if x<=t<y)
  if a in (318,342) or 331.2<=t<337:
   # Reverse angle toward the front rank. Start on paper, end on the listener.
   if a==318:
    U,V=(0,-3.18,1.16,6.42,150,15,37),(0,-2.14,1.52,3.98,187,6,36)
   elif a==342:U,V=(0,-2.12,1.48,2.26,176,7,32),(-.49,-2.68,1.16,7.22,206,16,38)
   else:U,V=(.12,-2.09,1.48,3.1,154,9,34),(0,-2.09,1.55,1.82,180,4,36)
   start=a if a in (318,342) else 331.2
   s.setup(t,'night','square',lambda k:yard(k,False,True),start,b,U,V,(.39,-1.21,1.93),.026)
   s.kit('back',lambda k:[house(k,(j-3)*6.52,0,8.5 if j%2 else 6,'aa7152',6.5,False,True) for j in range(7)])
   r.put('back',(0,-14,0),pi)
   for i in range(-4,5):
    for j in range(4):
     seed=3*i+17*j
     delay=.18*abs(i)+.09*j
     r.man((i*1.03,-2.09-j*1.22,.014),pi-i*.056,'de',seed,look=.11*sin(t+i*1.37)+.35*sin(seed+2)*pulse(t,334+delay,336.9,.7,.66),pitch=-.09+.18*ramp(t,333.33+delay,334.13+delay)-.32*ramp(t,343.75+delay,346+delay),lod=j>1)
   im=r.finish()
   fade(im,t,333.16,336.32,'TAKE REVENGE','ARMY ORDER')
   return im
  far=a in [304,325,398]
  s.setup(t,'night' if t<350 else 'mist','square',lambda k:yard(k,False,True),a,b,*(((0,-1,1,14,31,27,36),(0,-1,1.2,8,4,17,39)) if far else ((0,.0,1.24,4.6,-21,14,35),(0,.15,1.46,2.88,12,8,35))),(.68,-.58,1.61))
  s.kit('desk',lectern);r.put('desk');r.man((0,0,.02),.08,'off',look=.4*sin(t*.75),pitch=-.26+.26*ramp(t,a+2,a+4),left=.98,right=.75+.33*sin(t*1.5))
  if far:
   group(r,t,7,4,x=0,y=-5.87,yaw=pi)
  im=r.finish();glow(im,s.c,(.65,-.53,1.32),65)
  for x,y,n,m in [(304,309,'01:00','LILLE'),(311,317,'ARMY ORDER','BAVARIA'),(331,337,'TAKE REVENGE','ARMY ORDER'),(392,396,'06:00','GHELUVELT')]:fade(im,t,x,y,n,m)
  return im
if __name__=='__main__':shoot(Army(),RANGES)
