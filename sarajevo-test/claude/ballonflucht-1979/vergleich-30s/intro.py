"""Vergleich 0–30 s. Aufruf im eigenen Ordner: python intro.py 0 900 | ffmpeg -f rawvideo -pix_fmt rgb24 -s 1280x720 -r 30 -i - -i '../audio/Ballonflucht komplett.mp3' -t 30 -c:v libx264 -crf 17 -pix_fmt yuv420p -c:a aac -b:a 192k vergleich.mp4"""
import sys,os,math
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'code'))
os.environ['LP_NUM_THREADS']='6'
import drei as D
from drei import Cam,Renderer,ramp,pulse,Overlay,AMBER,TEXT,np,Image
import c00_cold_open as co
import modelle as m
from functools import lru_cache
D.W,D.H=1280,720
if not Path(D.INTER+'Inter-Bold.otf').exists():
    @lru_cache(None)
    def font(n,s):
        p='/usr/share/fonts/truetype/artifacts/inter/Inter_700Bold.ttf'
        return D.ImageFont.truetype(p if Path(p).exists() else 'DejaVuSans-Bold.ttf',round(s))
    D.font=co.font=font

def camera(t,h):
    # Anschluss auf der Achse der Aufhaengung, dann im Bogen zur Mutter
    shots=[
    (0,5.05,(0,0,14,103,34,26),(0,0,13,52,7,9)),
    (5.05,11.73,(0,0,1.19,4.76,6,36),(.06,-.07,1.32,3.37,-71,16)),
    (11.73,14.18,(.29,-.29,1.53,1.40,-114,17),(.29,-.29,1.54,1.12,-125,14)),
    (14.18,18.22,(0,0,.92,4.24,-116,13),(0,0,1.04,4.6,-135,4)),
    (18.22,22.43,(0,0,6,15,-139,-13),(7,-2,14,55,-162,4)),
    (22.43,29.52,(0,0,15,46,-165,13),(0,0,18,18,-218,-7)),
    (29.52,31,(0,0,14,68,-218,19),(0,0,12,168,-202,36))]
    for a,b,start,end in shots:
        if t<b:
            u=(t-a)/(b-a)
            if a==18.22:u=min(1,u*1.52)
            k=.35*u+.65*u*u*(3-2*u) if a!=18.22 else 1-(1-u)**2.6
            x,y,z,d,r,e=np.array(start)+(np.array(end)-start)*k
            return Cam((x,y,h+z),d,r,e)

# Nahtschatten, schmale helle Kanten und Falten im Stoff. Position relativ zum Licht.
D.FS=D.FS.replace("float fg =","""
  vec3 local = vp-pl[2].xyz;
  if (local.z>.35 && ve>.01 && length(local.xy)<10.3) {
      float u=atan(local.y,local.x)*7.0028175;
      float seam=abs(fract(u+.5)-.5);
      float a=smoothstep(.0,.06,seam);
      float fold=sin(u*6.283+.23*sin(local.z*1.7));
      col*=.89+.10*fold+.04*sin(19.*u+sin(local.z*2.))+.11*a;
      col*=.69+.31*a;
      col+=.048*exp(-1200.*pow(abs(seam-.055),2.));
  }
  if(local.z < -2.825) col*=.36+.64*smoothstep(.5,1.45,length(local.xy));
  float fg =""")
