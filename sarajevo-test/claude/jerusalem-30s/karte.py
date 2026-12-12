"""Mediterranean pilgrimage routes. Coordinates from the project, illustrative paths."""
from film import *
import cv2 as cv
cv.setNumThreads(2)
J=(35.23,31.78)
routes=[
 ("EGYPT",[(31.25,30.05),(32.3,30.75),(34.2,31.15),J],9.37),
 ("SYRIA",[(36.16,36.2),(36.5,34.6),(36.,33.),J],10.26),
 ("ROME",[(12.5,41.9),(15.2,38.6),(16.5,36.6),(24.5,34.3),(33.5,32.4),J],11.45)]
class Atlas:
 def __init__(self):
    k=G.Karte()
    # supersampled coastline, distance contours and subtle elevation of the shore
    h,w=2800,4608
    mask=np.zeros((h,w),np.uint8)
    def pts(a):return np.rint((a-[4,47])*[112,-136]).astype('int32')
    for land in k.land:cv.fillPoly(mask,[pts(land)],255)
    for lake in k.seen:cv.fillPoly(mask,[pts(lake)],0)
    d=cv.distanceTransform(255-mask,cv.DIST_L2,3)
    v=mask.astype('float32')/255
    line=(.9*np.exp(-d/18)+.22*np.exp(-((d-13)/1.4)**2)+.12*np.exp(-((d-26)/1.5)**2))*(1-v)
    noise=np.random.default_rng(42).normal(0,1.25,d.shape).astype('float32')
    tex=np.empty((h,w,3),np.uint8)
    for i,(sea,land,light) in enumerate([(9,44,19),(21,58,47),(36,73,55)]):
        tex[:,:,i]=np.clip(sea+v*(land-sea)+line*light+noise,0,255)
    for r in k.fluss:cv.polylines(tex,[pts(r)],False,(37,99,128),2,cv.LINE_AA)
    for r in k.land:cv.polylines(tex,[pts(r)],True,(133,167,180),3,cv.LINE_AA)
    self.tex=tex
    y,x=np.ogrid[-1:1:1080j,-1:1:1920j]
    self.vig=np.clip(1.09-.19*(x*x+y*y),0,1).astype('float32')[:,:,None]
 def frame(self,t):
    # one eased pullback; prevent the labels from leaving the frame
    u=ramp(t,7.15,11.38); early=ramp(t,6.3,9.34)
    width=5.1+8.8*early+20.1*u
    lon=34.81-1.6*early-8.91*u;lat=31.96-.60*early+4.4*u
    sx=1920/width;sy=sx/math.cos(math.radians(lat))
    M=np.array([[sx/112,0,960-(lon-4)*sx],[0,sy/136,540-(47-lat)*sy]])
    img=cv.warpAffine(self.tex,M,(1920,1080),flags=cv.INTER_LINEAR,borderMode=cv.BORDER_REPLICATE)
    img=(img*self.vig).astype('uint8')
    def px(p):return (np.array(p)-[lon,lat])*[sx,-sy]+[960,540]
    def pt(x):return tuple(np.rint(x).astype('int32'))
    gold=(255,185,69)
    light=np.zeros_like(img)
    labels=[]
    def route(coords,a,thick):
        if a<.002:return
        points=G.glatt(px(coords),5)
        lengths=np.r_[0,np.cumsum(np.linalg.norm(np.diff(points,axis=0),axis=1))]
        ds=np.linspace(0,lengths[-1]*a,max(3,int(lengths[-1]*a/3)))
        path=np.stack([np.interp(ds,lengths,x) for x in points.T],1)
        cv.polylines(img,[np.int32(path*16)],False,gold,thick,cv.LINE_AA,4)
        cv.polylines(light,[np.int32(path*16)],False,(200,105,24),thick+4,cv.LINE_AA,4)
        if a<1:
            cv.circle(img,pt(path[-1]),6,(255,246,194),-1,cv.LINE_AA)
        cv.circle(img,pt(path[0]),thick+2,gold,-1,cv.LINE_AA)
    for i,p in enumerate([(35.57,32.88),(35.30,32.70),(34.76,32.05),(35.45,31.86),(35.10,31.53),(34.90,32.50),(35.9,32.3),(34.47,31.5)]):
        route([p,J],ramp(t,6.68+.086*i,7.74+.094*i),2)
    for name,p,end in routes:
        a=ramp(t,end-.78,end)
        route(p,a,4)
        if a>0:
            x,y=px(p[0]);dx,dy={'ROME':(21,-47),'EGYPT':(-80,18),'SYRIA':(20,-32)}[name]
            labels.append(((x+dx,y+dy),name,ramp(t,end-.45,end)))
    x,y=pt(px(J));cv.circle(light,(x,y),20,gold,-1,cv.LINE_AA)
    glow=cv.resize(cv.GaussianBlur(cv.resize(light,(480,270)),(17,17),3),(1920,1080))
    img=cv.addWeighted(img,1,glow,.87,0)
    cv.circle(img,(x,y),15,(12,22,32),-1,cv.LINE_AA)
    cv.circle(img,(x,y),15,gold,2,cv.LINE_AA)
    cv.circle(img,(x,y),8,(255,231,173),-1,cv.LINE_AA)
    o=Overlay()
    for pos,name,a in labels:o.text(pos,name,'Inter-Bold.otf',32,TEXT,a,'l',3.)
    x+=27;y+=7
    o.plate((x-10,y-7,x+250,y+42),.94)
    o.text((x,y),'JERUSALEM','Inter-Bold.otf',32,AMBER,1,'l',2.)
    o.text((76,1004),"TODAY’S COASTLINES   ·   SCHEMATIC ROUTES",'Inter-Bold.otf',18,D.TEXT_DIM,.88,'l',2)
    G.uhr(o,1,ramp(t,12.05,12.46),marke=(5,'PASSOVER',ramp(t,13.28,13.71)),spanne=(1,5,'4 DAYS',ramp(t,12.18,12.49),ramp(t,12.2,13.36)))
    return Image.alpha_composite(Image.fromarray(img).convert('RGBA'),o.im).convert('RGB')
if __name__=='__main__':
 a=Atlas()
 for i,t in enumerate([6.85,7.9,9.37,10.26,11.45,13.96]):
    a.frame(t).resize((600,338)).save('/tmp/map%d.jpg'%i)
