import math,os,json
from PIL import Image
import numpy as np
OUT='assets/svg/'
def P(a,r,cx,cy): t=math.radians(a); return cx+r*math.cos(t),cy+r*math.sin(t)
def arc(cx,cy,r,a0,a1):
    x0,y0=P(a0,r,cx,cy);x1,y1=P(a1,r,cx,cy);large=1 if (a1-a0)%360>180 else 0
    return f'M{x0:.2f} {y0:.2f}A{r} {r} 0 {large} 1 {x1:.2f} {y1:.2f}'
def svg(w,h,body,title,defs='',desc='status: reconstructed (hand-built SVG from AI sprite sheet + footage; not extracted)'):
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}"><title>{title}</title><desc>{desc}</desc><defs>{DEFS}{defs}</defs>{body}</svg>'
DEFS='''<linearGradient id="gW" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff"/><stop offset="1" stop-color="#c8ccd3"/></linearGradient>
<linearGradient id="gB" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#f4f5f7"/><stop offset="1" stop-color="#b9bec7"/></linearGradient>
<linearGradient id="gD" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#4a4d52"/><stop offset="1" stop-color="#2c2e32"/></linearGradient>
<radialGradient id="gDisc" cx=".5" cy=".4" r=".7"><stop offset="0" stop-color="#4b4e53"/><stop offset="1" stop-color="#26282c"/></radialGradient>'''
def infinity(cx,cy,a,sw,fill='url(#gW)'):
    pts=[]
    for i in range(161):
        t=2*math.pi*i/160; d=1+math.sin(t)**2
        pts.append((cx+a*math.cos(t)/d, cy+a*math.sin(t)*math.cos(t)/d*1.35))
    d='M'+' L'.join(f'{x:.2f} {y:.2f}' for x,y in pts)+'Z'
    return f'<path d="{d}" fill="none" stroke="#7d828a" stroke-width="{sw+3}" stroke-linejoin="round" opacity=".55"/><path d="{d}" fill="none" stroke="{fill}" stroke-width="{sw}" stroke-linejoin="round"/>'
def w(path,s): 
    os.makedirs(os.path.dirname(OUT+path),exist_ok=True); open(OUT+path,'w').write(s)
FONT_UI="font-family=\"Inter,Roboto,'Helvetica Neue',Arial,sans-serif\""
FONT_COND="font-family=\"'Barlow Condensed','Rajdhani',Oswald,'Arial Narrow',sans-serif\""
# ---------- D-pad ----------
UP='M45 40V25Q45 21.5 47.5 19L57.6 9Q60 7 62.4 9L72.5 19Q75 21.5 75 25V40Z'
def dpad(active=(),dark=False,size=120,all_active=False):
    g=''
    for k,rot in (('up',0),('right',90),('down',180),('left',270)):
        on=all_active or k in active
        if dark: on=k in active
        fill='url(#gW)' if on else '#4d4d52'
        op='1' if on else '.82'
        stroke='#8e939b' if on else '#2a2a2e'
        g+=f'<g transform="rotate({rot} 60 60)"><path d="{UP}" fill="{fill}" opacity="{op}" stroke="{stroke}" stroke-width="3" stroke-linejoin="round"/><path d="{UP}" fill="none" stroke="#fff" stroke-opacity="{".9" if on else ".35"}" stroke-width="1" transform="translate(0 0)"/></g>'
    return f'<g transform="scale({size/120})">{g}</g>'
for nm,act,full in (('06_dpad_full',(),True),('07_dpad_up',('up',),False),('08_dpad_down',('down',),False),('09_dpad_left',('left',),False),('10_dpad_right',('right',),False)):
    w(f'hud/{nm}.svg',svg(120,120,dpad(act,dark=not full,all_active=full),nm))
# ---------- boost ring ----------
def ring_body():
    c=150;b=''
    b+=f'<circle cx="{c}" cy="{c}" r="138" fill="none" stroke="#fff" stroke-opacity=".85" stroke-width="2.5"/><circle cx="{c}" cy="{c}" r="131" fill="none" stroke="#fff" stroke-opacity=".45" stroke-width="1.5"/>'
    b+=f'<circle cx="{c}" cy="{c}" r="106" fill="none" stroke="#fff" stroke-opacity=".16" stroke-width="28"/>'
    b+=f'<path d="{arc(c,c,106,100,350)}" fill="none" stroke="#fff" stroke-opacity=".42" stroke-width="28"/>'
    for i in range(24):
        x0,y0=P(i*15,96,c,c);x1,y1=P(i*15,122,c,c)
        b+=f'<line x1="{x0:.1f}" y1="{y0:.1f}" x2="{x1:.1f}" y2="{y1:.1f}" stroke="#fff" stroke-opacity=".7" stroke-width="2"/>'
    b+=f'<circle cx="{c}" cy="{c}" r="86" fill="none" stroke="#fff" stroke-width="6" stroke-opacity=".95"/><circle cx="{c}" cy="{c}" r="77" fill="none" stroke="#fff" stroke-width="1.8" stroke-opacity=".8"/>'
    for a in (0,90,180,270): b+=f'<path d="{arc(c,c,86,a-6,a+6)}" stroke="#fff" stroke-width="11" fill="none"/>'
    return b
