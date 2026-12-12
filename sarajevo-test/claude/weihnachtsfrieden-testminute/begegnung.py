from stellung import *
RANGES=[(939,946),(946,959),(959,971),(1001,1012),(1012,1020)]
def rx(a):return A([[1.,0,0],[0,cos(a),-sin(a)],[0,sin(a),cos(a)]])
def rz(a):return Rz(a)
def rodmat(start,end):
 v=A(end)-start;m=np.linalg.norm(v);d=v/max(.001,m)
 x=np.cross(d,[1,0,0]);x=x/max(.001,np.linalg.norm(x));y=np.cross(d,x)
 return np.column_stack((x,y,v))
def stick(k,colour):
 k.lathe((0,0,0),[(.076,-.012),(.087,.13),(.082,.93),(.071,1.04)],colour,n=9)
def hedge(k):
 rng=random.Random(938)
 for j in range(77):
  y=j*.61-2;x=5.5+.62*sin(y*.72)
  k.rod((x,y,0),(x+.16,y,1.38),.06,'483927')
  for b in [-1,1]:k.rod((x,y,.78),(x+b*.28,y+.46*b,rng.uniform(1.38,1.94)),.024,'473524')
  for l in [-1,1]:
   k.rod((x,y,.42),(x+.14*l,y+.51*l,1.43),.029,'453421')
   for j2 in range(3):
    bx=x+l*rng.uniform(.08,.39);by=y+rng.uniform(-.24,.24);h=rng.uniform(.54,1.39)
    k.lathe((bx,by,.12),[(.24,0),(.39,h*.42),(.31,h*.8),(.09,h)],rng.choice(['434421','675734','46442b','474731','393a27']),n=6)
    if j2==1:k.rod((bx,by,h*.57),(bx+l*.19,by+.169,h+.34),.014,'332726',n=4)
def field(k):
 ground(k,.125,True);nightlights(k);hedge(k)
def small(k):
 k.box((0,0,0),(.126,.114,.051),'f6e1c4',.33)
 k.box((0,0,.03),(.13,.04,.019),'983423',.24)
def cigars(k):
 for j in [-1,1]:
  k.rod((j*.031,-.084,0),(j*.031,.084,0),.021,'864827',.26)
  k.rod((j*.031,.021,0),(j*.031,.038,0),.024,'f0b350',.29)
def lampions(k):
 for j in [-1,1]:
  for i in range(-4,5):candle(k,i*1.57,21+j*19.66,.319)
