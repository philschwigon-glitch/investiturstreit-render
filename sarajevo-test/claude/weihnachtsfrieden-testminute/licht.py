"""Ortsfeste Oberflächen mit Mipmaps, gerichtete Lichtquelle und Tiefenschatten."""
from film import *
def materials(g):
 rng=np.random.default_rng(181)
 def noise(n,m):
  a=rng.standard_normal((n,m)).astype('f')
  return cv.resize(cv.copyMakeBorder(a,1,1,1,1,cv.BORDER_WRAP),((m+2)*1024//m,(n+2)*1024//n),interpolation=cv.INTER_CUBIC)[1024//n:-1024//n,1024//m:-1024//m]
 grains=noise(1024,1024)
 earth=136+noise(4,4)*10+noise(16,16)*12+noise(64,64)*9+noise(256,256)*9+grains*15
 wood=137+noise(128,8)*14+noise(32,8)*8+grains*9
 stone=np.zeros((1024,1024),'f')+69
 for j in range(32):
  for i in range(-1,17):
   x=64*i+32*(j%2);y=32*j;v=rng.uniform(113,169)
   cv.rectangle(stone,(x+1,y+1),(x+62,y+30),v,-1)
   cv.line(stone,(x+2,y+2),(x+61,y+2),v+29,2)
 tex=g.texture((1024,1024),3,np.uint8(np.clip(np.dstack([earth,wood,stone+grains*9]),0,255)).tobytes())
 tex.build_mipmaps();tex.use(1);return tex
FS="""#version 330
in vec3 light,relative,wp,normal;in vec4 shadowCoord;
flat in float model;
uniform float fog,mode,seconds;
uniform vec3 haze;
uniform sampler2DShadow depthmap;
uniform sampler2D grain;
out vec4 outColor;
void main(){
 vec2 uv=gl_FragCoord.xy/vec2(1920.,1080.)-.5;
 vec3 n=normalize(normal);
 vec3 sc=shadowCoord.xyz*.5+.5;
 float factor=smoothstep(.0,.11,min(min(sc.x,sc.y),min(1.-sc.x,1.-sc.y)));
 vec2 slope=vec2(dFdx(sc.z),dFdy(sc.z));
 vec2 a=dFdx(sc.xy),b=dFdy(sc.xy);
 float den=max(abs(a.x*b.y-b.x*a.y),1e-14);
 float dz=min(.001, .00052*(abs(slope.x*b.y-slope.y*a.y)+abs(a.x*slope.y-b.x*slope.x))/den);
 sc.z-=.000055+dz;
 float s=texture(depthmap,sc);
 float visibility=mix(1.,s,factor);
 float d=length(relative);
 vec2 p=vec2(wp.x+wp.y*.29,wp.z+.43*wp.y);
 vec3 m=texture(grain,p*vec2(.34,1.52)).rgb;
 vec3 u=texture(grain,wp.xy*.16).rgb;
 float soil=texture(grain,wp.xy*.032).r;
 float tex=.86+.27*m.g;
 if(abs(n.z)>.85){
  tex=.65+.44*u.r+.24*soil;
  if(mode==1. && abs(wp.z)<.003)tex=.57+.78*u.b;
  if(mode>=2. && abs(wp.z)<.003)tex=.38+.66*u.r+.47*soil;
 }
 if(model>.5)tex=1.;
 vec3 lit=light*tex;
 lit*=mix(vec3(.47,.55,.68),vec3(1.),visibility);
 if(mode>2.5 && model<.5 && n.z>.82){
  if(abs(wp.z)<.002 && mode>3.5){
   float ice=smoothstep(.48,.71,u.r*.66+soil*.34);
   lit+=vec3(.132,.178,.225)*ice;
  }
  if(abs(wp.z+1.2555)<.004 || abs(wp.z+.8755)<.004){
   vec2 ripple=vec2(wp.x+seconds*.12,wp.y+.083*seconds);
   float glint=texture(grain,ripple*vec2(.71,.48)).g;
   float fresnel=pow(1.-clamp(abs(relative.z)/d,0.,1.),2.);
   lit=mix(lit,vec3(.48,.61,.68),fresnel*.42)+vec3(.13,.21,.23)*smoothstep(.59,.79,glint);
  }
 }
 float f=1.-exp(-d*fog*.82);
 vec3 col=mix(lit,haze,f);
 col=(col-vec3(.32)) * 1.095 + vec3(.32);
 col=max(col,vec3(.0));
 col=col*(1.105-.64*dot(uv,uv))+vec3(.013,.019,.034);
 outColor=vec4(col,1.);
}"""
def init(s):
 g=s.ctx
 from buehne import VS
 s.shadow=g.program(vertex_shader=VS,fragment_shader="#version 330\nvoid main(){}")
 s.svao={}
 s.tex=materials(g);s.p['grain']=1
 s.depth=g.depth_texture((1536,1536));s.depth.repeat_x=False;s.depth.repeat_y=False
 s.buf=g.framebuffer(depth_attachment=s.depth)
 s.p['depthmap']=2
 s.sky=g.program(vertex_shader="""#version 330
 out vec2 tex;
 void main(){vec2 a=vec2((gl_VertexID<<1)&2,gl_VertexID&2);tex=a;gl_Position=vec4(a*2.-1.,.99999,1.);}""",fragment_shader="""#version 330
 in vec2 tex;uniform vec3 horizon;uniform float offset;out vec4 color;
 void main(){
 float h=clamp(tex.y-offset,0.,1.);vec2 p=(tex-vec2(.735,offset+.09))*vec2(1.777,1.);
 float sun=exp(-dot(p,p)*14.);
 vec3 sky=mix(horizon,horizon*vec3(.41,.6,.87),smoothstep(.0,.68,h));
 color=vec4(sky+vec3(.013,.019,.034)+vec3(1.,.75,.41)*sun*.32*horizon.r,1.);}""")
 s.skyvao=g.vertex_array(s.sky,[])
def render(s):
 p=s.p;cam=s.cam
 radius=9 if cam.dist<8 else 23 if cam.dist<20 else 65 if cam.dist<55 else 135
 for a,b,r in [(369,378,23),(405,418,42),(418,454,34),(454,464,22),(493,504,25),(521,529,83),(536,545,21),(545,555,14),(574,582,18),(582,595,41),(619,633,46),(729,737,40),(879,885,41),(939,949,10),(949,959,41),(975,979.1,41),(1012,1020,15)]:
  if a<=s.t<b:radius=r;break
 # Fixed axes and texel snapping avoid shadow crawl
 L=D.lookat(np.array([-.62,-.51,.71])*100,np.zeros(3))
 L[:2,:3]/=radius; L[2,:3]/=-138; L[:3,3]=-L[:3,:3]@cam.target
 L[:2,3]=np.round(L[:2,3]*768)/768
 p['lv'].write(np.float32(L.T).tobytes())
 views=[]
 for key,rows in s.groups.items():
  vao,b,_,_=s.pool[key];b.write(np.asarray(rows,'f').tobytes());views.append((vao,len(rows),key))
 s.buf.use();s.buf.clear(depth=1)
 s.shadow['vp'].write(np.float32(L.T).tobytes())
 for vao,n,key in views:
  if key!='shade':s.svao[key].render(instances=n)
 s.fb.use();s.depth.use(2)
 s.sky['horizon'].value=p['haze'].value
 s.sky['offset'].value=.5+math.tan(math.radians(min(70,cam.el)))/2/math.tan(math.radians(cam.fov/2))
 s.skyvao.render(vertices=3)
 p['vp'].write(np.float32(cam.VP.T).tobytes())
 p['mode']=1. if any(k in s.groups for k in ('yard','town','station','place','court','village')) else 2.
 p['seconds']=s.t
 if 'patch' in s.groups or any(str(k).startswith('field') for k in s.groups):p['mode']=4. if s.t>740 else 3.
 for vao,n,key in views:
  if key!='shade':vao.render(instances=n)
