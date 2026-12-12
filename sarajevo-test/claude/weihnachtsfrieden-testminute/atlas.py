from welt import *
class Atlas:
 def __init__(s):
  s.tex=np.full((4420,6250,3),(10,26,43),np.uint8)
  s.countries={}
  for line in open('../sarajevo-1914/data/grenzen-1914.txt'):
   if line.startswith('#'):continue
   name,d=line.split(';')
   if name=='BOSNIA':continue
   pts=np.fromstring(d,sep=',').reshape(-1,2)
   p=np.int32((pts-[-12,61])*[125,-184])
   s.countries.setdefault(name,[]).append(p)
  for i,(name,paths) in enumerate(s.countries.items()):
   c=(41+i%4*3,55+i%4*3,71+i%4*3)
   if name=='GERMANY':c=(55,76,93)
   if name=='BELGIUM':c=(59,77,91)
   for p in paths:cv.fillPoly(s.tex,[p],c)
  for name,paths in s.countries.items():cv.polylines(s.tex,paths,True,(140,156,165),2,cv.LINE_AA)
  for x in range(0,6250,625):cv.line(s.tex,(x,0),(x,4420),(62,81,98),1)
  for y in range(184,4420,920):cv.line(s.tex,(0,y),(6250,y),(62,81,98),1)
  rng=np.random.default_rng(26)
  for i in range(0,4420,100):
   p=s.tex[i:i+100];p[:]=np.clip(p.astype('int16')+rng.normal(0,.64,(*p.shape[:2],1)),0,255)
  y,x=np.ogrid[-1:1:1080j,-1:1:1920j];s.vig=np.clip(1.09-.24*(x*x+y*y),0,1).astype('float32')[:,:,None]
 def frame(s,t):
  a=t<30
  if a:
   u=ramp(t,10.93,15.48)
   lon,lat,width=mix((3.75,50.77,7.88),(7.43,50.15,16.9),u)
  else:
   u=ramp(t,52.95,57.81)
   lon,lat,width=mix((17.92,44.59,14.4),(12.47,47.78,44.8),u)
  k=1920/width;l=k/cos(math.radians(lat));T=A([[k/125,0,960-(lon+12)*k],[0,l/184,540-(61-lat)*l]])
  im=cv.warpAffine(s.tex,T,(1920,1080),flags=cv.INTER_LINEAR)
  if k<125:im=cv.GaussianBlur(im,(3,3),.15+.46*(1-k/125))
  def xy(x,y):return (round(960+k*(x-lon)),round(540-l*(y-lat)))
  def tint(country,c,amount):
   if amount<=0:return
   mask=im.copy()
   for p in s.countries[country]:cv.fillPoly(mask,[np.int32((p@T[:,:2].T+T[:,2])*16)],c,cv.LINE_AA,4)
   cv.addWeighted(im,1-amount,mask,amount,0,im)
  if not a:
   tint('AUSTRIA-HUNGARY',(194,81,49),.66*ramp(t,55.8,56.78))
   tint('KINGDOM OF SERBIA',(48,146,209),.9*ramp(t,56.9,57.74))
   tint('RUSSIA',(55,129,181),.8*ramp(t,57.98,58.62))
  if a:tint('BELGIUM',(150,107,61),.56)
  im=np.uint8(im*s.vig)
  glow=np.zeros_like(im);labels=[]
  def dot(q,v):
   if v<=0:return
   q=tuple(map(int,q));cv.circle(glow,q,20,gold,-1,cv.LINE_AA);cv.circle(im,q,16,(14,23,35),-1,cv.LINE_AA);cv.circle(im,q,16,gold,2,cv.LINE_AA);cv.circle(im,q,8,white,-1,cv.LINE_AA)
   r=int(18+62*v);layer=im.copy();cv.circle(layer,q,r,gold,2,cv.LINE_AA);cv.addWeighted(im,v,layer,1-v,0,im)
  if a:
   x,y=xy(2.897,50.765);X,Y=xy(12.107734,49.330321)
   west=[(2.74,51.145),(2.87,50.97),(2.94,50.9),(3,50.85),(2.90,50.766),(2.88,50.67),(2.81,50.54),(2.82,50.36),(2.71,50.19),(2.69,49.99),(2.84,49.73),(3.04,49.50),(3.48,49.39),(4.18,49.34),(4.8,49.21),(5.5,49.29),(5.71,48.91),(6.1,48.89),(6.62,48.72),(7.08,48.31),(7.12,47.79),(7.16,47.5)]
   front=np.int32([xy(*pt) for pt in west])
   cv.polylines(im,[front],False,(50,28,32),7,cv.LINE_AA)
   cv.polylines(im,[front],False,(226,103,84),3,cv.LINE_AA)
   q=ramp(t,12.38,14.55);b=A([x,y]);end=A([X,Y]);mid=.5*(end+b)+[0,-235]
   def arc(z):return b*(1-z)**2+2*z*(1-z)*mid+z*z*end
   for j in range(44):
    f=j/44
    if f<q:
     pp=np.int32([arc(f),arc(min(f+.014,q))])
     cv.polylines(im,[pp],False,gold,4,cv.LINE_AA);cv.polylines(glow,[pp],False,gold,8,cv.LINE_AA)
   if 0<q<1:
    cx,cy=map(int,arc(q));cv.rectangle(im,(cx-24,cy-16),(cx+24,cy+16),white,-1,cv.LINE_AA)
    cv.polylines(im,[np.int32([[cx-24,cy-16],[cx,cy+2],[cx+24,cy-16]])],False,(101,59,24),3,cv.LINE_AA)
   dot((x,y),ramp(t,10.68,12.5));dot((X,Y),ramp(t,14.27,16.33))
   labels=[((x,y-56),'MESSINES',34,1),((x+143,y+62),'BELGIUM',24,1),((X,Y+58),'SCHWANDORF',35,ramp(t,14.08,14.57)),((X,Y+114),'BAVARIA',24,ramp(t,15.7,16.15)),(tuple(arc(.51)-[0,58]),'≈ 700 KM',38,ramp(t,16.63,17.2))]
   labels.extend([(xy(1.76,48.36),'FRANCE',26,ramp(t,15.48,16.01)),(xy(10.27,51.5),'GERMAN EMPIRE',27,ramp(t,13.43,14.83))])
   stamp(im,'DEC 1914','WESTERN FRONT',pulse(t,10.78,15.45,.52,.56))
  else:
   x,y=xy(18.414,43.857);dot((x,y),ramp(t,51.25,53.35))
   labels=[((x-103*u,y+58),'SARAJEVO',36,1), (xy(17.29,47.58),'AUSTRIA-HUNGARY',35,ramp(t,55.96,56.76)),(xy(22.54,43.04),'SERBIA',31,ramp(t,57.24,57.75)),(xy(28.67,52.31),'RUSSIA',37,ramp(t,58,58.6))]
   for pt,caption in [((10.42,51.65),'GERMAN EMPIRE'),((2.46,46.84),'FRANCE'),((-2.25,53.42),'BRITAIN'),((11.19,44.38),'ITALY')]:
    labels.append((xy(*pt),caption,25,ramp(t,56.64,57.72)))
   stamp(im,'SUMMER 1914','EUROPE',pulse(t,56.64,61,.38,.31))
   for p0,p1,start,col in [((16.38,48.2),(20.46,44.82),56.75,(255,131,88)),((29.4,51.60),(20.46,44.82),58.65,(130,220,255))]:
    v=ramp(t,start,start+.84)
    if v:
     pts=np.int32([mix(xy(*p0),xy(*p1),z) + [65*sin(z*pi),0] for z in np.linspace(0,v,70)])
     cv.polylines(im,[pts],False,col,5,cv.LINE_AA);cv.circle(im,tuple(pts[-1]),8,col,-1,cv.LINE_AA)
  im=cv.addWeighted(im,1,cv.resize(cv.GaussianBlur(cv.resize(glow,(480,270)),(21,21),4),(1920,1080)),.86,0)
  for (x,y),name,sz,v in labels:
   if v<=.001:continue
   w=int(font(sz).getlength(name))+(24 if sz<=27 else 36);h=sz+24;i,j=round(x-w/2),round(y-h/2)
   if i<0 or j<0 or i+w>1920 or j+h>1080:continue
   patch=im[j:j+h,i:i+w];p=Image.fromarray(np.uint8(.12*patch+[7,13,22]));dr=ImageDraw.Draw(p);dr.text((w/2,h/2),name,font=font(sz),anchor='mm',fill=gold if sz==24 or 'KM' in name else ((177,192,201) if sz<=27 else white))
   cv.addWeighted(patch,1-v,np.asarray(p),v,0,patch)
  if not a:
   stamp(im,'28 JUN 1914','SARAJEVO',pulse(t,51,53.42,.57,.32))
   stamp(im,'FRANZ FERDINAND','HEIR TO THE AUSTRO-HUNGARIAN THRONE',pulse(t,53.42,56.63,.69,.36))
  return im
if __name__=='__main__':main(Atlas,[(315,584,'lettermap'),(1521,1800,'europe')])