class Meeting(Base):
 def __init__(s):
  super().__init__();s.kit('patch',field);s.kit('pack',small);s.kit('cigars',cigars);s.kit('wax',lampions)
  s.kit('music',lambda k:k.box((0,0,0),(.177,.059,.046),'ceb487',.42))
  s.kit('shade',lambda k:k.lathe((0,0,0),[(.31,0),(.294,.001)],'493d2d',n=10))
  s.data={}
  for typ in ['uk','sax']:
   for j,k in makeRig(typ,False):
    if j in [3,4]:continue
    s.data[typ+str(j)]=k.data()
   k=Kit();stick(k,'8a764f' if typ=='uk' else '6b7672');s.data[typ+'arm']=k.data()
  k=Kit();k.ball((0,0,0),.078,'e0a578',n=10);s.data['hand']=k.data()
  for name,mesh in s.data.items():
   v,index=np.unique(mesh,axis=0,return_inverse=True)
   s.data[name]=(v,index)
  s.no=0
 def item(s,name,T,offset):
  r=s.r;n=('dyn',s.no,name);s.no+=1;d,idx=s.data[name]
  if n not in r.pool:
   g=r.ctx;v=g.buffer(d.tobytes());b=g.buffer(reserve=64);ix=g.buffer(idx.astype('i4').tobytes())
   vao=g.vertex_array(r.p,[(v,'3f 3f 3f 1f','p','n','c','e'),(b,'4f 4f 4f 4f/i','pos','pose','act','kind')],ix)
   r.svao[n]=g.vertex_array(r.shadow,[(v,"3f 28x","p"),(b,"4f 4f 4f 4f/i","pos","pose","act","kind")],ix)
   r.pool[n]=vao,b,0,v
  a=d.copy();a[:,:3]=d[:,:3]@T.T+offset;a[:,3:6]=d[:,3:6]@T.T
  r.pool[n][3].write(a.tobytes());r.put(n)
 def actor(s,t,pos,brit,phase,stand=1,walk=0,contact=None,hand=-1,face=0,pitch=0,music=False):
  typ='uk' if brit else 'sax';rot=-1.26 if music else (0 if brit else pi)
  T=rz(rot)@rx(1.515*(1-stand));O=A(pos)+[0,0,.214*(1-stand)]
  O[2]+=.772*(cos(max(0,1.515*(1-stand*1.67)))-cos(1.515*(1-stand)))
  s.item(typ+'1',T,O)
  def trans(v):return O+T@v
  a=1.48;R=T@rz(face+.074*sin(t*1.86+phase))@rx(pitch+.033*sin(t*1.35+phase)+.29*(1-stand))
  s.item(typ+'2',R,trans([0,0,a])-R@[0,0,a])
  for j in [-1,1]:
   angle=(1.515*(1-stand)+j*walk*.15 if stand<.01 else max(0,1.515*(1-stand*1.67))+j*walk*.385*stand)
   L=rz(rot)@rx(angle)
   joint=trans([0,0,.772]);joint[2]=.214*(1-stand)+cos(angle)*.772
   if music:joint[2]=pos[2]+.772
   if stand<.25:
    limb=s.data[typ+('5' if j<0 else '6')][0];z=limb[:,2];mask=np.clip((.38-z)/.38,0,1)
    bend=.46*max(0.,j*walk)*(1-stand*4)
    back=limb.copy();limb[:,1]-=bend*mask;limb[:,2]+=.38*bend*mask
    s.item(typ+('5' if j<0 else '6'),L,joint-L@[0,0,.772]);limb[:]=back
   else:s.item(typ+('5' if j<0 else '6'),L,joint-L@[0,0,.772])
   shoulder=trans([.238*j,0,1.314])
   goal=trans([.264*j,-.124-j*walk*.125*(.4+stand*.6),.789-.028*sin(phase+t)])
   if stand<1:goal=mix(A([shoulder[0]+j*.127,shoulder[1]+(-1 if brit else 1)*(.378+.12*walk*j),.094]),goal,stand)
   if contact is not None and j==hand:goal=mix(goal,contact[0],contact[1])
   if music:goal=trans([j*.102,-.213,1.509])
   v=goal-shoulder;d=np.linalg.norm(v);v=v/d
   e=A([.74*j*(-1 if not brit else 1),.47*(1 if brit else -1),-1])
   e=e-v*np.dot(e,v);e=e/np.linalg.norm(e)
   elbow=shoulder+v*d*.5+e*math.sqrt(max(.0003,.289**2-d*d*.25))
   for lo,hi in [(shoulder,elbow),(elbow,goal)]:s.item(typ+'arm',rodmat(lo,hi),lo)
   s.item('hand',np.eye(3),goal)
  if not music:
   for off in [0,.38,.77,1.15]:
    if off==0 or stand<.99:s.r.put('shade',(pos[0],pos[1]+off*(1-stand),.011+.002*off),0,1.08*(1-stand) if off else 1.)
 def __call__(s,t):
  s.no=0;r=s.r
  lo,hi,C,D=next(row for row in [
   (939,943.6,(-.53,3.13,.37,5.98,57,22,38),(-.46,6.39,.38,5.78,68,17,38)),
   (943.6,949,(-.91,5.52,.62,5.2,116,7,37),(-1,7.5,1.07,6.52,153,9,35)),
   (949,954,(-1,10,1,16,104,39,32),(-1,15,0,37,87,42,37)),
   (954,959,(-.56,27,0,25,79,35,37),(-.8,21,1,8,66,21,36)),
   (959,964.25,(-.72,21,1.21,5.67,80,16,36),(-1,21,1.23,3.78,68,9,34)),
   (964.25,968.6,(-1,21,1.32,2.77,87,8,34),(-1,21,1.29,3.81,102,11,34)),
   (968.6,971,(-1,21,1.16,4.55,104,14,34),(-.35,21,1.18,6.3,112,19,37)),
   (1001,1006,(2.86,40,1.23,5.2,35,14,36),(2.93,34.8,1,5.5,32,12,37)),
   (1006,1009,(1.9,1,1.11,9,16,13,38),(.4,1,1,6,-12,8,38)),
   (1009,1012,(.2,42,-.48,4.7,83,13,36),(.01,42,-.35,3.67,87,9,36)),
   (1012,1020,(2.6,36,1.19,7,33,23,37),(2.92,32.5,.9,12,65,21,37))] if row[0]<=t<row[1])
  c=s.c=cam(C,D,(t-lo)/(hi-lo));lighting=(c.target[0]-1.62,c.target[1]-.92,c.target[2]+1.78)
  r.begin(t,c,'night',lighting,.018)
  r.put('patch');r.put('wax')
  for y in [0,42]:
   if lo==1009 and y==42:continue
   mates(r,t,y,6,'uk' if y else 'sax','song',cut=0)
  if t<971:
   for j in range(2):
    cx=-1.05+j*2.15
    for uk in [False,True]:
     if uk and t<954:continue
     pose=ramp(t,943.39+.29*j,945.23+.24*j)
     if uk:
      y=39.05-17.51*ramp(t,953.44+j*.21,959.47+j*.21);pose=1
     else:
      y=1.98+3.45*ramp(t,938.54,943.93)+15.03*ramp(t,944.96+j*.21,959.01+j*.23)
     x=cx+(.238 if uk else -.238)*ramp(t,955,959)
     w=sin((y-1.6)*5.1+j)*(.54+.46*pose)*(1-ramp(t,958,959.41))
     if t<944:w=.85*sin(t*4.4+j)
     p=(x,y,.006);contact=None;look=.11*(-1 if j else 1)
     if t>=959:
      handshake=pulse(t,961.62+.23*j,964.25+.13*j,.88,.52)
      receive=pulse(t,964.21 if uk else 964.62,966.7 if uk else 967.35,.76,.76)
      give=pulse(t,968.22 if not uk else 968.76,971.08,.7,.52)
      strength=max(handshake,receive,give)
      target=A([cx,21.04 if uk else 20.96,1.222+handshake*.059*sin(10*t+j)])
      contact=(target,strength);look=.10*sin(t*1.3+j)+(.26 if uk else -.26)*pulse(t,959+.14*j,961.46,.63,.54)
      if not j and not uk:
       if 964.54<t<967.14:
        v=pulse(t,964.54,967.14,.5,.68)
        r.put('pack',(cx,21+.19*(1-v),1.322-.26*(1-v)),0,.74+.26*v)
       if 968.48<t<970.78:r.put('cigars',(cx,21-.19*(1-ramp(t,968.48,969.44)),1.318))
     s.actor(t,p,uk,j+.7*uk,pose,w,contact,face=look,pitch=-.26*pulse(t,961+.31*j,963.37+.17*j,.69,.65)-.27*pulse(t,964.7+.23*j,970,.72,.86))
  elif t<1006:
   r.man((3.11,39.7-1.29*(t-1001),.014),0,'brit',2,step=t*6.28,look=.6*sin(t))
  elif t<1009:
   for j in range(5):r.man(((j-2)*1.02,1.95,.016),0,'sax',j,look=.23*sin(t*2+j),pitch=.26+.12*sin(2*t+j),right=.68+.41*sin(3*t+j),left=.65)
  elif t<1012:
   for j in [0,1,2]:
    x=j*1.37
    s.actor(t,(x,42,-1.65),True,j,music=True,pitch=-.12)
    r.put('music',(x-.195,41.935,-.125),-1.26)
  else:
   x=3.12;y=36.42-1.65*max(0,t-1017.64)
   r.man((x,y,.015),0,'uk',seed=2,step=t*6.82 if t>1017.64 else None,lean=-.11)
   r.man((2.08,36.39,.012),0,'brit',seed=3,look=.49*sin(t))
  im=r.finish()
  if t<971:
   for y in [1.34,40.66]:
    for j in [-2,-1,0,1,2]:
     q=c.px((1.57*j,y,.627))
     if q and 0<q[2]<35:glow(im,c,(1.57*j,y,.627),max(9,min(57,245/q[2])),.68)
  return im
if __name__=='__main__':shoot(Meeting(),RANGES)
