from kulisse import *
def place(k):
 floor(k,'a88f70')
 for side in (-1,1):
  for i in range(-8,9):
   house(k,i*9.34,side*46,10.45,'d9bb8f' if i%4 else 'c9a276',9.33)
  for i in range(-4,5):
   b=Kit();house(b,0,0,8.35,'b48965',9.33);k.add(b.data(),(side*73,i*9.35,0),-side*pi/2)
  for i in range(-6,7):tree(k,i*10.4,side*39,6.1,random.Random(i))
  for i in range(-3,4):lamp(k,i*16,side*36)
def block(k):
 for j in range(10):
  for i in range(5):
   x=i*1.05;y=j*1.23
   k.box((x,y,.39),(.32,.23,.78),'3c3b39')
   k.box((x,y,1.06),(.56,.36,.78),'69736e')
   k.box((x,y,1.54),(.29,.29,.26),'d49566')
   k.box((x,y,1.76),(.375,.375,.19),'82867d')
def parade(s,t):
 r=s.r
 s.setup(t,'day','place',place,122.7,127,(0,0,0,87,-18,53,43),(0,0,0,124,-4,69,42),fog=.0036)
 s.kit('ranks',block)
 for j in range(3):
  for i in range(4):
   for l in range(5):r.put('ranks',((i-1.5)*31-12+l*5.26,(j-1)*19-5.64,.01),tone=(.91+.07*sin(i+j+l),)*3)
 im=r.finish();fade(im,t,122.7,127,'3,000 MEN','MUNICH');return im
