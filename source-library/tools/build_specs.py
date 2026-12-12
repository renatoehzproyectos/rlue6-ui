import json,numpy as np,colorsys
from PIL import Image
W,H=1920,1080; K=1920/1456
def B(x0,y0,x1,y1):
    x,y,w,h=round(x0*K),round(y0*K),round((x1-x0)*K),round((y1-y0)*K)
    return dict(bounds=dict(x=x,y=y,width=w,height=h),normalized_bounds=dict(x=round(x/W,4),y=round(y/H,4),width=round(w/W,4),height=round(h/H,4)))
def E(id,name,box,z,**kw):
    d=dict(id=id,name=name,**B(*box),z_index=z,status='estimated',confidence=kw.pop('conf',0.4));d.update(kw);return d
def screen(sid,name,frame,rect,elements,notes):
    return dict(id=sid,name=name,reference_resolution=dict(width=W,height=H),source_frame=frame,rectified_frame=rect,
      measurement_method='boxes placed by eye on a manually rectified frame of a filmed monitor; error likely +-15-30 px; NOT pixel-accurate',elements=elements,notes=notes)
S={}
S['main_menu']=screen('screen_main_menu','Main menu','Footage/main menu/Screenshot_20261211-134619_YouTube.png','references_rectified/main-30_rect.png',[
 E('mm_highlight','Selected item highlight (orange parallelogram)',(32,222,363,303),10,status='measured_on_rectified_frame',conf=0.5,color_rgb=[249,89,5],asset='assets/svg/menu_highlight_selected.svg'),
 E('mm_item_play','Menu item PLAY (selected state)',(72,240,175,285),20),
 E('mm_item_garage','Menu item GARAGE (adjacent, white)',(68,320,205,358),20),
 E('mm_item_training','Menu item TRAINING (dim)',(70,396,228,430),20),
 E('mm_item_shop','Menu item SHOP (dim)',(70,470,160,505),20),
 E('mm_item_rocketpass','Menu item ROCKET PASS (dim)',(70,545,298,583),20),
 E('mm_topleft_icons','Top-left icon pill (party/search/currency)',(78,0,210,22),30,conf=0.25,note='cut by frame edge'),
 E('mm_topright_avatar','Top-right avatar + counter',(1340,38,1405,82),30),
 E('mm_chat_prompt','Bottom-right CHAT (DOUBLE-TAP) prompt',(1168,770,1312,802),30),
 E('mm_scene','3D scene: Octane on grass + stadium',(0,0,1456,819),0,conf=0.6)],
 'Item list left-aligned at ~x=0.04W; vertical pitch ~76 px in 1080p (estimated); items adjacent to selection are white, farther ones dimmer.')
S['selector']=screen('screen_selector','Mode selector (3 cards)','Footage/selector y pantalla de carga/Screenshot_20261211-143132_YouTube.png','references_rectified/sele-13_rect.png',[
 E('sel_card1','Card UNRANKED 2V2 (focused, orange border)',(205,180,585,695),10,conf=0.4),
 E('sel_card2','Card JUEGO LIBRE',(600,187,945,670),10),
 E('sel_card3','Card PARTIDO PERSONALIZADO',(963,185,1283,655),10),
 E('sel_title1','Card title 1',(258,240,532,282),20),E('sel_title2','Card title 2',(665,255,880,297),20),E('sel_title3','Card title 3',(972,255,1272,287),20),
 E('sel_topleft','Top-left icon cluster',(70,30,200,72),30),E('sel_topright','Top-right avatar + counter',(1330,35,1405,85),30),
 E('sel_bottomright_prompt','Bottom-right prompt',(1358,755,1420,785),30,conf=0.25),
 E('sel_background','Red-to-blue/purple gradient background with diagonal wave texture',(0,0,1456,819),0,conf=0.5)],
 'Cards are portrait (~0.74 aspect for card1, ~0.71 for 2-3, estimated); decreasing widths probably keystone error, not design. Focused card has orange border and appears larger (unverified).')
