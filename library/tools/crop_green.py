import sys,json;sys.path.insert(0,'tools')
from chroma import *
OUT='assets/extracted/keyed/'
log=[]
def save(rgba,path,src,bbox,note=''):
    c,bb=autocrop(rgba)
    if c is None: return
    Image.fromarray(c,'RGBA').save(path)
    log.append(dict(path=path,source=src,source_cell_xywh=bbox,size=[c.shape[1],c.shape[0]],note=note))
hud=["01_boost_ring","02_infinity_sym","03_boost_meter_full","04_ball_cam","05_r_stick","06_dpad_full","07_dpad_up","08_dpad_down","09_dpad_left","10_dpad_right","11_reset_kickoff","12_take_possession","13_start_dribble","14_pass_ball","15_launch_ball","16_defend_shot"]
def hud_cells(ys,top_ex,bot_ex):
    cells=[]
    for i in range(4): cells.append((i*336,ys[0],336,ys[1]-ys[0]))
    for i in range(6): cells.append((i*224,ys[1],224,ys[2]-ys[1]))
    for i in range(6): cells.append((i*224,ys[2],224,ys[3]-ys[2]))
    return [(x+3,y+3+top_ex,w-6,h-6-top_ex-bot_ex) for x,y,w,h in cells]
for n,tag,ys,te,be in ((27,'hud_v1',[0,378,602,756],0,26),(28,'hud_v2',[0,336,546,756],26,0)):
    a=load(n);bg=bgcolor(a);k=key_neutral(a,bg)
    for (x,y,w,h),nm in zip(hud_cells(ys,te,be),hud):
        save(k[y:y+h,x:x+w],f'{OUT}{tag}/{nm}.png',f'1000568{n}.jpg',[x,y,w,h],'neutral-matte key; semi-transparency estimated')
a=load(29);bg=bgcolor(a);k=key_neutral(a,bg,kill=0.3)
ui=["icon_001_party","icon_002_search","icon_003_currency","icon_004_player_avatar","icon_005_chat_indicator","icon_006_party_add","icon_007_notif_badge","icon_008_status_indicator"]
xs=[(40,295),(378,630),(714,966),(1050,1302)];ys=[(55,335),(420,685)]
for i,nm in enumerate(ui):
    x0,x1=xs[i%4];y0,y1=ys[i//4]
    kk=k[y0+3:y1-3,x0+3:x1-3].copy()
    note='neutral-matte key; green parts of icon (status dots) are partly keyed out' if i in(3,7) else 'neutral-matte key'
    save(kk,f'{OUT}ui_icons/{nm}.png','100056829.jpg',[x0,y0,x1-x0,y1-y0],note)
a=load(30);bg=bgcolor(a);k=key_neutral(a,bg,kill=0.3)
tab=["car_body","decal_paint","wheels","topper","antenna_boost","trail","goal_explosion","engine_sound_anthem","l1_button","r1_button","filter_search","quick_menu","checkmark_equipped","new_indicator","button_prompt_f","controller_prompt"]
cx=[28,192,355,519,682,846,1009,1173];cells=[(cx[i],84) for i in range(8)]+[(cx[i],307) for i in range(4)]+[(cx[i],530) for i in range(4)]
for (x,y),nm in zip(cells,tab):
    save(k[y+4:y+138,x+4:x+138],f'{OUT}tab_icons/{nm}.png','1000568{30}.jpg'.replace('{30}','30'),[x,y,142,142],'neutral-matte key')
def comps(n,names,dest,minA,tag):
    a=load(n);bg=bgcolor(a);k=key_dist(a,bg)
    m=k[...,3]>128; mo=ndi.binary_opening(m,iterations=3)
    lab,_=ndi.label(ndi.binary_dilation(mo,iterations=4)); out=[]
    for s in ndi.find_objects(lab):
        h=s[0].stop-s[0].start;w=s[1].stop-s[1].start
        if h*w>=minA and h>=60 and w>=60: out.append((s[0].start,s[1].start,h,w))
    out.sort(key=lambda t:(round(t[0]/70),t[1])); print(n,len(out),'expected',len(names))
    for (y,x,h,w),nm in zip(out,names):
        save(k[max(y-4,0):y+h+4,max(x-4,0):x+w+4],f'{OUT}{dest}/{nm}.png',f'10005680{n}.jpg',[x,y,w,h],'distance key')
items=["no_topper","ghost","birthday_cake","sushi","pancakes","crown","halo","hat","library_card","cap_hat","keyboard","trail_classic","trail_red","trail_blue","trail_cyan","trail_orange","trail_yellow","trail_purple_pink","trail_white","trail_green","trail_patterned_chain"]
comps(31,items,'items',9000,'items')
sw=["swatch_none","swatch_sienna","swatch_crimson","swatch_grey","swatch_orange","swatch_purple","swatch_sky_blue","swatch_black_selected","swatch_cobalt","swatch_forest_green","swatch_lime","swatch_pink","swatch_saffron","swatch_titanium_white","l1_button","painted_wheel_icon","r1_button","checkmark"]
comps(32,sw,'swatches',3500,'sw')
json.dump(log,open('research/keyed_crops.json','w'),indent=1)
print(len(log))
