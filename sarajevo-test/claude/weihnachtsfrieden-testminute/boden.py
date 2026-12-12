"""Verwitterte Feldränder, Pfützen und Erdaufwürfe in Weltkoordinaten."""
from welt import *
def scars(k,winter=False):
 rng=random.Random(632)
 for i in range(165):
  x=rng.uniform(-54,54);y=rng.uniform(2.4,39.6)
  if abs(x)<2:continue
  r=rng.uniform(.25,1.66)
  a=np.linspace(0,2*pi,12,endpoint=False)
  b=np.asarray([rng.uniform(.72,1.18) for _ in a])
  u,v=r*b*np.cos(a),r*.63*b*np.sin(a)
  c=rgb(rng.choice(['796b54','716958','635848','665540','625846']))
  for j in [0,1]:
   z=.006+.007*j+.00003*i
   q=np.array([x+u*(1-.32*j),y+v*(1-.32*j),z+0*a]).T
   k.g.tris(np.stack([np.tile([x,y,z],(12,1)),q,np.roll(q,1,axis=0)],1),c*(1 if not j else .79))
  if i%4==0:
   for j in range(3):
    dx=x+r*rng.random()
    k.rod((dx,y,.047),(dx+.36,y+rng.uniform(-.72,.72),.04),.038,'584838',n=4)
 for j in range(56):
  x=rng.uniform(-52,52);y=rng.choice([rng.uniform(-26,-3),rng.uniform(45,76)])
  if j%8==0:treebroken(k,x,y,rng)
  for a in range(3):
   k.lathe((x+rng.random()*1.8,y+rng.random(),.017),[(.9,0),(.72,.36),(.12,rng.uniform(.49,1.32))],'544e37',n=6)
 for i in range(2):
  for j in range(161):
   x=rng.uniform(-43,43);y=rng.uniform(1.6,2.4);y=42-y if i else y
   r=rng.uniform(.14,.6)
   k.lathe((x,y,-.04),[(r,0),(.62*r,.14),(.31*r,.21)],rng.choice(['715947','68543e','524233','7e715b']),n=6)
   if winter and j%2==0:k.lathe((x,y,.158),[(r*.36,0),(.19*r,.044)],'c7c9bd',n=6)
def treebroken(k,x,y,rng):
 h=rng.uniform(2,5)
 k.rod((x,y,0),(x+.18,y,h),.14,'3a3230',n=6)
 for j in range(4):k.rod((x+.1,y,h*.56),(x+rng.uniform(-2,2),y+rng.uniform(-1,1),h*rng.uniform(.61,1.31)),.051,'45352a',n=4)
def planks(k,y,sign,wet):
 r=random.Random(19+int(y+sign))
 for j in range(-18,19):
  x=1.57*j
  for i in range(3):
   k.rod((x,y+sign*.915,-.24-.48*i),(x,y+sign*.899,-.24-.48*i),.024,'282526',n=5)
  if j%3==0:
   k.rod((x,y+sign*.93,-.62),(x+.99,y+sign*.934,-.041),.049,'543620',n=5)
  if j%4==1:
   k.box((x+.51,y+sign*.844,-1.34),(.68,.33,.62),'654d37')
   for i in [-1,1]:k.box((x+.51+i*.21,y+sign*.84,-1.34),(.058,.37,.659),'453626')
  for i in range(3):
   xx=x+r.uniform(-.65,.65)
   k.box((xx,y+sign*.764,-1.655+wet),(.11+r.random()*.24,.012,.008),'849191')