S['garage']=screen('screen_garage_category','Garage - category grid (RASTRO)','Footage/Screenshot_20261211-142731_YouTube.png','references_rectified/root-47_rect.png',[
 E('gar_title','Category title RASTRO',(137,458,278,497),20),
 E('gar_tabstrip','Category tab strip (pill, 9 icons)',(183,497,648,543),20,asset='assets/svg/tabs/'),
 E('gar_hint_l1','L1 hint',(140,520,162,540),20,conf=0.3),E('gar_hint_r1','R1 hint',(668,510,690,528),20,conf=0.3),
 E('gar_filter_btn','Filter/search button',(710,500,746,532),20,conf=0.3),E('gar_toggle_btn','Secondary toggle button',(751,505,773,527),20,conf=0.3),
 E('gar_grid','Item grid (2 rows x 8 cols, last 3 per row empty placeholders)',(142,553,1410,740),20),
 E('gar_tile_selected','Grid tile 1: selected + equipped (orange border, blue underline, check badge)',(142,565,308,650),25,asset='assets/extracted/keyed/items/'),
 E('gar_info_panel','Right info panel (dark navy, wave pattern)',(1133,100,1452,415),20),
 E('gar_btn_primary','Primary button ACCIONES DE OBJETO (blue)',(1153,365,1452,415),30,color_hint='blue'),
 E('gar_btn_secondary','Secondary button PERSONALIZAR (white)',(1158,432,1455,485),30),
 E('gar_topleft','Top-left icon pill',(82,35,208,70),30),E('gar_topright','Top-right avatar + counter',(1340,45,1405,85),30),
 E('gar_quickmenu_hint','Bottom-left hint: ABRIR MENÚ RÁPIDO',(52,760,265,795),30),
 E('gar_car_preview','3D car preview on turntable',(0,20,1130,470),0,conf=0.5)],
 'Tile grid in perspective after rectification; tile pitch roughly 160-165 px display (~215 px at 1080p) estimated. Yellow dot top-left of each tile = new-item indicator.')
S['hud']=screen('screen_hud','Gameplay HUD (dev build)','Footage/match/Screenshot_20261211-143330_YouTube (1).png','references_rectified/match-27_rect.png',[
 E('hud_boost','Boost ring with infinity symbol (bottom-right)',(1220,555,1410,750),20,asset='assets/svg/hud/03_boost_meter_full.svg',conf=0.45),
 E('hud_ballcam_label','Ball cam label + icon under ring',(1288,760,1418,782),20,conf=0.3),
 E('hud_prompts','Action prompt list (6 rows) bottom-left',(40,605,185,795),20,asset='assets/svg/hud/11_reset_kickoff.svg ... 16_defend_shot.svg',conf=0.4),
 E('hud_scene','3D game view',(0,0,1456,819),0,conf=0.6)],
 'No scoreboard, timer or score visible in the sampled HUD frame; boost shows infinity (unlimited boost) - dev/test build. Ring diameter ~245 px at 1080p; centre ~ (0.90W, 0.80H), estimated.')
for k,v in S.items(): json.dump(v,open(f'specifications/screens/{k}.json','w'),indent=1)
# ---- colour sampling from rectified frames (camera-biased) ----
def mean(frame,box,pct=None):
    im=np.asarray(Image.open(frame).convert('RGB')).astype(float); x0,y0,x1,y1=[round(v*K) for v in box]; p=im[y0:y1,x0:x1].reshape(-1,3)
    if pct: lum=p.mean(1); p=p[lum>=np.percentile(lum,pct)]
    return [int(v) for v in p.mean(0)]
g='references_rectified/root-47_rect.png'
pal={
 'ui_blue_primary_button':mean(g,(1170,375,1300,405)),'ui_white_secondary_button':mean(g,(1170,440,1250,478)),
 'ui_panel_navy':mean(g,(1150,230,1280,340)),'ui_text_white_title':mean(g,(137,458,278,497),95),
 'ui_tile_bg_navy':mean(g,(330,575,470,640)),'ui_tile_empty_grey':mean(g,(965,560,1100,635)),
 'menu_highlight_orange':[249,89,5],
 'selector_card_unranked_red':mean('references_rectified/sele-13_rect.png',(230,350,330,420)),'selector_card_libre_blue':mean('references_rectified/sele-13_rect.png',(640,200,900,230)),
 'selector_card_custom_grey':mean('references_rectified/sele-13_rect.png',(990,200,1250,230))}
out=dict(note='sampled_from_filmed_monitor: colours are biased by camera exposure, white balance, moire and compression; use as hints (estimated). Swatch colours are from the AI sprite sheet, not game-verified.',
  sampled=pal,sheet_swatches=json.load(open('research/swatch_colors.json')))
json.dump(out,open('specifications/color_palette.json','w'),indent=1); print(pal)
