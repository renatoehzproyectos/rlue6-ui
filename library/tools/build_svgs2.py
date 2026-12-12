import sys;sys.path.insert(0,'tools')
from build_svgs import *
import random
# ---------- UI icons ----------
disc=lambda r,c=100:f'<circle cx="{c}" cy="{c}" r="{r}" fill="url(#gB)" stroke="#fff" stroke-width="3"/><circle cx="{c}" cy="{c}" r="{r-4}" fill="none" stroke="#000" stroke-opacity=".12" stroke-width="2"/>'
party=disc(92)+'<path d="M100 38L152 54Q154 100 141 122Q126 146 100 162Q74 146 59 122Q46 100 48 54Z" fill="#a4a9b1" stroke="#fff" stroke-width="3" stroke-linejoin="round"/><circle cx="72" cy="66" r="15" fill="#dfe2e6" stroke="#8e939b" stroke-width="2"/><g fill="#f4f5f7" stroke="#6f747c" stroke-width="2"><path d="M88 108l8-12h26l10 8 8 2v10H88z"/><circle cx="100" cy="116" r="7"/><circle cx="132" cy="116" r="7"/></g>'
w('ui/icon_001_party.svg',svg(200,200,party,'icon_001_party',desc='status: reconstructed, approximate emblem (shield/ball/car simplified)'))
search=disc(92)+'<circle cx="92" cy="90" r="36" fill="none" stroke="#8e939b" stroke-width="16"/><line x1="119" y1="117" x2="146" y2="144" stroke="#8e939b" stroke-width="18" stroke-linecap="round"/><circle cx="92" cy="88" r="36" fill="none" stroke="#fff" stroke-width="14"/><line x1="119" y1="115" x2="146" y2="142" stroke="#fff" stroke-width="16" stroke-linecap="round"/>'
w('ui/icon_002_search.svg',svg(200,200,search,'icon_002_search'))
cur='<circle cx="100" cy="100" r="90" fill="#6c7177" fill-opacity=".55"/><circle cx="100" cy="100" r="86" fill="none" stroke="url(#gW)" stroke-width="11"/><path d="M80 50h40v12l10 10v68l-14 14h-32l-14-14V72l10-10z" fill="url(#gB)" stroke="#8e939b" stroke-width="3" stroke-linejoin="round"/><path d="M82 84v30l18 16 18-16V84l-18 10z" fill="none" stroke="#6f747c" stroke-width="7" stroke-linejoin="round"/>'
w('ui/icon_003_currency.svg',svg(200,200,cur,'icon_003_currency',desc='status: reconstructed, approximate emblem'))
ctrl='M32 18Q14 18 6 52Q2 72 15 72Q25 72 30 60L38 50H72L80 60Q85 72 95 72Q108 72 104 52Q96 18 78 18Z'
av=f'''<defs><linearGradient id="gold" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#f3d58a"/><stop offset=".5" stop-color="#b98a3c"/><stop offset="1" stop-color="#e8c26e"/></linearGradient>
<linearGradient id="neon" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#27c8ff"/><stop offset=".55" stop-color="#6d7bff"/><stop offset="1" stop-color="#ff8a2a"/></linearGradient></defs>
<circle cx="100" cy="100" r="88" fill="#0d1020" stroke="url(#gold)" stroke-width="9"/><circle cx="100" cy="100" r="78" fill="none" stroke="#000" stroke-opacity=".5" stroke-width="2"/>
<g transform="translate(48 66) scale(1)"><path d="{ctrl}" fill="none" stroke="url(#neon)" stroke-opacity=".35" stroke-width="12"/><path d="{ctrl}" fill="#101431" stroke="url(#neon)" stroke-width="5" stroke-linejoin="round"/>
<g stroke="#3ad0ff" stroke-width="3" stroke-linecap="round"><path d="M24 34v14M17 41h14"/></g><circle cx="76" cy="31" r="3.4" fill="#ffb02e"/><circle cx="85" cy="38" r="3.4" fill="#ffb02e"/><circle cx="76" cy="45" r="3.4" fill="#ff5a5a"/><circle cx="67" cy="38" r="3.4" fill="#4dd2ff"/><circle cx="42" cy="55" r="5" fill="none" stroke="#3ad0ff" stroke-width="2.4"/><circle cx="64" cy="55" r="5" fill="none" stroke="#ff7a59" stroke-width="2.4"/></g>
<path d="M30 140Q60 178 100 188Q140 178 170 140" fill="none" stroke="url(#gold)" stroke-width="8" stroke-linecap="round"/>
<circle cx="170" cy="36" r="14" fill="#ff8a1e" stroke="#fff" stroke-opacity=".9" stroke-width="2"/><circle cx="162" cy="162" r="14" fill="#3fd36a" stroke="#fff" stroke-opacity=".9" stroke-width="2"/>'''
w('ui/icon_004_player_avatar.svg',svg(200,200,av,'icon_004_player_avatar',desc='status: reconstructed, approximate emblem (controller/laurel simplified)'))
chat=f'<rect x="4" y="6" width="232" height="56" rx="14" fill="#000" fill-opacity=".18"/><rect x="4" y="2" width="232" height="56" rx="14" fill="url(#gW)" stroke="#b4b9c1" stroke-width="2"/><path d="M26 18h30a5 5 0 0 1 5 5v14a5 5 0 0 1-5 5H44l-10 8v-8h-8a5 5 0 0 1-5-5V23a5 5 0 0 1 5-5z" fill="#3b3e44"/><text x="72" y="40" fill="#3b3e44" {FONT_COND} font-weight="700" font-size="30" letter-spacing="1">CHAT</text><circle cx="196" cy="30" r="14" fill="none" stroke="#3b3e44" stroke-width="2.6"/><rect x="189" y="24" width="10" height="8" rx="1.5" fill="none" stroke="#3b3e44" stroke-width="2.2"/><rect x="194" y="29" width="9" height="8" rx="1.5" fill="#e9ebee" stroke="#3b3e44" stroke-width="2.2"/>'
w('ui/icon_005_chat_indicator.svg',svg(240,72,chat,'icon_005_chat_indicator'))
tri=lambda cx,cy,rot:f'<path d="M{cx-5} {cy+4}L{cx} {cy-5}L{cx+5} {cy+4}z" fill="#8e939b" transform="rotate({rot} {cx} {cy})"/>'
pa=dpad(all_active=True,size=100)+'<g transform="scale(.8333)">'+tri(60,28,0)+tri(92,60,90)+tri(60,92,180)+tri(28,60,270)+'</g>'
w('ui/icon_006_party_add.svg',svg(100,100,pa,'icon_006_party_add',desc='status: reconstructed; small d-pad glyph with arrow triangles'))
nb='<rect x="6" y="14" width="80" height="80" rx="14" fill="#000" fill-opacity=".18"/><rect x="6" y="10" width="80" height="80" rx="14" fill="url(#gB)" stroke="#fff" stroke-width="2.5"/><path d="M46 28v44M24 50h44" stroke="#6f747c" stroke-width="9" stroke-linecap="round"/><circle cx="86" cy="14" r="14" fill="#ff8a1e" stroke="#fff" stroke-width="2.5"/>'
w('ui/icon_007_notif_badge.svg',svg(104,100,nb,'icon_007_notif_badge'))
st='<circle cx="50" cy="50" r="44" fill="url(#gB)" stroke="#fff" stroke-width="3"/><circle cx="50" cy="50" r="33" fill="#d9dde2" stroke="#9aa0a8" stroke-width="2"/><circle cx="50" cy="50" r="22" fill="#3fd36a" stroke="#1f9a45" stroke-width="2"/><circle cx="50" cy="50" r="30" fill="none" stroke="#3fd36a" stroke-opacity=".35" stroke-width="6"/>'
w('ui/icon_008_status_indicator.svg',svg(100,100,st,'icon_008_status_indicator'))
# ---------- Tabs / misc (140 box) ----------
T=lambda b,n,d='status: reconstructed':w(f'tabs/{n}.svg',svg(140,140,b,n,desc=d))
dk='#3b3e44'
T('<circle cx="70" cy="70" r="64" fill="url(#gB)" stroke="#fff" stroke-width="3"/><rect x="58" y="22" width="24" height="9" rx="3" fill="'+dk+'"/><path d="M34 62l10-22h52l10 22 8 6v30H26V68z" fill="'+dk+'"/><path d="M48 46h44l6 14H42z" fill="#e9ebee"/><circle cx="44" cy="86" r="9" fill="#e9ebee"/><circle cx="96" cy="86" r="9" fill="#e9ebee"/><rect x="26" y="96" width="14" height="14" rx="4" fill="'+dk+'"/><rect x="100" y="96" width="14" height="14" rx="4" fill="'+dk+'"/>','car_body','status: reconstructed, simplified car silhouette')
hatch=''.join(f'<line x1="{x}" y1="{y}" x2="{x+14}" y2="{y-14}" stroke="#a4a9b1" stroke-width="3"/>' for x,y in ((56,106),(46,106),(66,106)))
T('<path d="M22 14h96a6 6 0 0 1 6 6v82l-28 28H22a6 6 0 0 1-6-6V20a6 6 0 0 1 6-6z" fill="url(#gB)" stroke="#fff" stroke-width="3" transform="translate(-2 0)"/><g fill="#3b3e44" stroke="#fff" stroke-width="2"><rect x="30" y="26" width="24" height="24" rx="4"/></g><g fill="#e9ebee" stroke="#8e939b" stroke-width="2.5"><rect x="62" y="26" width="24" height="24" rx="4"/><rect x="94" y="26" width="24" height="24" rx="4"/><rect x="30" y="58" width="24" height="24" rx="4"/></g><g clip-path="inset(0)"><path d="M62 82l24-24M62 70l12-12M74 82l12-12" stroke="#8e939b" stroke-width="3"/><path d="M30 114l24-24M30 102l12-12M42 114l12-12" stroke="#8e939b" stroke-width="3"/></g><path d="M96 130v-24a6 6 0 0 1 6-6h24z" fill="#d6dae0" stroke="#8e939b" stroke-width="2"/>','decal_paint','status: reconstructed, simplified')
spokes=''.join(f'<line x1="70" y1="70" x2="{70+44*math.cos(math.radians(a)):.1f}" y2="{70+44*math.sin(math.radians(a)):.1f}" stroke="#a4a9b1" stroke-width="4"/>' for a in range(0,360,36))
T('<circle cx="70" cy="70" r="64" fill="#d9dce1" stroke="#9aa0a8" stroke-width="3"/>'+''.join(f'<line x1="{P(a,58,70,70)[0]:.1f}" y1="{P(a,58,70,70)[1]:.1f}" x2="{P(a,64,70,70)[0]:.1f}" y2="{P(a,64,70,70)[1]:.1f}" stroke="#fff" stroke-width="3"/>' for a in range(0,360,12))+'<circle cx="70" cy="70" r="50" fill="#f4f5f7" stroke="#9aa0a8" stroke-width="3"/>'+spokes+'<circle cx="70" cy="70" r="30" fill="none" stroke="#a4a9b1" stroke-width="3"/><circle cx="70" cy="70" r="9" fill="#9aa0a8"/>','wheels')
T('<path d="M16 84Q18 36 68 32Q112 30 118 78L134 84Q138 92 126 94L22 96Q14 94 16 84z" fill="url(#gW)" stroke="#9aa0a8" stroke-width="3" stroke-linejoin="round"/><path d="M68 32Q64 60 64 92" fill="none" stroke="#c4c8cf" stroke-width="3"/><circle cx="68" cy="31" r="4" fill="#c4c8cf"/>','topper')
T('<path d="M38 112Q44 62 92 34" fill="none" stroke="#9aa0a8" stroke-width="9" stroke-linecap="round"/><path d="M38 112Q44 62 92 34" fill="none" stroke="url(#gW)" stroke-width="6" stroke-linecap="round"/><circle cx="98" cy="30" r="14" fill="url(#gW)" stroke="#9aa0a8" stroke-width="2.5"/><path d="M24 120Q38 108 52 120L52 124H24z" fill="url(#gB)" stroke="#9aa0a8" stroke-width="2.5"/>','antenna_boost')
T('<g fill="url(#gW)" stroke="#9aa0a8" stroke-width="1.8" stroke-linejoin="round"><path d="M18 120L120 24 76 98z"/><path d="M12 100L96 30 60 84z"/><path d="M40 126L124 62 80 112z"/><path d="M26 110L70 56 56 98z"/></g>','trail')
random.seed(7);pts=[]
for i in range(24):
    r=64 if i%2==0 else 28; r*=random.uniform(.8,1.1); x,y=P(i*15-90,r,70,70); pts.append(f'{x:.1f},{y:.1f}')
