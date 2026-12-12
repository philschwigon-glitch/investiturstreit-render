from film import *
from atlas import Atlas
import io
RANGES=[(60,70),(80,84),(106,111),(151,155),(211,216),(242,245),(270,274),(290,294),(347,369),(529,536),(652,657),(744,749),(758,764),(768,773),(807,813)]
M=(11.575,48.137);S=(12.108,49.3303);L=(10.86,48.18);R=(7.90,49.98);AACH=(6.08,50.77);LO=(4.70,50.88);LI=(3.064,50.63);Y=(2.886,50.851);G=(2.99,50.83);ME=(2.898,50.7655);SY=(2.9045,50.7436);P=(2.893,50.733);ROME=(12.45,41.90)
front=[(2.74,51.145),(2.87,50.97),(2.94,50.9),(3,50.85),(2.90,50.766),(2.88,50.67),(2.81,50.54),(2.82,50.36),(2.71,50.19),(2.69,49.99),(2.84,49.73),(3.04,49.50),(3.48,49.39),(4.18,49.34),(4.8,49.21),(5.5,49.29),(5.71,48.91),(6.1,48.89),(6.62,48.72),(7.08,48.31),(7.12,47.79),(7.16,47.5)]
roads={80:((6,50.5,21),'SCHWANDORF',S,'LONDON',(-.127,51.507)),106:((11.79,48.7,5.25),'SCHWANDORF',S,'MUNICH',M),151:((11.23,48.15,1.58),'MUNICH',M,'LECHFELD',L),211:((9.5,49.12,7.8),'LECHFELD',L,'RHINE',R),242:((7,50.4,4.35),'RHINE',R,'AACHEN',AACH),270:((5.38,50.83,3.2),'AACHEN',AACH,'LOUVAIN',LO),290:((3.86,50.74,4.2),'LOUVAIN',LO,'LILLE',LI),529:((2.89,50.81,.364),'YPRES',Y,'MESSINES',ME),652:((2.90,50.75,.163),'MESSINES',ME,'PLOEGSTEERT WOOD',P),758:((8,46.6,32),'ROME',ROME,'WESTERN FRONT',ME),768:((2.90,50.755,.115),'MESSINES',ME,'ST. YVON',SY),807:((2.90,50.755,.12),'MESSINES',ME,'ST. YVON',SY)}
RED=(222,99,75);BLUE=(112,199,245)
class Carto:
 def __init__(s):
  s.at=Atlas()
  f=Path('../weihnachtsfrieden-1914/data/gelaende-front.npz')
  Z=np.load(f if f.exists() else io.BytesIO(subprocess.check_output(['git','show','HEAD:./'+str(f)])))['z']
  dy,dx=np.gradient(cv.GaussianBlur(Z,(9,9),2))
  s.rel=np.uint8(np.clip((Z*.66+19*(-dx+dy))[:,:,None]+[42,67,65],7,170))
  cv.polylines(s.rel,[np.int32([(450+3521*(a-2.895),450+5545*(b-50.756)) for a,b in [(2.859,50.716),(2.87,50.731),(2.886,50.746),ME,(2.885,50.78),(2.882,50.791)]])],False,(130,132,103),2,cv.LINE_AA)
  # North is positive Y in the elevation file
  for level in range(10,160,10):
   curves,_=cv.findContours(np.uint8(cv.GaussianBlur(Z,(13,13),3)>=level),cv.RETR_LIST,cv.CHAIN_APPROX_SIMPLE)
   cv.drawContours(s.rel,curves,-1,(63,84,78),1,cv.LINE_AA)
  s.vig=np.uint8(np.clip(s.at.vig*.99,0,1)*255)
  s.vig=cv.merge([s.vig[:,:,0]]*3)
  s.cache={}
 def __call__(s,t):
  a,b=next((x,y) for x,y in RANGES if x<=t<y);u=ramp(t,a-.2,b+.2)
  if a in roads:lon,lat,width=roads[a][0];width*=1.08-.16*u
  elif a==60:lon,lat,width=mix((12.47,47.78,44.8),(7.8,49.6,34),ramp(t,63,69.8))
  elif a==347:
   lon,lat,width=mix((5,49.4,16),(2.93,50.843,1.05),ramp(t,356,366))
  else:lon,lat,width=mix((4.9,50.2,9.8),(4.2,50.5,8),u)
  k=W/width;l=k/cos(math.radians(lat));T=A([[k/125,0,960-(lon+12)*k],[0,l/184,540-(61-lat)*l]])
  def xy(p):return A([960+k*(p[0]-lon),540-l*(p[1]-lat)])
  def drawpath(points,col,q=1,w=4):
   if q<=0:return
   p=A([xy(v) for v in points]);z=q*(len(p)-1);i=int(z)
   if i<len(p)-1:p=np.vstack([p[:i+1],mix(p[i],p[i+1],z-i)])
   cv.polylines(im,[np.int32(p*16)],False,(30,37,42),w+7,cv.LINE_AA,4)
   cv.polylines(im,[np.int32(p*16)],False,col,w+2,cv.LINE_AA,4)
  def node(p,label,v=1,dy=-58,col=gold,dx=0):
   if v<=0:return
   x,y=xy(p)
   if 0<x<W and 0<y<H:
    cv.circle(im,(round(x),round(y)),round(17*v),col,2,cv.LINE_AA);cv.circle(im,(round(x),round(y)),round(8*v),white,-1,cv.LINE_AA)
    mini(im,(x+dx,y+dy),label,v,col,21)
  def tint(country,c,amount):
   if amount<=0:return
   mask=im.copy()
   for p in s.at.countries[country]:cv.fillPoly(mask,[np.int32((p@T[:,:2].T+T[:,2])*16)],c,cv.LINE_AA,4)
   cv.addWeighted(im,1-amount,mask,amount,0,im)
  if a in [652,768,807]:
   im=cv.warpAffine(s.rel,np.float32([[k/3521,0,960+(2.895-lon)*k-450*k/3521],[0,-l/5545,540+(lat-50.756)*l+450*l/5545]]),(W,H),flags=cv.INTER_CUBIC,borderMode=cv.BORDER_REFLECT)
   drawpath([(2.879,50.79),(2.886,50.77),(2.888,50.756),(2.899,50.748),(2.908,50.743),(2.913,50.722)],RED)
  else:
   if width<8:
    base=np.full((1080,1920,3),(44,66,79),np.uint8)
    for name in (['GERMANY','BELGIUM','FRENCH REPUBLIC','KINGDOM OF THE NETHERLANDS'] if lon<8 else ['GERMANY','AUSTRIA-HUNGARY']):
     for path in s.at.countries[name]:
      pp=np.int32((path@T[:,:2].T+T[:,2])*8)
      cv.fillPoly(base,[pp],{'BELGIUM':(67,82,84),'GERMANY':(64,78,94),'FRENCH REPUBLIC':(41,63,80)}.get(name,(52,65,68)),cv.LINE_AA,3)
      cv.polylines(base,[pp],True,(109,132,141),2,cv.LINE_AA,3)
    im=base
   else:im=cv.warpAffine(s.at.tex,T,(W,H))
  if width<8 and a not in (652,768,807):
   step=10**math.floor(math.log10(width/3))
   if width/step>10:step*=2
   grid=im.copy()
   for i in range(-12,13):
    x=round(xy((step*(round(lon/step)+i),lat))[0]);y=round(xy((lon,step*(round(lat/step)+i)))[1])
    cv.line(grid,(x,0),(x,H),(105,134,148),1);cv.line(grid,(0,y),(W,y),(105,134,148),1)
   cv.addWeighted(im,.73,grid,.27,0,im)
  cv.multiply(im,s.vig,im,scale=1/255)
  if a in roads and a not in (80,758):
   km=width*111.32*cos(math.radians(lat));bar=max(z for z in (.5,1,2,5,10,20,50,100,200) if z<roads[a][0][2]*111.32*cos(math.radians(lat))*.16)
   x=W-86;left=x-round(W*bar/km)
   cv.line(im,(left,991),(x,991),white,3,cv.LINE_AA)
   for xx in (left,x):cv.line(im,(xx,981),(xx,992),white,3,cv.LINE_AA)
   mini(im,((x+left)/2,950),f'{bar:g} KM',1,white,16)
  if a==60:
   for c,st in [('AUSTRIA-HUNGARY',58),('GERMANY',59.9),('KINGDOM OF SERBIA',58),('RUSSIA',58),('FRENCH REPUBLIC',61.45),('BELGIUM',64.6),('UNITED KINGDOM OF GREAT BRITAIN AND IRELAND',67.2)]:
    tint(c,(177,79,51) if c in ['GERMANY','AUSTRIA-HUNGARY'] else (69,140,183),.83*ramp(t,st,st+.66))
   drawpath([(7.19,50.7),(6.08,50.77),(5.57,50.64),(4.45,50.70),(3.6,50.42),(3.37,49.9)],gold,ramp(t,63.64,66.5),4)
   for p,n in [((10.4,51.7),'GERMAN EMPIRE'),((17.8,47.55),'AUSTRIA-HUNGARY'),((2.3,46.9),'FRANCE'),((-2.1,53.35),'BRITAIN'),((26.9,52.3),'RUSSIA'),((21.6,43.3),'SERBIA')]:mini(im,xy(p),n,1,white,18)
   mini(im,xy((3.4,51.9)),'BELGIUM',pulse(t,63.8,67.1,.42,.3),gold)
   fade(im,t,60,69.98,'AUG 1914','EUROPE')
  elif a in roads:
   _,n,p,m,q=roads[a]
   if a==80:drawpath(front,RED)
   progress=ramp(t,a+.24,a+.67*(b-a))
   if a not in [758,807]:drawpath([p,q],gold,progress,3)
   node(p,n,1,55 if p[1]<q[1] else -55,white)
   node(q,m,ramp(t,a+.28*(b-a),a+.52*(b-a)),55 if q[1]<p[1] else -55)
   if a in (529,768):mini(im,((xy(p)+xy(q))*.5)+[155,0],'10 KM' if a==529 else '< 3 KM',ramp(t,a+2,a+3))
   if a==758:drawpath(front,RED)
   if a in [106,151]:fade(im,t,a,b,'BAVARIA','SEP 1914' if a==106 else 'OCT 1914')
   if a in [211,242,270,290]:fade(im,t,a,b,'OCT 1914','RAIL JOURNEY')
   if a==807:fade(im,t,a,b,'24 DEC 1914','ST. YVON')
   if a==652:fade(im,t,a,b,'DEC 1914','FLANDERS')
  else:
   drawpath(front[::-1],RED,ramp(t,348.6,354.7) if a==347 else 1,4)
   for p,n in [((2.1,48.4),'FRANCE'),((7.5,50.7),'GERMAN EMPIRE'),((4.55,50.88),'BELGIUM')]:mini(im,xy(p),n,1,white)
   if a==347:
    fade(im,t,347.1,357.9,'WESTERN FRONT','AUTUMN 1914')
    node(Y,'YPRES',ramp(t,359,362))
    node(G,'GHELUVELT',ramp(t,364,366),43)
    drawpath([Y,G],gold,ramp(t,363.7,366.4),3)
   else:fade(im,t,744,749,'DEC 1914','WESTERN FRONT');node(LI,'LILLE',1,46);node(ME,'MESSINES',1,-46)
  return im
if __name__=='__main__':shoot(Carto(),RANGES)
