import numpy as np, json, collections
from PIL import Image
from scipy import ndimage as ndi
REF='references/green_sheets/'
def load(n): return np.asarray(Image.open(REF+f'10005680{n}.jpg').convert('RGB')).astype(np.float32)
def bgcolor(a):
    q=(a//8*8).astype(int).reshape(-1,3); c=collections.Counter(map(tuple,q)); k=c.most_common(1)[0][0]
    m=np.all(np.abs(a-np.array(k)-4)<10,axis=2); return a[m].mean(0)
def key_neutral(a,bg,kill=0.18):
    g=lambda x:x[...,1]-np.maximum(x[...,0],x[...,2])
    gb=g(bg[None,None,:])[0,0]
    al=np.clip(1-g(a)/gb,0,1); al[al<kill]=0
    al=np.clip((al-kill)/(1-kill),0,1)
    s=np.maximum(al,1e-3)[...,None]
    F=np.clip((a-(1-al)[...,None]*bg)/s,0,255); F[al<0.02]=0
    semi=(al>0.02)&(al<0.98)
    F[...,1]=np.where(semi,np.maximum(F[...,1],(F[...,0]+F[...,2])/2),F[...,1])  # despill: lift G only in semi-transparent pixels
    return np.dstack([F,al*255]).astype(np.uint8)
def key_dist(a,bg,lo=30,hi=70):
    d=np.sqrt(((a-bg)**2).sum(2)); al=np.clip((d-lo)/(hi-lo),0,1)
    return np.dstack([a,al*255]).astype(np.uint8)
def autocrop(rgba,pad=3,minalpha=20):
    al=rgba[...,3]>minalpha
    if not al.any(): return None,None
    ys,xs=np.where(al); y0,y1,x0,x1=max(ys.min()-pad,0),min(ys.max()+pad+1,al.shape[0]),max(xs.min()-pad,0),min(xs.max()+pad+1,al.shape[1])
    return rgba[y0:y1,x0:x1],(x0,y0,x1-x0,y1-y0)
