from welt import *
from scipy.interpolate import PchipInterpolator
D.FS=D.FS.replace('uniform vec3 eye;', 'uniform sampler2D ink; uniform float written; uniform vec3 eye;').replace('float fg =','''
 if(abs(vp.z-.867)<.0001 && abs(vp.x)<.195 && abs(vp.y+.207)<.248){
  vec2 uv=vec2(.5-vp.x/.39,(vp.y+.455)/.496);
  float row=(vp.y+.38)/.041;
  float progress=floor(row+.64)+(.14-vp.x)/.28;
  float a=texture(ink,uv).r*(1.-smoothstep(written-.007,written+.002,progress));
  col*=mix(vec3(1.),vec3(.044,.026,.027),a);
 }
 float fg =''')
class Brief:
 def __init__(s):
  s.r=r=D.Renderer();k=Kit();rng=random.Random(3)
  for j in range(13):
   for x in [-2,2]:k.box((x,0,.123+j*.244),(.12,6,.24),rgb('65432f')*rng.uniform(.74,1.14))
   for x in (-1.47,1.47):k.box((x,1.43,.123+j*.244),(1.05,.14,.24),rgb('774e32')*rng.uniform(.78,1.12))
  for j in range(7):
   k.box((0,1.43,.11+j*.211),(1.9,.12,.207),'6f4731')
  k.box((0,1.55,2),(2.4,.04,1.04),'476687',.57)
  for x in [-.96,-.48,0,.48,.96]:k.box((x,1.34,2),(.05,.06,1.06),'36231d')
  for z in [1.459,1.97,2.52]:k.box((0,1.34,z),(2,.09,.052),'422b1f')
  for x in [-1.76,-1,1,1.76]:
   k.box((x,1.23,1.4),(.13,.21,2.8),'563725')
  k.box((0,0,-.05),(5,5,.1),'463126')
  for j in range(7):
   k.box((0,.121-j*.138,.822),(2.02,.136,.075),rgb('a06940')*rng.uniform(.72,1.05))
   for x in [-.925,.925]:k.lathe((x,.121-j*.138,.859),[(.007,0),(.007,.001)],'493225')
  for x in [-.9,.9]:
   for y in [-.65,.14]:k.box((x,y,.39),(.09,.09,.78),LEA)
  k.box((0,.5,.477),(.64,.5,.095),LEA);k.box((0,.74,.92),(.64,.06,.86),LEA)
  for x in [-.26,.26]:k.box((x,.55,.24),(.078,.08,.48),LEA)
  # Paper, folded envelope, pencil and field cup
  k.box((0,-.207,.864),(.39,.496,.006),'ffde9e')
  for i in range(4):k.box((.49,-.41,.865+i*.007),(.348,.217,.006),'d5b17a')
  for x in [.32,.66]:k.rod((x,-.306,.892),(.49,-.46,.892),.0014,'8e6441')
  k.ball((.49,-.456,.894),(.026,.026,.008),RED)
  k.rod((-.31,-.23,.87),(-.39,-.55,.87),.008,'78422b')
  k.lathe((-.65,-.19,.86),[(.085,0),(.097,.168),(.09,.17),(.082,.01)],'82929c')
  k.lathe((-.65,-.19,1.023),[(.099,0),(.099,.01)],'2e3946')
  k.lathe((-.65,-.19,1.005),[(.088,0),(.088,.001)],'2c150b')
  for j in range(10):
   def handle(a):return (-.73-.078*sin(a),-.19,.944+.069*cos(a))
   k.rod(handle(pi*j/10),handle(pi*(j+1)/10),.011,'748497')
  # lantern
  x,y=.54,-.055
  k.lathe((x,y,.86),[(.116,0),(.116,.025),(.096,.042),(.082,.087),(.104,.095)],'54402b')
  k.lathe((x,y,1.186),[(.115,0),(.12,.026),(.058,.075),(.05,.117),(.073,.128)],'493321')
  for a in range(4):
   u=a*pi/2+.63;k.rod((x+.087*cos(u),y+.087*sin(u),.947),(x+.087*cos(u),y+.087*sin(u),1.211),.009,'30221b')
  k.lathe((x,y,.955),[(.041,0),(.047,.06),(.016,.143),(.002,.18)],'ff912e',3.3)
  for j in range(12):
   def loop(a):return (x+.123*cos(a),y,1.213+.2*sin(a))
   k.rod(loop(pi*j/12),loop(pi*(j+1)/12),.006,'573b29')
  # Field post gear, timber frame and bed
  for x in [-1.6,1.6]:
   k.box((x,.28,.42),(.63,1.94,.18),'3b251d')
   k.box((x,.28,.55),(.6,1.86,.13),'6a6553')
   for y in [-.57,1.07]:
    k.box((x,y,.2),(.18,.18,.4),LEA)
   k.rod((x-.28,.94,.71),(x+.28,.94,.71),.149,'84745c')
   for j in range(7):k.box((x,-.55+j*.14,.64),(.645,.14,.08),['464a44','4c4e44'][j%2])
  for x in [-1.25,1.25]:
   k.box((x,1.08,1.97),(.58,.42,.072),LEA)
   for j in range(3):
    k.lathe((x-.17+j*.17,1.02,2.01),[(.059,0),(.059,.16),(.025,.205),(.025,.27)],['35433b','784137','635746'][j])
  for x in [-.96,.96]:
   for i in range(6):k.rod((x+i*.04*np.sign(x),1.205,1.395),(x*.83+i*.04*np.sign(x),1.23,2.53),.046,'554332')
  k.box((0,1.21,1.459),(2.14,.28,.064),'644832')
  for i in range(10):
   x=rng.uniform(-1.04,1.04)
   k.rod((x,1.49,1.48),(x+rng.uniform(-.13,.13),1.49,rng.uniform(1.51,1.76)),.009,'1c2936')
  k.lathe((-.403,-.068,.86),[(.072,0),(.066,.077),(.042,.091),(.042,.112)],'1b2826')
  k.lathe((-.403,-.068,.97),[(.047,0),(.046,.012)],GOLD)


  # seated writer
  k.lathe((0,.415,0),[(.23,.53),(.236,.91),(.284,1.219),(.232,1.296),(.14,1.34)],COAT)
  k.lathe((0,.387,1.298),[(.165,0),(.153,.083)],'783729')
  for j in range(4):k.ball((0,.157,1.227-j*.085),.02,GOLD)
  for a in [-1,1]:
   k.rod((a*.13,.43,.63),(a*.14,.018,.628),.104,COAT)
   k.rod((a*.14,.018,.63),(a*.14,.025,.095),.084,'404036')
   k.ball((a*.14,-.035,.095),(.1,.194,.095),INK)
   k.ball((a*.236,.405,1.209),.109,COAT)
   k.rod((a*.236,.405,1.21),(a*.34,.078,.969),.107,COAT)
   k.ball((a*.34,.078,.969),.105,COAT)
   k.rod((a*.196,.375,1.316),(a*.27,.365,1.267),.026,RED)
   k.box((a*.217,.381,1.312),(.143,.136,.038),'656c5d');k.box((a*.287,.381,1.311),(.024,.141,.041),RED)
  k.rod((.34,.078,.969),(.225,-.13,.934),.073,COAT)
  k.ball((.193,-.16,.914),(.094,.074,.047),FACE)
  s.fixed=k.mesh(r)
  h=Kit();head(h,(0,0,0));s.head=h.mesh(r)
  paper=Image.new('L',(1560,1984));g=ImageDraw.Draw(paper)
  f=ImageFont.truetype('/usr/share/fonts/opentype/urw-base35/Z003-MediumItalic.otf',122)
  for n,line in enumerate(['Liebe Eltern!', 'Es klingt kaum glaubhaft,','was ich euch jetzt berichte,','ist aber pure Wahrheit.', 'Kaum fing es an Tag', 'zu werden, erschienen']):
   tile=Image.new('L',(1800,164));ImageDraw.Draw(tile).text((12,113),line,font=f,anchor='ls',fill=255,stroke_width=1)
   tile=tile.crop((0,0,int(f.getlength(line)+36),164)).resize((1120 if n else 626,164))
   paper.paste(tile,(220,187+n*164))
  s.ink=r.ctx.texture(paper.size,1,paper.tobytes());s.ink.build_mipmaps();r.prog['ink'].value=7
  s.path=PchipInterpolator([-1,1.9,5.25,8.6,11.4],[[.02,-.31,.887,.60,204,62,33],[0,-.303,.885,.707,177,56,33],[0,-.242,.91,1.23,91,46,34],[0,.036,1.12,2.38,29,25,35],[0,.15,1.15,3.54,10,16,36]])
  r.env.update(sunDir=(.1,.7,.5),sunCol=(.14,.23,.39),skyCol=(.073,.089,.147),gndCol=(.048,.033,.036),stars=0.)
 def frame(s,t):
  r=s.r;after=t>14
  if not after:
   a=s.path(t);c=Cam(a[:3],*a[3:])
  else:c=camera((0,.015,1.155,2.77,27,19,33),(0,.2,1.32,1.87,9,10,35),ramp(t,18.1,25.9))
  u=1.31+t*.26 if not after else 4.18+(t-19)*.14;line=int(u);v=u-line
  x=.14-.28*min(1,v*1.14)+.28*ramp(v,.89,1);y=-.38+.041*(line+ramp(v,.89,1))+.006*sin(135*v);z=.869+.024*pulse(v,.865,1,.05,.06)
  hand=Kit();p=(x-.083,y+.014,z+.083)
  hand.rod((-.34,.078,.969),mix((-.34,.078,.969),p,.79),.066,COAT);hand.rod(mix((-.34,.078,.969),p,.78),mix((-.34,.078,.969),p,.93),.061,LEA);hand.ball(p,(.075,.068,.064),FACE)
  hand.rod((x-.022,y+.003,z+.03),(x-.218,y+.032,z+.30),.009,'331b0f')
  hand.rod((x,y,z),(x-.022,y+.003,z+.03),.003,'26201e')
  h=hand.data()
  if not hasattr(s,'arm'):s.arm=r.mesh(h)
  else:r._vbo[id(s.arm[0])].write(h.tobytes())
  m=M((.009*sin(t),.295,1.523+.006*sin(t*2)),.36*x-.12+.34*ramp(t,21.8,24.3))
  a=.39+.044*sin(t*1.58)-.23*(ramp(t,22,24) if after else 0)
  m[:3,:3]=m[:3,:3]@A([[1,0,0],[0,cos(a),-sin(a)],[0,sin(a),cos(a)]])
  light=(.54,-.055,1.114)
  r.lights=[(light,2.35,tuple(A([1.71,1.,.44])*(1+.009*sin(4*t)))),((-.4,.95,2.04),2.6,(.14,.27,.54)),((-.6,-.62,1.71),2.7,(.31,.2,.13))]
  r.shadow(light,[(s.head,m),s.arm],dir=(-.6,.03,-.08),fov=132,soft=.012,size=1024)
  r.begin(c,sky=0,innen=.97,fog=.019)
  s.ink.use(7);r.prog['written'].value=line+min(1,v*1.14)
  r.draw(s.fixed);r.draw(s.head,m);r.draw(s.arm)
  im=r.end(bloom=.83,thr=.93,vig=.56).copy()
  if after:stamp(im,'JOSEF WENZL','18 YEARS OLD' if t>=22.94 else ' ',pulse(t,21.04,24.5,.49,.35))
  else:stamp(im,'28 DEC 1914','BELGIUM' if t>=11.96 else 'FIELD POST',pulse(t,7.44,10.81,.55,.4))
  return im
if __name__=='__main__':main(Brief,[(0,329,'desk'),(564,744,'face')])
