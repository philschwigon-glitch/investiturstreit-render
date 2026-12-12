"""python schnitt.py voice.mp3 [film.mp4] after brief.py, atlas.py, feld.py, naab.py, markt.py"""
import sys, subprocess
from belichtung import aerial,exposure
import cv2 as cv
cv.setNumThreads(1)
parts=[(0,329,'desk'),(315,584,'lettermap'),(564,744,'face'),
       (728,1092,'frost'),(1068,1231,'valley'),(1210,1543,'market'),(1521,1800,'europe')]
def frames():
    streams={}
    for i in range(1800):
        pictures=[]
        for start,end,name in parts:
            if start==i:
                streams[name]=cv.VideoCapture('/tmp/'+name+'.mp4')
            if start<=i<end:
                ok,im=streams[name].read()
                if not ok: raise RuntimeError((name,i))
                if pictures:
                    u=(i-start)/(pictures[0][1]-start-1)
                    a=u*u*(3-2*u)
                    im=cv.addWeighted(pictures[0][0],1-a,im,a,0)
                pictures.append((im,end))
                if i==end-1:streams.pop(name).release()
        # Band-limit very small highlights before 4:2:0 encoding.
        sigma=0.68 if 1068<=i<1231 else (0.57 if 1231<=i<1521 else 0.46)
        image=pictures[-1][0]
        if 1090<=i<1211:image=aerial(image,i/30)
        if 1332<=i<1526:image=exposure(image,i/30)
        yield cv.GaussianBlur(image,(3,3),sigma)
if __name__=='__main__':
    args='ffmpeg -v error -y -f rawvideo -s 1920x1080 -r 30 -pix_fmt bgr24 -i - -i'.split()
    args+=[sys.argv[1]]+'-map 0:v -map 1:a -t 60 -c:v libx264 -preset medium -threads 5 -crf 16 -pix_fmt yuv420p -c:a aac -b:a 192k -movflags +faststart'.split()
    args+=[sys.argv[2] if len(sys.argv)>2 else 'Weihnachtsfrieden-60s.mp4']
    with subprocess.Popen(args,stdin=subprocess.PIPE) as proc:
        for im in frames(): proc.stdin.write(memoryview(im))
        proc.stdin.close()
        if proc.wait():raise RuntimeError('ffmpeg')
