import numpy as np, json
from PIL import Image
from scipy import ndimage as ndi
REF='references/Footage/icons stylesheets/'
names4=["no_topper","ghost","birthday_cake","sushi","pancakes","crown","halo","hat","library_card","cap_hat","keyboard",
        "trail_classic","trail_red","trail_blue","trail_cyan","trail_orange","trail_yellow","trail_purple_pink","trail_white","trail_green","trail_patterned_chain"]
pal={"swatch_sienna":(150,80,30),"swatch_crimson":(220,25,25),"swatch_grey":(165,165,165),"swatch_orange":(250,150,20),
"swatch_purple":(150,40,220),"swatch_sky_blue":(40,190,240),"swatch_black_selected":(45,45,45),"swatch_cobalt":(40,95,215),
"swatch_forest_green":(25,165,50),"swatch_lime":(180,245,25),"swatch_pink":(240,130,200),"swatch_saffron":(250,225,30),"swatch_titanium_white":(245,245,245)}
def corner_alpha(im):
    a=np.asarray(im.convert('RGB')).astype(int)
    near=(a.min(2)>=238)&((a.max(2)-a.min(2))<=10)
    lab,_=ndi.label(near)
    border=set(np.unique(np.concatenate([lab[0],lab[-1],lab[:,0],lab[:,-1]])))-{0}
    bg=np.isin(lab,list(border))
    alpha=np.where(bg,0,255).astype(np.uint8)
    return Image.fromarray(np.dstack([a.astype(np.uint8),alpha]),'RGBA'),float(bg.mean())
log=[]
im4=Image.open(REF+'1797073473202.jpg').convert('RGB')
a=np.asarray(im4).astype(int); m=(a.mean(2)<175)|((a.max(2)-a.min(2))>45)
m=ndi.binary_fill_holes(ndi.binary_closing(m,iterations=3)); lab,_=ndi.label(m)
cs=[(s[0].start,s[1].start,s[0].stop-s[0].start,s[1].stop-s[1].start) for s in ndi.find_objects(lab)]
cs=[c for c in cs if c[2]*c[3]>6000 and c[2]>40]; cs.sort(key=lambda t:(round(t[0]/60),t[1]))
assert len(cs)==21
for (y,x,h,w),nm in zip(cs,names4):
    t,fr=corner_alpha(im4.crop((x,y,x+w,y+h))); t.save(f'assets/extracted/tiles/items/{nm}.png')
    log.append(dict(name=nm,source='icons stylesheets/1797073473202.jpg',bbox_xywh=[x,y,w,h],corner_alpha_fraction=round(fr,4),status='cropped_from_AI_sheet_unverified'))
im5=Image.open(REF+'1797073476876.jpg').convert('RGB')
a=np.asarray(im5).astype(int); sat=a.max(2)-a.min(2); v=a.mean(2)
m=(sat>60)|(v<90)
m=ndi.binary_opening(m,iterations=6)          # drops thin label text
lab,_=ndi.label(m); found={}
for s in ndi.find_objects(lab):
    y,x=s[0].start,s[1].start;h=s[0].stop-y;w=s[1].stop-x
    if not(90<=h<=200 and 90<=w<=200): continue
    mean=a[y+h//3:y+2*h//3,x+w//3:x+2*w//3].reshape(-1,3).mean(0)
    best=min(pal,key=lambda k:sum((mean[i]-pal[k][i])**2 for i in range(3)))
    d=sum((mean[i]-pal[best][i])**2 for i in range(3))**.5
    if best not in found or d<found[best][0]: found[best]=(d,x,y,w,h)
# 'none' tile = dark grey with check, treated: black_selected collides, so separate by position
for nm,(d,x,y,w,h) in found.items():
    t,fr=corner_alpha(im5.crop((x,y,x+w,y+h))); t.save(f'assets/extracted/tiles/swatches/{nm}.png')
    log.append(dict(name=nm,source='icons stylesheets/1797073476876.jpg',bbox_xywh=[x,y,w,h],color_match_dist=round(d,1),corner_alpha_fraction=round(fr,4),status='cropped_from_AI_sheet_unverified'))
print(sorted(found), 'missing:',sorted(set(pal)-set(found)))
json.dump(log,open('research/tile_crops.json','w'),indent=1)
import glob
M=Image.new('RGBA',(1500,520),(255,0,255,255));x=y=0;rh=0
for f in sorted(glob.glob('assets/extracted/tiles/swatches/*.png'))+sorted(glob.glob('assets/extracted/tiles/items/*.png')):
    t=Image.open(f)
    if x+t.width>1500:x=0;y+=rh+4;rh=0
    M.alpha_composite(t,(x,y));x+=t.width+4;rh=max(rh,t.height)
M.convert('RGB').save('research/tiles_montage.jpg',quality=85)
