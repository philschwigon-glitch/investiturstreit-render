from film import *
import moderngl as gl
from collections import defaultdict
os.environ['LP_NUM_THREADS']='5'
VS="""#version 330
uniform mat4 vp;uniform vec3 eye,sun,ambient,source,flame,haze;
uniform float fog;
in vec3 p,n,c;in float e;
in vec4 pos,pose,act,kind;
out vec3 light,relative,wp,normal;out vec4 shadowCoord;uniform mat4 lv;flat out float model;
mat2 rot(float a){float u=cos(a),v=sin(a);return mat2(u,v,-v,u);}
void main(){
 vec3 q=p,nn=normalize(n); float a=pose.x;
 if(kind.w>0.){
 float id=kind.w; float side=sign(q.x);
 if(id==2.){
 mat2 v=rot(-act.x);q.yz=vec2(0,1.48)+v*(q.yz-vec2(0,1.48));nn.yz=v*nn.yz;
 v=rot(pose.w);q.xy=v*q.xy;nn.xy=v*nn.xy;
 }
 if(id==3.||id==4.){
 float side=id==3.?-1.:1.;
 float r=id==3.?act.y:act.z;
 bool clap=r>3.;
 float closing=clap?r-4.:0.;
 if(clap)r=.94;
 mat2 v=rot(-.35*side*pose.y-r);
 vec2 center=vec2(0,1.31);
 if(q.z<1.07){
 mat2 u=rot(-.16-.37*abs(r));q.yz=vec2(0,1.07)+u*(q.yz-vec2(0,1.07));nn.yz=u*nn.yz;
 }
 if(clap){
  float k=clamp((1.31-q.z)*1.84,0.,1.);
  q.x-=side*.18*closing*k*k;
 }
 q.yz=center+v*(q.yz-center);nn.yz=v*nn.yz;
 }
 if(id==5.||id==6.){
 float side=id==5.?-1.:1.;
 float r=pose.y*side*.41;
 vec2 center=vec2(0,.768);
 mat2 v=rot(r);
 if(q.z<.39){
 mat2 u=rot(.36*max(0.,pose.z*side));q.yz=vec2(0,.414)+u*(q.yz-vec2(0,.414));nn.yz=u*nn.yz;
 }
 q.yz=center+v*(q.yz-center);nn.yz=v*nn.yz;
 }
 if(id<5.){
 mat2 v=rot(-act.w);q.yz=vec2(0,.76)+v*(q.yz-vec2(0,.76));nn.yz=v*nn.yz;
 q.z+=.017*pose.y*pose.y;
 }
 }
 mat2 turn=rot(a);q.xy=turn*q.xy;nn.xy=turn*nn.xy;
 q=pos.xyz+pos.w*q;
 vec3 V=eye-q;float dist=length(V);V/=max(.01,dist);
 if(dot(V,nn)<0.)nn=-nn;
 vec3 toL=source-q;float l=dot(toL,toL);
 float sunlit=max(dot(sun,nn),0.);
 float rim=pow(1.-clamp(dot(nn,V),0.,1.),3.);
 vec3 tint=c*kind.xyz;
 vec3 col=tint*(ambient*(.87+.20*nn.z)+vec3(1.,.839,.66)*sunlit*ambient.r*1.04+flame*(.19+max(0.,dot(normalize(toL),nn)))/(1.+.38*l));
 col+=ambient*rim*.111+e*tint;
 wp=q;normal=nn;shadowCoord=lv*vec4(q,1.);model=kind.w;light=col;relative=V*dist;
 gl_Position=vp*vec4(q,1.);
}"""
import licht
FS=licht.FS
PALETTES={
 'day':((.68,.73,.77),(.82,.83,.76),.018,(0,0,0)),
 'eve':((.65,.56,.52),(.97,.72,.48),.032,(.73,.42,.18)),
 'mist':((.5,.57,.60),(.74,.736,.68),.066,(0,0,0)),
 'rain':((.42,.51,.58),(.46,.555,.595),.043,(.16,.11,.08)),
 'night':((.34,.45,.66),(.066,.145,.265),.024,(1.60,.91,.39)),
 'room':((.39,.38,.43),(.12,.12,.17),.025,(1.96,1.26,.55)),
 'dawn':((.47,.53,.64),(.87,.64,.50),.034,(.81,.39,.17)),
 'snow':((.56,.64,.73),(.77,.823,.88),.035,(.65,.42,.22)),
 'dusk':((.35,.39,.53),(.47,.37,.38),.041,(1.24,.62,.22))}