class Film:
    tag=co.ColdOpen.tag2
    def __init__(self):
        self.R=R=Renderer()
        w=co.Welt(); self.h=h=w.h0
        self.land=R.mesh(w.terrain(-720,720,-720,720,8.,canopy=14.,tree_r=380.,skirt=4.))
        trees,ins=w.trees(390.)
        keep=co.welt.freihalten(ins,[camera(i/10,h) for i in range(300)],10,3,0)
        self.trees=R.mesh(trees,ins[keep & ((ins[:,0]**2+ins[:,1]**2>62**2) | (ins[:,1]>-15))])
        self.M=np.eye(4);self.M[2,3]=h
        self.env=[R.mesh(g) for g in m.envelope()[0]]
        self.plate=R.mesh(m.platform())
        self.rail,self.rope=[R.lines([l+np.array([0,0,h],'f') for l in lines]) for lines in (m.rails(),m.ropes())]
        self.cast={k:R.mesh(g) for k,g in m.gruppe().items()}
        L,B,_,_=m.building()
        self.block=R.lines(L);self.windows=R.lines(B)
    def frame(self,t):
        R,h,M=self.R,self.h,self.M
        cam=camera(t,h)
        wide=ramp(cam.dist,5,32)
        R.env.update(sunCol=(.67,.88,1.38),skyCol=(.19,.25,.42),fogCol=(.067,.116,.195))
        R.lights=[((1.1,-1.7,h+2.55),11,(.91,.54,.24)),((-.85,.72,h+2.4),5,(.64,.37,.19)),((0,0,h+3),42,(.47,.24,.10))]
        if 5.05<=t<18.22:
            for k,g in m.gruppe(w=.82,ph=t*1.64,blick=.39*pulse(t,7.8,11,.83,1)).items():
                R._vbo[id(self.cast[k][0])].write(g.data().tobytes())
        near=5.05<=t<18.22
        if near:
            R.shadow(R.lights[0][0],[(g,M) for g in self.cast.values()]+[(self.plate,M)],dir=(-1.1,1.7,-1.45),fov=83,soft=.055,size=1024)
        R.begin(cam,sky=1.,fog=.0029,innen=.88 if near else 0)
        R.draw(self.land);R.draw(self.trees)
        def gl(v):return (v,.54*v,.135*v)
        R.draw(self.plate,M,glow=gl(.38*pulse(t,15,16.3,.22,.46)))
        for i,(k,mesh) in enumerate(self.cast.items()):
            a,b=(7.94,9.24) if k in ('guenter','peter') else (9.21,10.43) if k in ('doris','petra') else (10.34,11.79)
            v=.32*pulse(t,a,b,.21,.42)
            if k=='baby':v+=.046*pulse(t,11.73,14,.32,.78)
            R.draw(mesh,M,glow=gl(v))
        v=pulse(t,16.26,18.18,.27,.54)
        R.line(self.rail,(.87+.13*v,.84-.18*v,.71-.54*v),.019+.007*v,1,.68+v,meters=True)
        R.line(self.rope,(.74,.72,.68),.028,1,.57,meters=True)
        for i,mesh in enumerate(self.env):
            v=pulse(t,[26.09,27.29,28.2][i],[27.58,28.57,29.51][i],.2,.43)
            R.draw(mesh,M,emis=.26+.15*wide+.68*v,glow=gl(.059*v))
        o=Overlay(cam)
        self.tag(o,(.68,-.68,h+.13),'STEEL PLATE',pulse(t,15,18.12),359,-43,24,sub='1.4 × 1.4 m')
        self.tag(o,(.7,-.47,h+1.08),'CLOTHESLINE',pulse(t,16.24,18.12),-242,-58,24)
        v=pulse(t,20.44,22.41,.26,.38)
        if v>0:
            B=M.copy();B[:2,3]=(17,-6);B[2,2]=max(.001,ramp(t,20.44,21.08))
            R.lprog['VP'].write((cam.VP@B).T.astype('f4').tobytes())
            R.line(self.block,(.52,.76,1),1.6,v,1.55)
            R.line(self.windows,(.58,.78,1),1,.71*v,1.2)
            o.text((300,47),'8 STOREYS','Inter-Bold.otf',19,TEXT,v,'m',2.)
        return R.end(o.im if o.used else None,bloom=.82,vig=.42)
if __name__=='__main__':
    f=Film()
    if len(sys.argv)==3:
        for i in range(*map(int,sys.argv[1:])):
            sys.stdout.buffer.write(f.frame(i/30).tobytes())
            if i%60==0:print(i,file=sys.stderr,flush=True)
    else:
        for j,t in enumerate(map(float,sys.argv[1:])):
            Image.fromarray(f.frame(t)).resize((480,270)).save('/tmp/f%02d.jpg'%j,quality=94)
