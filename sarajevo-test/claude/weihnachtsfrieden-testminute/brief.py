from welt import *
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
  k.rod((.34,.078,.969),(.225,-.13,.934),.073,COAT)
  k.ball((.193,-.16,.914),(.094,.074,.047),FACE)
  s.fixed=k.mesh(r)
  h=Kit();head(h,(0,0,0));s.head=h.mesh(r)
  s.ink=[]
  for j in range(5):
   path=[]
   for i in range(255):
    path.append([.14-i*.0011+.003*sin(.83*i+1.6),-.38+j*.041+sin(i*.83)*(.003+.003*sin(.17*i+j))+.011*sin(i*.243+j)**15+.002*cos(i*.09),.868])
   s.ink.append(r.lines(A(path,'f')))
  r.env.update(sunDir=(.1,.7,.5),sunCol=(.14,.23,.39),skyCol=(.073,.089,.147),gndCol=(.048,.033,.036),stars=0.)
 def frame(s,t):
  r=s.r;after=t>14
  if not after:
   c=camera((0,-.27,.91,.85,-46,58,32),(0,.03,1.164,2.72,-8,23,34),ramp(t,-1.7,11.9))
  else:c=camera((0,.015,1.155,2.77,27,19,33),(0,.2,1.32,1.87,9,10,35),ramp(t,18.1,25.9))
  u=1.6+t*.216 if not after else 4.12+(t-19)*.14;line=int(u);v=u-line
  x=.14-.28*min(1,v*1.14)+.28*ramp(v,.89,1);y=-.38+.041*(line+ramp(v,.89,1))+.006*sin(135*v);z=.869+.024*pulse(v,.865,1,.05,.06)
  hand=Kit();p=(x-.066,y+.018,z+.084)
  hand.rod((-.34,.078,.969),mix((-.34,.078,.969),p,.79),.066,COAT);hand.rod(mix((-.34,.078,.969),p,.78),mix((-.34,.078,.969),p,.93),.061,LEA);hand.ball(p,(.075,.068,.064),FACE)
  hand.rod((x,y,z),(x-.126,y+.035,z+.319),.009,'331b0f')
  hand.rod((x,y,z),(x-.012,y+.003,z+.03),.005,'865130')
  h=hand.data()
  if not hasattr(s,'arm'):s.arm=r.mesh(h)
  else:r._vbo[id(s.arm[0])].write(h.tobytes())
  m=M((.009*sin(t),.295,1.523+.006*sin(t*2)),.36*x-.12)
  a=.39+.044*sin(t*1.58)-.23*(ramp(t,22,24) if after else 0)
  m[:3,:3]=m[:3,:3]@A([[1,0,0],[0,cos(a),-sin(a)],[0,sin(a),cos(a)]])
  light=(.54,-.055,1.114)
  r.lights=[(light,2.35,tuple(A([1.71,1.,.44])*(1+.034*sin(8*t)+.021*sin(14*t)))),((-.4,.95,2.04),2.6,(.14,.27,.54)),((-.6,-.62,1.71),2.7,(.31,.2,.13))]
  r.shadow(light,[(s.head,m),s.arm],dir=(-.6,.03,-.08),fov=132,soft=.012,size=512)
  r.begin(c,sky=0,innen=.97,fog=.019)
  r.draw(s.fixed);r.draw(s.head,m);r.draw(s.arm)
  for j in range(line+1):r.line(s.ink[j],(.156,.089,.043),.00177,1,.66,meters=True,to=min(1,v*1.14) if j==line else 1)
  im=r.end(bloom=.83,thr=.93,vig=.56).copy()
  if after:stamp(im,'JOSEF WENZL','18 YEARS OLD' if t>=22.94 else ' ',pulse(t,21.04,24.5,.49,.35))
  else:stamp(im,'28 DEC 1914','BELGIUM' if t>=11.96 else 'FIELD POST',pulse(t,7.44,10.81,.55,.4))
  return im
if __name__=='__main__':main(Brief,[(0,329,'desk'),(564,744,'face')])