class Studio:
 def __init__(s):
  s.ctx=g=gl.create_standalone_context(backend='egl');s.p=g.program(vertex_shader=VS,fragment_shader=FS)
  s.fb=g.simple_framebuffer((W,H),components=4,samples=int(os.getenv('SAMPLES','4')));s.out=g.simple_framebuffer((W,H),components=4)
  g.enable(gl.DEPTH_TEST);s.pool={};s.groups=defaultdict(list);s.rng=np.random.default_rng(772)
  licht.init(s)
  s.particles=s.rng.random((990,3))
 def store(s,key,data,bone=0):
  if key in s.pool:return
  g=s.ctx;d=data.data() if hasattr(data,'g') else data
  d,index=np.unique(d,axis=0,return_inverse=True);indices=g.buffer(index.astype("i4").tobytes())
  v=g.buffer(np.ascontiguousarray(d,'f'));b=g.buffer(reserve=64*4096)
  vao=g.vertex_array(s.p,[(v,'3f 3f 3f 1f','p','n','c','e'),(b,'4f 4f 4f 4f/i','pos','pose','act','kind')],indices)
  s.svao[key]=g.vertex_array(s.shadow,[(v,"3f 28x","p"),(b,"4f 4f 4f 4f/i","pos","pose","act","kind")],indices)
  s.pool[key]=vao,b,bone,v
 def put(s,key,pos=(0,0,0),yaw=0,sc=1,tone=(1,1,1),pose=(0,0,0),act=(0,0,0,0)):
  s.groups[key].append((*pos,sc,yaw,*pose,*act,*tone,s.pool[key][2]))
 def begin(s,t,cam,env='day',lamp=(-2,-2,2),fog=None):
  s.t=t;s.cam=cam;s.groups.clear();s.fb.use()
  am,h,d,fire=PALETTES[env];s.fb.clear(*h);p=s.p
  p['vp'].write(np.float32(cam.VP.T).tobytes());p['eye'].value=tuple(cam.eye)
  for k,v in [('sun',(-.59,-.48,.65)),('ambient',am),('source',lamp),('flame',fire),('haze',h)]:p[k].value=tuple(v)
  p['fog'].value=d if fog is None else fog
 def man(s,pos,yaw=0,typ='de',seed=0,step=None,look=0,pitch=0,left=0,right=0,lean=0,sc=1,tint=1,shadow=True,lod=False):
  phase=seed*4.399+s.t*1.65
  sc=sc*(1+.037*sin(seed*1.75));f=0 if step==None else sin(step);b=0 if step==None else cos(step)
  pose=(f,b,look+.074*sin(phase*.63));act=(pitch-.027+.023*sin(phase),left+.02*cos(phase),right+.021*sin(phase+.33),lean+.012*sin(phase*.91))
  shade=tint*(.94+.08*cos(seed*2.15));ton=(shade*(1+.045*sin(seed*3)),shade,shade*(1+.075*cos(seed*2)))
  keys=rig(s,typ,lod)
  if shadow:
   x,y,z=pos;s.put('shade',(x+.052,y+.069,z+.008),yaw,sc)
  for key in keys:s.put(key,pos,yaw,sc,ton,pose,act)
 def finish(s,weather=''):
  licht.render(s)
  s.ctx.copy_framebuffer(s.out,s.fb)
  im=np.frombuffer(s.out.read(components=3,alignment=1),np.uint8).reshape(H,W,3)[::-1].copy()
  if weather:
   t=s.t;rain=weather=='rain';q=s.particles
   z=(q[:,0]+.18);x=(q[:,1]*W+t*z*(110 if rain else 23)+12*np.sin(q[:,1]*10+t))%(W+25)-12
   y=(q[:,2]*H+t*z*(1180 if rain else 64))%(H+36)-18
   img=im.copy()
   for i,j,r in zip(x,y,z):
    if rain:cv.line(img,(int(i),int(j)),(int(i+2*r),int(j+16*r)),(196,209,221),1,cv.LINE_AA)
    else:cv.circle(img,(int(16*i),int(16*j)),int(26*r),(224,233,247),-1,cv.LINE_AA,4)
   cv.addWeighted(im,.79 if rain else .54,img,.21 if rain else .46,0,im)
  return im
