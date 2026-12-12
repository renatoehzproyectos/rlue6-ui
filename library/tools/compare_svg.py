import sys,glob,os,io,cairosvg
from PIL import Image,ImageDraw
def render(svg,h=170,wmax=150):
    png=cairosvg.svg2png(url=svg,scale=2); im=Image.open(io.BytesIO(png)).convert('RGBA'); im.thumbnail((wmax*2 if False else 10000,10000)); return im
def sheet(pairs,out,cols=4,cell=(330,200)):
    rows=(len(pairs)+cols-1)//cols; M=Image.new('RGB',(cols*cell[0],rows*cell[1]),(62,64,74)); d=ImageDraw.Draw(M)
    for i,(svg,ref) in enumerate(pairs):
        x,y=(i%cols)*cell[0],(i//cols)*cell[1]
        r=render(svg); r.thumbnail((cell[0]//2-8,cell[1]-30)); M.paste(r,(x+4,y+4),r)
        if ref and os.path.exists(ref):
            t=Image.open(ref).convert('RGBA'); t.thumbnail((cell[0]//2-8,cell[1]-30)); M.paste(t,(x+cell[0]//2+4,y+4),t)
        d.text((x+4,y+cell[1]-16),os.path.basename(svg),fill=(255,255,0))
    M.save(out,quality=85)
if __name__=='__main__':
    kind=sys.argv[1]; ref={'hud':'hud_v1','ui':'ui_icons','tabs':'tab_icons'}[kind]
    pairs=[]
    for s in sorted(glob.glob(f'assets/svg/{kind}/*.svg')):
        b=os.path.basename(s)[:-4]; pairs.append((s,f'assets/extracted/keyed/{ref}/{b}.png'))
    sheet(pairs,f'research/cmp_{kind}.jpg')
    print(len(pairs))
