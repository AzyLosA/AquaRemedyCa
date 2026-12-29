"""Retouch full-size install photos for the site (Azy 12/19/2026): straighten, crop out clutter/street, even light, WB. Never alters equipment."""
import cv2, numpy as np, sys, json
from PIL import Image, ImageOps
def load(f):
    return cv2.cvtColor(np.array(ImageOps.exif_transpose(Image.open(f)).convert('RGB')),cv2.COLOR_RGB2BGR)
def vert_lines(im):
    s=1200/max(im.shape[:2]); sm=cv2.resize(im,None,fx=s,fy=s)
    g=cv2.Canny(cv2.cvtColor(sm,cv2.COLOR_BGR2GRAY),60,160)
    L=cv2.HoughLinesP(g,1,np.pi/720,80,minLineLength=sm.shape[0]//8,maxLineGap=6)
    out=[]
    if L is None: return out,s
    for x1,y1,x2,y2 in L.reshape(-1,4).astype(float):
        if y2<y1: x1,y1,x2,y2=x2,y2,x1,y1
        dy=y2-y1; dx=x2-x1
        if dy<=0: continue
        a=np.degrees(np.arctan2(dx,dy))
        if abs(a)<6: out.append(((x1+x2)/2/s, a, np.hypot(dx,dy)))
    return out,s
def straighten(im, keystone=True):
    H,W=im.shape[:2]; L,_=vert_lines(im)
    if len(L)<4: return im,0,0
    xs=np.array([l[0] for l in L]); a=np.array([l[1] for l in L]); w=np.array([l[2] for l in L])
    # weighted fit a = a0 + k*(x-W/2)
    A=np.vstack([np.ones_like(xs),(xs-W/2)/W]).T*np.sqrt(w)[:,None]
    a0,k=np.linalg.lstsq(A,a*np.sqrt(w),rcond=None)[0]
    if not keystone: k=0
    k=float(np.clip(k,-6,6)); a0=float(np.clip(a0,-4,4))
    # homography: shift top corners so lines become vertical
    def dxtop(x): return np.tan(np.radians(a0+k*(x-W/2)/W))*H
    src=np.float32([[dxtop(0),0],[W+dxtop(W),0],[W,H],[0,H]])
    dst=np.float32([[0,0],[W,0],[W,H],[0,H]])
    M=cv2.getPerspectiveTransform(src,dst)
    out=cv2.warpPerspective(im,M,(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT)
    return out,a0,k
def tone(im, clahe=1.6, gam=0.85, sat=1.06, wb=0.85, hl=0.0, warm=0):
    m=im.reshape(-1,3).astype(np.float32); bright=m[m.sum(1)>200*3*0.6] if (m.sum(1)>360).sum()>1000 else m
    mean=bright.mean(0); k=1+(mean.mean()/mean-1)*wb
    im=np.clip(im*k,0,255).astype(np.uint8)
    lab=cv2.cvtColor(im,cv2.COLOR_BGR2LAB); l,aa,bb=cv2.split(lab)
    l=cv2.createCLAHE(clahe,(8,8)).apply(l)
    lut=np.array([255*((i/255)**gam) for i in range(256)])
    if hl>0: lut=np.where(lut>200,200+(lut-200)*(1-hl),lut)
    l=cv2.LUT(l,np.clip(lut,0,255).astype(np.uint8))
    if warm: bb=cv2.add(bb,warm)
    im=cv2.cvtColor(cv2.merge([l,aa,bb]),cv2.COLOR_LAB2BGR)
    hsv=cv2.cvtColor(im,cv2.COLOR_BGR2HSV); hsv[...,1]=cv2.convertScaleAbs(hsv[...,1],alpha=sat)
    im=cv2.cvtColor(hsv,cv2.COLOR_HSV2BGR)
    bl=cv2.GaussianBlur(im,(0,0),2.0); return cv2.addWeighted(im,1.35,bl,-0.35,0)
def crop(im,box):
    H,W=im.shape[:2]; x0,y0,x1,y1=box; return im[int(y0*H):int(y1*H),int(x0*W):int(x1*W)]

# Sources used 12/19/2026 (company Drive, ATLAS/Clients/<client>/Install <date>/<file>)
# name, source install date/file, crop box (x0,y0,x1,y1 of straightened image), tone
SOURCES = {
 'p-softener-garage-front': ('Install 12-10-2026/IMG_2848.JPG', (0.335,0.14,0.86,0.975), {}),
 'p-softener-garage-side': ('Install 12-10-2026/IMG_2849.JPG', (0.27,0.10,0.93,0.86), {}),
 'p-wholehouse-garage-front': ('Install 12-10-2026/IMG_2855.JPG', (0.04,0.10,0.985,0.86), {}),
 'p-softener-stone-carbon': ('Install 12-08-2026/IMG_2806.JPG', (0.15,0.04,0.90,0.975), dict(clahe=2.4,gam=0.8,hl=0.45)),
 'p-softener-stone-side': ('Install 12-08-2026/IMG_2805.JPG', (0.245,0.13,0.80,0.88), dict(clahe=2.0,gam=0.82,hl=0.3)),
 # p-softener-copper-wall: Azy's phone original (Rapaport install 10-02-2026), crop (0.02,0.13,0.93,0.86), floor evened (wet/dry patches) 12/20/2026
 'p-ro-aquasure-mat': ('Install 12-18-2026/IMG_3037.JPG', (0.05,0.05,0.95,0.985), {}),
}
# Pipeline: img=load(f); img,_,_=straighten(img, keystone=False); img=tone(crop(img,box),**tone_kw); save long side 800 and 1600 as webp q82

# Level rule (Azy 12/29/2026): every site photo must look level.
# - Front view: fit the wall plane, pipes and base line horizontal, corners and tanks vertical (4-line homography).
# - Angled view: verticals (corner, pipes, tanks) exactly vertical; receding lines stay in perspective.
# - Whole equipment in frame: 3:4 crop for tanks. Loose items may be painted out, equipment never.
# Sources 12/29/2026: p-stainless-front = Install 12-22-2026/IMG_3113 (loose cleaner bottle painted out),
#   p-copper-valves = Install 12-22-2026/IMG_3115, p-valve-heads = Install 12-28-2026/IMG_3178, p-softener-pad = IMG_1188 (older job),
#   p-ro-tank-level, p-ro-hot-level, p-faucet-quartz, p-wholehouse-wall, p-ro-hot-card = levelled or recropped site photos.