def makeRig(typ,low):
 uk=typ in ['uk','brit'];suit=typ in ('civ','old','boy','cleric','woman')
 coat={'de':'747d75','sax':'687870','uk':'8b7750','brit':'937648','boy':'a86b40','old':'56433e','civ':'446076','woman':'725359','cleric':'252733','off':'52605b','spike':'59675f','winter':'64727a'}.get(typ,COAT)
 boot='30272a';belt='493226';trim='9e4236' if not uk and not suit else '584436';N=7 if low else 20
 skin='e6ad7a' if typ not in ['uk','old','off'] else 'd5966c'
 k=Kit();k.lathe((0,0,0),[(.221,.66),(.185,1.01),(.229,1.29),(.196,1.39),(.116,1.44)],coat,n=N)
 if typ in ['woman','cleric']:k.lathe((0,0,0),[(.318,.086),(.24,.70),(.185,1.05)],coat,n=N)
 k.lathe((0,0,1.397),[(.144,0),(.137,.088)],'eadaba' if suit else trim,n=N)
 if not low:
  k.lathe((0,0,1.445),[(.139,0),(.139,.031)],coat,n=N)
  if not suit:
   k.lathe((0,0,1.),[(.205,0),(.205,.083)],belt,n=N)
   k.box((0,-.209,1.042),(.077,.024,.056),GOLD)
   for a in [-1,1]:
    k.box((a*.173,0,1.378),(.143,.118,.043),coat)
    k.box((a*.242,0,1.380),(.025,.121,.049),trim)
    k.box((a*.108,-.175,1.013),(.108,.076,.124),belt)
    if typ not in ('off','brit'):
     k.rod((a*.164,.113,1.326),(a*.096,.191,1.08),.018,belt,n=5)
   if typ=='winter':
    k.box((0,.236,1.156),(.306,.14,.245),'75624f')
    k.rod((-.18,.235,1.29),(.18,.235,1.29),.061,'998565')
  if not suit:
   for a in [-1,1]:
    k.box((a*.118,-.184,1.038),(.108,.083,.05),'382922')
    k.ball((a*.118,-.229,1.034),.009,GOLD,n=5)
    k.rod((a*.16,-.145,1.34),(a*.115,-.178,1.1),.018,'583a2b',n=6)
    k.ball((a*.164,-.032,1.404),.015,GOLD,n=6)
   k.lathe((0,0,.68),[(.221,0),(.221,.014)],rgb(coat)*.7,n=N)
  for i in range(5):k.ball((0,-.211-i*.006,1.115+i*.062),.014,'e2ad59',n=6)
 yield 1,k
 k=Kit();k.lathe((0,0,1.45),[(.053,0),(.135,.047),(.169,.147),(.164,.251),(.129,.31),(.056,.341)],skin,n=N)
 k.lathe((0,.034,1.636),[(.153,.014),(.166,.092),(.107,.162)],'50372d',n=N)
 if low:
  for a in [-1,1]:k.box((a*.061,-.153,1.60),(.03,.033,.036),INK)
  for z in [1.71,1.77]:k.box((0,-.18,z),(.033,.02,.026),GOLD)
 if not low:
  for a in [-1,1]:
   k.ball((a*.064-.004,-.169,1.612),.0045,"fff1cc",.28,n=5)
   k.ball((a*.064,-.156,1.605),(.017,.013,.019),INK,n=7);k.ball((a*.158,0,1.59),(.026,.034,.04),skin,n=6)
   k.rod((a*.043,-.156,1.643),(a*.081,-.145,1.647),.005,'6c4530',n=5)
  if typ in ('off','old','brit'):
   for a in [-1,1]:k.rod((0,-.161,1.55),(a*.059,-.15,1.54),.014,'553526',n=6)
 if not suit:
  h='514c3a' if uk else ('373637' if typ=='spike' else ('909390' if typ=='de' else coat))
  k.lathe((0,0,1.672),[(.172,0),(.181,.059),(.194,.134),(.185,.146),(.044,.154)],h,n=N)
  k.lathe((0,0,1.682),[(.176,0),(.182,.044)],trim if typ!='de' else '777f78',n=N)
  if typ=='spike':k.lathe((0,0,1.815),[(.052,0),(.013,.109)],'a48a56',n=8)
  if uk or typ in ('off','spike'):k.box((0,-.168,1.69),(.234,.124,.022),'453633')
  if not low:
   k.ball((0,-.18,1.711),.019,'f5d399',n=7);k.ball((0,-.196,1.711),.009,'473c35',n=6)
   if not uk and typ!="spike":k.lathe((0,0,1.805),[(.193,0),(.192,.009)],trim,n=24)
   if not uk:k.ball((0,-.193,1.775),.015,'b83627',n=6)
 elif typ!='cleric':
  k.lathe((0,0,1.673),[(.234,0),(.234,.019),(.174,.029),(.151,.153)],'4e3a32' if typ!='boy' else '866349',n=N)
 yield 2,k
 for a in [-1,1]:
  k=Kit();x=.238*a
  k.lathe((x,0,.812),[(.08,0),(.079,.24),(.079,.26),(.088,.495),(.058,.55)],coat,n=7 if low else 10)
  if not low:k.lathe((x,0,.822),[(.083,0),(.083,.068)],rgb(coat)*.79,n=9)
  k.lathe((x,0,.695),[(.044,0),(.076,.044),(.07,.105),(.041,.139)],skin,n=8)
  yield (3 if a<0 else 4),k
  k=Kit();x=a*.103
  k.lathe((x,0,.08),[(.079,0),(.086,.305),(.086,.355),(.096,.69)],'48483f' if not uk else '766549',n=7)
  k.lathe((x,0,.04),[(.081,0),(.085,.322)],boot,n=7)
  if not low:k.lathe((x,0,.34),[(.093,0),(.093,.029)],'49362d',n=10)
  k.box((x,-.049,.056),(.157,.261,.112),boot)
  yield (5 if a<0 else 6),k
@lru_cache(None)
def rig(s,typ,low):
 if 'shade' not in s.pool:
  k=Kit();k.lathe((0,0,0),[(.28,0),(.24,.002)],'574b3d',n=10);s.store('shade',k)
 keys=[]
 for j,k in makeRig(typ,low):
  name=(typ,low,j);s.store(name,k,j);keys.append(name)
 return keys
def cam(a,b,u):
 v=mix(a,b,.15*u+.85*(u*u*(3-2*u)));return Cam(v[:3],*v[3:])
