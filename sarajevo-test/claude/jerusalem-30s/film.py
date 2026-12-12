import os,sys,time,math
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'kaiphas-neu/code'))
os.environ['LP_NUM_THREADS']='7'
import drei as D
from PIL import Image,ImageDraw,ImageFont
from functools import lru_cache
@lru_cache(None)
def font(name,size):
    p='/usr/share/fonts/truetype/artifacts/inter/Inter_700Bold.ttf'
    return ImageFont.truetype(p if Path(p).exists() else 'DejaVuSans-Bold.ttf',round(size))
D.font=font
import k01_montag as K
import k_gemein as G
import numpy as np
from drei import pulse,ramp,Overlay,AMBER,TEXT
# Aufnahme, Sekunden: temple 1.53, Jerusalem 2.20, court 3.63, Egypt 9.37,
# Syria 10.26, Rome ~11.45, four 12.49, Passover 13.72, man 16.58,
# Caiaphas 19.59, high 21.13, pilgrims 25.53, looking 26.87.
def cam(s,t):
    x,y,z=s.kp
    if t<10:
        return G.fahrt([(-2,(-45,-60,47,1050,300,26,34)),(2.8,(0,-32,45,715,284,30,35)),(8,(45,-8,40,360,262,36,37))],t)
    # Approach from the open terrace. Finish just behind his left shoulder.
    return G.fahrt([(11,(91,-24,42,455,9,47,35)),(15,(128,-26,42,302,24,44,35)),(18.9,(x,y,z+1,140,44,38,36)),(22.8,(x,y,z+1,64,62,29,37)),(25.1,(x,y,z+1.35,17,75,14,39)),(26.9,(x+.33,y-.97,z+1.56,4.1,83,3,41)),(29.9,(x+.45,y-1.08,z+1.62,3.55,73,-10,42)),(32,(x+.45,y-1.08,z+1.62,3.55,59,-12,42))],t)
def world(s,t):
    c=cam(s,t); w=s.W; r=s.R
    crowd=pulse(t,3.04,6.65,.58,.47); priest=pulse(t,18.86,24.52,.68,.64)
    if crowd: lens=s.gedraenge_lupe(t,crowd)
    if t>12:
        w.kp_az=104-27*ramp(t,24.3,29.3)
        w.kp_kopf=(0.,0.)
        actor=G.kaiphas_figur(nod=.02-.38*ramp(t,25.9,28.6)+.025*math.sin(2*t),turn=.12*math.sin(t*1.12))
        r._vbo[id(w.m_kp[0])].write(actor.data().tobytes())
    if priest: lens=w.kaiphas_lupe(t,seite=116+30*ramp(t,18.6,25),el=6,dist=6.7,hell=2.15,menge=s.m_vorn)
    a=ramp(t,20.5,23.7)
    w.bild(c,t,menge=s.m_vorn if a else None,menge_a=a,kaiphas=2.1,ohne_klotz=t>26.7,nah=guards(s) if t>26.7 else None,fog=.00024)
    r.line(s.l_kp,K.BERN,3.2,pulse(t,15.95,24.66,.58,.7),emis=2.3,depth='vorn',vor=.02)
    w.schluss(c,t)
    o=Overlay(c)
    b=pulse(t,-1,6.36,.1,.56)
    if b:
        o.plate((80,909,534,1020),.88*b)
        o.text((103,925),'JERUSALEM','Inter-Bold.otf',43,TEXT,b,'l',5)
        o.text((105,981),'MONDAY MORNING   ·   c. AD 30','Inter-Bold.otf',20,AMBER,b,'l',1.8)
        G.schild(o,(15,0,100),'THE TEMPLE',pulse(t,1.02,4.2,.51,.57),dx=114,dy=-80,size=26)
    if crowd:G.lupe(o,lens,(434,528),248,c.px((*s.gd[:2],K.HOF+1)),1.,AMBER,'THE OUTER COURT',None,seite='u',ein=crowd)
    if priest:G.lupe(o,lens,(1468,531),263,c.px((s.kp[0],s.kp[1],s.kp[2]+2)),1.,AMBER,'CAIAPHAS','High priest' if t>=21.12 else None,seite='u',ein=priest)
    if t>12:G.uhr(o,1,1-ramp(t,24,25.6),marke=(5,'PASSOVER',1),spanne=(1,5,'4 DAYS',1-ramp(t,16,17),1))
    return r.end(o.im if o.used else None,bloom=.63,thr=.98,vig=.42)

def render(s,a,b,path):
    import subprocess
    with subprocess.Popen(['ffmpeg','-loglevel','error','-y','-f','rawvideo','-s','1920x1080','-r','30','-pix_fmt','rgb24','-i','-','-c:v','libx264','-preset','veryfast','-threads','3','-crf','15','-pix_fmt','yuv420p',path],stdin=subprocess.PIPE) as p:
        for i in range(a,b):
            im=world(s,i/30)
            p.stdin.write(im.tobytes())
            if i%15==0:print(i,time.time(),flush=True)

@lru_cache(None)
def guards(s):
    import innen
    g=D.Geo()
    f=G.soldat_figur()
    for x,y,z in s.S.sold:
        if not 31 < math.degrees(math.atan2(x-s.kp[0],y-s.kp[1])) < 119: continue
        a=math.atan2(.25*s.kp[1]-y,.25*s.kp[0]-x)
        innen.put(g,f,x,y,z,a)
    return s.R.mesh(g)