w('hud/01_boost_ring.svg',svg(300,300,ring_body(),'01_boost_ring'))
w('hud/02_infinity_sym.svg',svg(180,180,f'<circle cx="90" cy="90" r="84" fill="url(#gDisc)" stroke="#8b9097" stroke-width="3"/><circle cx="90" cy="90" r="78" fill="none" stroke="#000" stroke-opacity=".25" stroke-width="2"/>'+infinity(90,90,40,12),'02_infinity_sym'))
def band(c,r0,r1,a0,a1,step):
    b=f'<path d="{arc(c,c,(r0+r1)/2,a0,a1)}" fill="none" stroke="#fff" stroke-width="{r1-r0}" stroke-opacity=".94"/>'
    a=a0+step
    while a<a1:
        x0,y0=P(a,r0,c,c);x1,y1=P(a,r1,c,c); b+=f'<line x1="{x0:.1f}" y1="{y0:.1f}" x2="{x1:.1f}" y2="{y1:.1f}" stroke="#9aa0a8" stroke-opacity=".7" stroke-width="1.6"/>';a+=step
    return b
cam_small=lambda x,y,s=1:f'<g transform="translate({x} {y}) scale({s})"><circle cx="14" cy="14" r="13" fill="#d9dce1" stroke="#fff" stroke-width="2"/><rect x="6" y="9" width="12" height="10" rx="3" fill="#fff"/><path d="M19 12l6-3v10l-6-3z" fill="#fff"/></g>'
body=band(150,112,138,105,345,13.3)+f'<circle cx="150" cy="150" r="96" fill="url(#gDisc)" stroke="#fff" stroke-width="3" stroke-opacity=".9"/><path d="{arc(150,150,104,100,350)}" stroke="#fff" stroke-width="2" fill="none" stroke-opacity=".85"/>'+infinity(150,150,46,13)
body+=f'<text x="150" y="318" text-anchor="middle" fill="#fff" {FONT_COND} font-weight="700" font-size="20" letter-spacing="1">BALL CAM</text>'+cam_small(214,300,.9)
w('hud/03_boost_meter_full.svg',svg(300,340,body,'03_boost_meter_full'))
bc=f'<circle cx="60" cy="42" r="30" fill="#c9ccd2" fill-opacity=".55" stroke="#fff" stroke-width="3"/><rect x="42" y="31" width="26" height="22" rx="7" fill="none" stroke="#fff" stroke-width="3"/><path d="M69 39l11-6v18l-11-6z" fill="#fff"/><circle cx="88" cy="68" r="13" fill="#9a9ea6" stroke="#fff" stroke-width="2.5"/><path d="M88 61l6.5 11h-13z" fill="none" stroke="#fff" stroke-width="2"/><text x="60" y="102" text-anchor="middle" fill="#fff" {FONT_COND} font-weight="700" font-size="24">BALL CAM</text>'
w('hud/04_ball_cam.svg',svg(120,112,bc,'04_ball_cam'))
rs='<path d="M38 4h24l-12 14z" fill="url(#gW)" stroke="#fff" stroke-width="2"/><circle cx="50" cy="62" r="42" fill="url(#gB)" stroke="#fff" stroke-width="3"/><circle cx="50" cy="62" r="32" fill="url(#gW)" stroke="#8e939b" stroke-width="3"/>'+f'<text x="50" y="76" text-anchor="middle" fill="#3b3e44" {FONT_UI} font-weight="800" font-size="40">R</text>'
w('hud/05_r_stick.svg',svg(100,110,rs,'05_r_stick'))
def prompt(nm,label,icon):
    ic=icon
    txt=f'<text x="46" y="31" fill="#fff" {FONT_UI} font-weight="600" font-size="22" stroke="#000" stroke-opacity=".35" stroke-width="3" paint-order="stroke">{label}</text>'
    w(f'hud/{nm}.svg',svg(260,44,ic+txt,nm))
rmini='<g transform="translate(4 4)"><path d="M12 0h14l-7 8z" fill="#fff"/><rect x="2" y="9" width="32" height="26" rx="9" fill="url(#gW)" stroke="#8e939b" stroke-width="2"/><text x="18" y="29" text-anchor="middle" font-weight="800" font-size="19" fill="#3b3e44" '+FONT_UI+'>R</text></g>'
dm=f'<g transform="translate(6 6)">{dpad(all_active=True,size=32)}</g>'
prompt('11_reset_kickoff','Reset Kickoff',rmini)
for nm,l in (('12_take_possession','Take Possession'),('13_start_dribble','Start Dribble'),('14_pass_ball','Pass Ball'),('15_launch_ball','Launch Ball'),('16_defend_shot','Defend Shot')): prompt(nm,l,dm)
open('research/svg_notes.txt','w').write('prompt D-pad icons: highlighted direction per action NOT resolved from sources; drawn neutral.\n')
