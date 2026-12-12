import numpy as np, sys
from PIL import Image
from scipy import ndimage as ndi
f=sys.argv[1]; out=sys.argv[2]
im=Image.open(f).convert('RGB'); a=np.asarray(im).astype(int)
mx=a.max(2); mn=a.min(2); v=a.mean(2)
grey=(mx-mn)<=6
# local flatness
from scipy.ndimage import uniform_filter
m1=uniform_filter(v,5); m2=uniform_filter(v*v,5); std=np.sqrt(np.maximum(m2-m1*m1,0))
cand=grey&(v>=195)&(v<=252)&(std<=5)
cand=ndi.binary_opening(cand,iterations=1)
lab,n=ndi.label(cand)
sizes=ndi.sum(cand,lab,range(1,n+1))
bg=np.isin(lab,[i+1 for i,s in enumerate(sizes) if s>=150])  # big flat grey patches = checker squares
fg=~bg
fg=ndi.binary_closing(fg,iterations=2)
rgba=np.dstack([a,(fg*255)]).astype(np.uint8)
Image.fromarray(rgba,'RGBA').save(out)
# preview on magenta
pv=Image.new('RGBA',im.size,(255,0,255,255)); pv.alpha_composite(Image.fromarray(rgba,'RGBA'))
pv.convert('RGB').save(out.replace('.png','_preview.jpg'),quality=85)