pts2=[]
for i in range(16):
    r=30 if i%2==0 else 14; x,y=P(i*22.5-90,r,70,70); pts2.append(f'{x:.1f},{y:.1f}')
T(f'<polygon points="{" ".join(pts)}" fill="url(#gW)" stroke="#8e939b" stroke-width="2.5" stroke-linejoin="round"/><polygon points="{" ".join(pts2)}" fill="#c8ccd3" stroke="#8e939b" stroke-width="2" stroke-linejoin="round"/>','goal_explosion','status: reconstructed, jagged edge approximated (seeded random)')
T('<g fill="url(#gW)" stroke="#9aa0a8" stroke-width="2.5" stroke-linejoin="round"><ellipse cx="44" cy="98" rx="15" ry="12"/><ellipse cx="86" cy="86" rx="15" ry="12"/><ellipse cx="108" cy="104" rx="14" ry="11"/><path d="M56 98V40l42-12v58h-12V50l-18 5v43z"/><path d="M120 104V56q0-12-14-18l-2 8q8 4 8 12v46z"/></g>','engine_sound_anthem','status: reconstructed, note layout approximated')
key=lambda t,n:T(f'<rect x="20" y="30" width="100" height="80" rx="14" fill="#000" fill-opacity=".2" transform="translate(0 4)"/><rect x="20" y="28" width="100" height="80" rx="14" fill="url(#gB)" stroke="#fff" stroke-width="2.5"/><text x="70" y="82" text-anchor="middle" fill="#3b3e44" {FONT_COND} font-weight="800" font-size="48">{t}</text>',n)
key('L1','l1_button');key('R1','r1_button')
mg='<circle cx="52" cy="58" r="30" fill="none" stroke="url(#gW)" stroke-width="10"/><line x1="74" y1="80" x2="96" y2="102" stroke="url(#gW)" stroke-width="12" stroke-linecap="round"/><g stroke="#eceef1" stroke-width="9" stroke-linecap="round"><line x1="92" y1="40" x2="126" y2="40"/><line x1="92" y1="62" x2="126" y2="62"/><line x1="104" y1="84" x2="126" y2="84"/></g>'
T(mg,'filter_search')
T('<g stroke="#eceef1" stroke-width="10" stroke-linecap="round" fill="none"><line x1="14" y1="48" x2="78" y2="48"/><line x1="14" y1="70" x2="78" y2="70"/><line x1="14" y1="92" x2="78" y2="92"/><path d="M82 44l30 26-30 26"/></g>','quick_menu')
T('<rect x="12" y="12" width="116" height="116" rx="10" fill="#1478f5"/><path d="M36 72l22 22 46-50" fill="none" stroke="#fff" stroke-width="14" stroke-linecap="round" stroke-linejoin="round"/>','checkmark_equipped')
T('<path d="M52 44h42v34l-12 12v-12H52z" fill="#ffd530" stroke="#d8a800" stroke-width="3" stroke-linejoin="round" transform="translate(-10 0)"/>','new_indicator','status: reconstructed, shape approximated')
T(f'<rect x="28" y="28" width="84" height="84" rx="12" fill="url(#gB)" stroke="#fff" stroke-width="2.5"/><text x="70" y="90" text-anchor="middle" fill="#3b3e44" {FONT_COND} font-weight="800" font-size="56">F</text>','button_prompt_f')
T('<g transform="translate(28 28)">'+dpad(all_active=True,size=84)+'</g>','controller_prompt','status: reconstructed; top piece highlight in source not distinguishable')
# ---------- swatches ----------
import glob
sw={}
for f in sorted(glob.glob('assets/extracted/keyed/swatches/swatch_*.png')):
    im=np.asarray(Image.open(f).convert('RGBA')).astype(float); h,wd=im.shape[:2]
    top=im[int(h*.18):int(h*.26),int(wd*.3):int(wd*.7),:3].reshape(-1,3).mean(0); bot=im[int(h*.74):int(h*.82),int(wd*.3):int(wd*.7),:3].reshape(-1,3).mean(0)
    sw[os.path.basename(f)[:-4]]=('#%02x%02x%02x'%tuple(int(v) for v in top),'#%02x%02x%02x'%tuple(int(v) for v in bot))
