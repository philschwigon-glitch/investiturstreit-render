"""Finite shutter for the printed plane during the closing camera sweep."""
import cv2 as cv
import numpy as np
from markt import MARK_PATH, Cam, ramp
def screen(t):
    a=MARK_PATH(t)
    cam=Cam(a[:3],*a[3:])
    return np.float32([cam.px((x,-.097,z))[:2] for x in (-1.24,1.24) for z in (1.51,3.04)])
def exposure(im,t):
    shutter=.61*ramp(t,44.4,45.55)*(1-ramp(t,50.43,50.86))
    if shutter<.01:return im
    src=screen(t)
    # Subframe views across the shutter interval. Preserve locked typography.
    shift=np.linalg.norm(screen(t+shutter/60)-screen(t-shutter/60),axis=1).max()
    if shift<1:return im
    n=min(11,int(shift*.39)+3)
    acc=np.zeros_like(im,dtype=np.uint16)
    for dt in np.linspace(-shutter/60,shutter/60,n):
        H=cv.getPerspectiveTransform(src,screen(t+dt))
        acc+=cv.warpPerspective(im,H,(1920,1080),borderMode=cv.BORDER_REFLECT_101)
    out=cv.convertScaleAbs(acc,alpha=1/n)
    if 46.5<t<48.71:out[859:997,86:535]=im[859:997,86:535]
    return out

def aerial(im,t):
    from naab import skycam
    aperture=.57*ramp(t,36.3,36.94)*(1-ramp(t,40.13,40.36))
    if aperture<.01:return im
    def corners(tm):
        c=skycam(tm)
        return np.float32([c.px((x,y,22))[:2] for x in (-255,5) for y in (246,475)])
    src=corners(t)
    # Keep overlay cards still. Estimate motion on the average roof plane.
    weight=np.full((270,480),255,np.uint8)
    weight[214:250,21:134]=0
    if t<38.48:
        c=skycam(t)
        for pos,dx,dy in [((-455,458,5),-59,-78),((-33,441,52),-113,-86),((16,350,48),125,-70)]:
            x,y,_=c.px(pos)
            x=int((x+dx)/4);y=int((y+dy)/4)
            cv.rectangle(weight,(x-30,y-15),(x+30,y+14),0,-1)
    weight=cv.resize(cv.GaussianBlur(weight,(13,13),2.6),(1920,1080))[:,:,None]
    acc=np.zeros_like(im,dtype=np.uint16)
    for dt in np.linspace(-aperture/60,aperture/60,7):
        H=cv.getPerspectiveTransform(src,corners(t+dt))
        acc+=cv.warpPerspective(im,H,(1920,1080),borderMode=cv.BORDER_REFLECT_101)
    out=cv.convertScaleAbs(acc,alpha=1/7)
    return ((out.astype(np.uint16)*weight+im.astype(np.uint16)*(255-weight)+127)//255).astype(np.uint8)
