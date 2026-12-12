"""Aufruf im Projektordner: python schnitt.py alle. Oder Teilschritte stadt, karte, ton."""
from film import *
import subprocess as sp
from karte import Atlas,cv
from contextlib import contextmanager
@contextmanager
def encoder(out, audio=False):
    a=['-i','../kaiphas-neu/audio/Kaiphas_komplett.mp3','-map','0:v','-map','1:a','-t','30','-c:a','aac','-b:a','192k'] if audio else []
    p=sp.Popen(['ffmpeg','-loglevel','error','-y','-f','rawvideo','-s','1920x1080','-r','30','-pix_fmt','rgb24','-i','-',*a,'-c:v','libx264','-preset','medium' if audio else 'veryfast','-threads','4','-crf','18' if audio else '14','-pix_fmt','yuv420p','-movflags','+faststart',out],stdin=sp.PIPE)
    try:yield p.stdin
    finally:
        p.stdin.close()
        if p.wait():raise RuntimeError('ffmpeg')
def atlas():
    a=Atlas()
    with encoder('atlas.mp4') as f:
        for i in range(188,444):
            f.write(a.frame(i/30).tobytes())
def join():
    A,B,C=[cv.VideoCapture(str(p)) for p in ['first.mp4','atlas.mp4','second.mp4']]
    def read(c):
        ok,x=c.read()
        if not ok:raise RuntimeError('Bild fehlt')
        return x
    # Schatten in den Hallen öffnen, Lichter auf dem Kalkstein schützen
    luts=[]
    for j in range(101):
        x=np.arange(256)/255
        lift=(.055+.235*j/100)*np.sin(x*np.pi)*(1-x)**1.55
        luts.append(np.uint8(np.clip((x+lift)*255+.5,0,255)))
    with encoder('Jerusalem-30s.mp4',True) as f:
        for i in range(900):
            t=i/30
            if i<203 or i>=422:
                image=cv.LUT(read(A if i<203 else C),luts[round(100*ramp(t,14,26))])
            if 188<=i<444:
                y=read(B)
                if i<203 or i>=422:
                    w=ramp(i,188,202)*(1-ramp(i,422,443))
                    image=cv.addWeighted(image,1-w,y,w,0)
                else:image=y
            f.write(cv.cvtColor(image,cv.COLOR_BGR2RGB).tobytes())
if __name__=='__main__':
    mode=sys.argv[1]
    if mode in ('stadt','alle'):
        s=K.Szene()
        render(s,0,203,'first.mp4')
        render(s,422,900,'second.mp4')
    if mode in ('karte','alle'):atlas()
    if mode in ('ton','alle'):join()
