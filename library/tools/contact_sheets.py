import json,os
from PIL import Image,ImageDraw
ROOT='/home/claude/rocket-league-ue6-ui';REF=ROOT+'/references/Footage'
inv=json.load(open(ROOT+'/research/archive_inventory.json'))['files']
folders={}
for r in inv:
    if r['filename'].lower().endswith('.png'):
        folders.setdefault(r['folder'],[]).append(r)
idx={}
out=[]
for f,rs in sorted(folders.items()):
    rs.sort(key=lambda r:(r['timestamp'] or '',r['filename']))
    tag=f.replace('Footage/','').replace('Footage','root').replace(' ','_')
    for s in range(0,len(rs),12):
        chunk=rs[s:s+12]
        W,H=640,288
        sheet=Image.new('RGB',(W*4,H*3),(20,20,20))
        d=ImageDraw.Draw(sheet)
        for i,r in enumerate(chunk):
            im=Image.open(os.path.join(ROOT,'references',r['path'])).convert('RGB').resize((W,H))
            x,y=(i%4)*W,(i//4)*H
            sheet.paste(im,(x,y))
            n=s+i
            lab=f"{tag[:4]}-{n:02d} {r['timestamp'][9:] if r['timestamp'] else ''}"
            d.rectangle([x,y,x+210,y+22],fill=(0,0,0));d.text((x+4,y+5),lab,fill=(255,255,0))
            idx[f"{tag}-{n:02d}"]=r['path']
        p=f"{ROOT}/research/contact_sheets/{tag}_{s//12+1}.jpg"
        sheet.save(p,quality=80);out.append(p)
json.dump(idx,open(ROOT+'/research/contact_sheet_index.json','w'),indent=1)
print('\n'.join(out))