meta=[]
for nm,(t,b) in sw.items():
    if nm=='swatch_none': continue
    sel=nm=='swatch_black_selected'
    body=f'<defs><linearGradient id="g" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{t}"/><stop offset="1" stop-color="{b}"/></linearGradient></defs>'
    if sel: body+=''.join(f'<rect x="{16-i}" y="{16-i}" width="{108+2*i}" height="{108+2*i}" rx="{16+i}" fill="none" stroke="#ff9a2e" stroke-opacity="{.16-i*.03:.2f}" stroke-width="3"/>' for i in range(4))+'<rect x="14" y="14" width="112" height="112" rx="16" fill="none" stroke="#ff9a2e" stroke-width="5"/>'
    body+=f'<rect x="20" y="20" width="100" height="100" rx="12" fill="url(#g)"/><path d="M96 120l24-24v12a12 12 0 0 1-12 12z" fill="#e9eaec" fill-opacity=".9"/>'
    w(f'swatches/{nm}.svg',svg(140,140,body,nm,desc='status: reconstructed; gradient colours sampled from keyed AI-sheet swatch (estimated)')); meta.append((nm,t,b))
none='<rect x="20" y="20" width="100" height="100" rx="12" fill="#2b2b2f"/><circle cx="70" cy="70" r="30" fill="none" stroke="#fff" stroke-width="10"/><line x1="49" y1="49" x2="91" y2="91" stroke="#fff" stroke-width="10" stroke-linecap="round"/><rect x="92" y="14" width="24" height="24" rx="5" fill="#1478f5"/><path d="M98 27l5 5 9-11" fill="none" stroke="#fff" stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round"/>'
w('swatches/swatch_none.svg',svg(140,140,none,'swatch_none'))
json.dump(meta,open('research/swatch_colors.json','w'),indent=1)
print('swatches',len(meta)+1)
