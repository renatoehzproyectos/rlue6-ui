import os, json, hashlib, re, collections
from PIL import Image
import numpy as np
ROOT='/home/claude/rocket-league-ue6-ui'
REF=f'{ROOT}/references'
def dhash(img,n=16):
    g=np.asarray(img.convert('L').resize((n+1,n),Image.BILINEAR),dtype=np.int16)
    return (g[:,1:]>g[:,:-1]).flatten()
def thumb(img,n=32):
    return np.asarray(img.convert('L').resize((n,n),Image.BILINEAR),dtype=np.float32)
files=[]
for dp,_,fn in os.walk(REF):
    for f in sorted(fn):
        files.append(os.path.join(dp,f))
files.sort()
inv=[];cat=[];H={};T={}
for p in files:
    rel=os.path.relpath(p,REF)
    b=open(p,'rb').read()
    sha=hashlib.sha256(b).hexdigest()
    rec={'path':rel,'size_bytes':len(b),'sha256':sha,'folder':os.path.dirname(rel),'filename':os.path.basename(rel)}
    try:
        im=Image.open(p); im.load()
        w,h=im.size
        m=re.search(r'(\d{8})-(\d{6})',rec['filename'])
        rec.update(width=w,height=h,aspect=round(w/h,4),mode=im.mode,format=im.format,has_alpha=('A' in im.mode),
                   timestamp=(m.group(1)+'-'+m.group(2)) if m else None,status='ok')
        H[rel]=dhash(im);T[rel]=thumb(im)
    except Exception as e:
        rec.update(status='error',error=str(e))
    inv.append(rec)
json.dump({'total_files':len(inv),'files':inv},open(f'{ROOT}/research/archive_inventory.json','w'),indent=1,ensure_ascii=False)
# duplicates
by=collections.defaultdict(list)
for r in inv: by[r['sha256']].append(r['path'])
exact=[v for v in by.values() if len(v)>1]
keys=list(H)
near=[]
for i in range(len(keys)):
    for j in range(i+1,len(keys)):
        a,b=keys[i],keys[j]
        if T[a].shape!=T[b].shape: continue
        hd=int((H[a]!=H[b]).sum())
        if hd<=12:
            mad=float(np.abs(T[a]-T[b]).mean())
            near.append({'a':a,'b':b,'dhash_hamming_of_256':hd,'thumb_mean_abs_diff':round(mad,2)})
json.dump({'exact_duplicates':exact,'near_duplicates_NOT_to_be_discarded':near,
  'note':'Near-duplicates kept: they may be different UI states/animation frames.'},open(f'{ROOT}/research/duplicate_report.json','w'),indent=1,ensure_ascii=False)
# catalog: group by folder, sequences by timestamp gaps<=3s
cats={}
folders=collections.defaultdict(list)
for r in inv:
    folders[r['folder']].append(r)
catalog={}
for f,rs in folders.items():
    rs=sorted(rs,key=lambda r:(r.get('timestamp') or '',r['filename']))
    seqs=[];cur=[]
    def secs(t): return int(t[9:11])*3600+int(t[11:13])*60+int(t[13:15])
    last=None
    for r in rs:
        t=r.get('timestamp')
        if t and last and t[:8]==last[:8] and secs(t)-secs(last)<=3: cur.append(r['filename'])
        else:
            if cur: seqs.append(cur)
            cur=[r['filename']]
        last=t or last
    if cur: seqs.append(cur)
    catalog[f]={'count':len(rs),
      'resolutions':dict(collections.Counter(f"{r.get('width')}x{r.get('height')}" for r in rs)),
      'candidate_sequences_gap<=3s':[s for s in seqs if len(s)>1],
      'singletons':sum(1 for s in seqs if len(s)==1),
      'images':[{k:r.get(k) for k in('filename','width','height','timestamp','size_bytes')} for r in rs]}
json.dump(catalog,open(f'{ROOT}/research/image_catalog.json','w'),indent=1,ensure_ascii=False)
print(len(inv),'files; exact dup groups',len(exact),'; near pairs',len(near))
print(collections.Counter(f"{r.get('width')}x{r.get('height')}" for r in inv))
for f,c in catalog.items(): print(f,c['count'],c['resolutions'],'seqs',len(c['candidate_sequences_gap<=3s']))
print([r['path'] for r in inv if r['status']!='ok'])
print(exact)
