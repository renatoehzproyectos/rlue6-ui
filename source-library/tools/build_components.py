import json,os,shutil,glob,collections
SC={k:json.load(open(f'specifications/screens/{k}.json')) for k in('main_menu','selector','garage','hud')}
EL={e['id']:(sid,e) for sid,s in SC.items() for e in s['elements']}
def bounds(*ids): return [dict(element=i,screen=EL[i][0],reference_resolution='1920x1080',bounds=EL[i][1]['bounds'],normalized_bounds=EL[i][1]['normalized_bounds'],status='estimated') for i in ids if i in EL]
U='assets/svg/ui/';T='assets/svg/tabs/';H='assets/svg/hud/'
C=[]
def c(cat,id,name,desc,src,assets=(),els=(),style=None,states=None,anims=None,conf=0.4,status='partially_documented',notes=''):
    C.append(dict(id=id,name=name,category=cat,description=desc,source_references=list(src),associated_assets=list(assets),dimensions=bounds(*els) or 'not_measured',
      styling=style or {},states=states or [],animation_refs=anims or [],confidence=conf,status=status,notes=notes))
# Global
c('global','comp_global_topbar_icon_cluster','Top-left icon cluster','Pill with party, search, currency icons (top-left, all menu screens)',['main-30','sele-13','root-47'],[U+'icon_001_party.svg',U+'icon_002_search.svg',U+'icon_003_currency.svg'],['mm_topleft_icons','sel_topleft','gar_topleft'],conf=0.45)
c('global','comp_global_avatar_counter','Top-right avatar and counter','Avatar badge with status dots and small counter at top-right',['main-30','sele-13','root-47'],[U+'icon_004_player_avatar.svg',U+'icon_008_status_indicator.svg'],['mm_topright_avatar','sel_topright','gar_topright'],conf=0.4)
c('global','comp_global_notif_badge','Notification badge','Square + button with orange dot',['AI sheet 1000568029 only'],[U+'icon_007_notif_badge.svg'],conf=0.15,status='AI_sheet_only_not_seen_in_footage')
c('global','comp_global_chat_indicator','Chat indicator / CHAT (DOUBLE-TAP) prompt','Bottom-right chat prompt pill',['main-30','sele-13'],[U+'icon_005_chat_indicator.svg'],['mm_chat_prompt','sel_bottomright_prompt'],conf=0.3)
c('global','comp_global_button_prompts','Button prompt glyphs (L1, R1, F, d-pad)','Controller/keyboard glyphs used in hints',['root-47','AI sheet 1000568030'],[T+'l1_button.svg',T+'r1_button.svg',T+'button_prompt_f.svg',T+'controller_prompt.svg'],['gar_hint_l1','gar_hint_r1'],conf=0.4)
c('global','comp_global_checkmark_badge','Equipped checkmark badge','Blue check badge on equipped tiles',['root-47'],[T+'checkmark_equipped.svg'],conf=0.5)
c('global','comp_global_new_indicator','New item indicator (yellow dot)','Yellow dot top-left of tile',['root-47'],[T+'new_indicator.svg'],conf=0.4)
c('global','comp_global_background_wave','Wave-texture background','Diagonal wave texture used on selector and transition backgrounds',['sele-13','anim-02'],[],['sel_background'],conf=0.2,status='undocumented_asset_missing',notes='No clean asset; texture visible only in footage')
c('global','comp_global_save_indicator','SAVING... indicator','Text/spinner at top-left while saving',['root-37'],[],conf=0.2,status='not_measured')
# Navigation
c('navigation','comp_nav_main_menu_list','Main menu list','Vertical list PLAY/GARAGE/TRAINING/SHOP/ROCKET PASS',['main-00..52'],[],['mm_item_play','mm_item_garage','mm_item_training','mm_item_shop','mm_item_rocketpass'],{'typography':'type_menu_item'},['selected','adjacent','dim'],['anim_menu_highlight_wipe_in','anim_menu_item_reselect'],0.5)
c('navigation','comp_nav_menu_highlight','Menu selection highlight','Orange slanted parallelogram with halftone dots; text removed in SVG',['main-30','main-34..36'],['assets/svg/menu_highlight_selected.svg','assets/extracted/menu/menu_highlight_selected_PLAY_with_text.png'],['mm_highlight'],{'color_rgb':[249,89,5]},['selected'],['anim_menu_highlight_wipe_in'],0.5)
c('navigation','comp_nav_category_tabstrip','Garage category tab strip','Pill with 9 category icons, L1/R1 hints, filter and toggle buttons',['root-47'],[T+n+'.svg' for n in('car_body','decal_paint','wheels','topper','antenna_boost','trail','goal_explosion','engine_sound_anthem','filter_search','quick_menu')],['gar_tabstrip','gar_hint_l1','gar_hint_r1','gar_filter_btn','gar_toggle_btn'],{},['selected','unselected'],conf=0.45,notes='9th icon (potenciador/boost) and an extra icon not on the AI sheet')
# Menus / cards
c('menus','comp_menu_mode_selector','Mode selector container','Row of three portrait cards on red/blue gradient',['sele-00..13'],[],['sel_card1','sel_card2','sel_card3','sel_background'],{},['loading_placeholder','partial_reveal','focused'],['anim_selector_cards_reveal','anim_selector_focus_move'],0.4)
c('cards','comp_card_mode','Mode card','Portrait card with title and artwork (UNRANKED 2V2 / JUEGO LIBRE / PARTIDO PERSONALIZADO), orange border when focused',['sele-04..13'],['assets/extracted/selector/card_unranked_2v2_focused.png','assets/extracted/selector/card_juego_libre.png','assets/extracted/selector/card_partido_personalizado.png'],['sel_card1','sel_card2','sel_card3','sel_title1','sel_title2','sel_title3'],{'typography':'type_selector_card_title'},['focused','unfocused'],['anim_selector_focus_move'],0.35,notes='crops include baked text; reference only')
# Panels / buttons
c('panels','comp_panel_item_info','Item info panel','Dark navy panel with wave texture: header, item name, description, two buttons',['root-47','root-13..53'],[],['gar_info_panel'],{'typography':['type_panel_item_name','type_panel_item_desc'],'color_hint':'navy'},conf=0.4)
c('buttons','comp_button_primary','Primary button (ACCIONES DE OBJETO)','Solid blue button with white label and trailing icon',['root-47'],[],['gar_btn_primary'],{'typography':'type_button_label'},['primary_default'],conf=0.4)
c('buttons','comp_button_secondary','Secondary button (PERSONALIZAR)','Light grey/white button with dark label',['root-47'],[],['gar_btn_secondary'],{'typography':'type_button_label'},['secondary_default'],conf=0.4)
c('panels','comp_panel_banner_card','Player banner card','Green banner with avatar and name RL_Test_3 (Esto es Rocket League)',['root-03..11','match-33..35'],[],conf=0.2,status='not_measured')
# HUD
c('hud','comp_hud_boost_ring','Boost ring + infinity','Circular boost meter (infinity = unlimited)',['match-00..35','AI sheet 1000568027'],[H+'01_boost_ring.svg',H+'02_infinity_sym.svg',H+'03_boost_meter_full.svg'],['hud_boost'],{},['unlimited'],conf=0.45,notes='partial fill levels never observed')
c('hud','comp_hud_ball_cam','Ball cam indicator','Camera icon with triangle badge and BALL CAM label',['match-27','AI sheet 1000568027'],[H+'04_ball_cam.svg'],['hud_ballcam_label'],conf=0.3)
c('hud','comp_hud_r_stick','R stick glyph','R-stick glyph used by Reset Kickoff',['AI sheet'],[H+'05_r_stick.svg'],conf=0.3)
c('hud','comp_hud_dpad','D-pad glyph set','Full + 4 directional highlight variants',['AI sheet'],[H+f for f in sorted(os.listdir(H)) if 'dpad' in f],conf=0.4)
c('hud','comp_hud_action_prompts','Action prompt list','6 rows: Reset Kickoff, Take Possession, Start Dribble, Pass Ball, Launch Ball, Defend Shot',['match-00..29'],[H+f for f in sorted(os.listdir(H)) if f[:2] in('11','12','13','14','15','16')],['hud_prompts'],{'typography':'type_hud_prompt'},['visible','hidden'],conf=0.4,notes='d-pad highlight direction per row unresolved')
c('notifications','comp_notif_goal_scorer_banner','Goal scorer text banner','Text ¡RL_TEST_3 HA MARCADO! near top-centre',['match-06..11','match-18..22','match-30..31'],[],conf=0.15,status='not_measured',anims=['anim_goal_banner_in_out'])
# Garage / inventory
c('garage','comp_garage_title','Category title','Large category label (CARROCERÍA/RUEDAS/ADORNO/ANTENA/RASTRO/POTENCIADOR/HIMNO/EXPLOSIÓN DE GOL)',['root-13..53'],[],['gar_title'],{'typography':'type_garage_category_title'},conf=0.4)
c('garage','comp_garage_item_grid','Item grid','2-row grid, 8 columns, trailing placeholders',['root-47','root-28..35'],[],['gar_grid'],conf=0.4)
c('inventory','comp_inventory_item_tile','Item tile','Navy dotted tile (topper/trail art), new-dot, equipped check, selection border',['root-47'],['assets/extracted/keyed/items/'],['gar_tile_selected'],{},['default','selected','equipped','empty_placeholder'],conf=0.4,notes='tile art comes from AI sheet; unverified vs game')
c('garage','comp_garage_paint_swatch_grid','Paint swatch grid','Flat colour tiles with fold corner, none tile, large rainbow picker for body colour',['root-18..25','root-36','root-37'],['assets/svg/swatches/'],[],{},['none_selected','focused','default'],conf=0.5)
c('garage','comp_garage_preset_carousel','Preset thumbnails row','Bottom row of preset thumbnails and PRESET 4 info',['root-00..02'],[],conf=0.2,status='not_measured')
c('garage','comp_garage_car_preview','3D car preview','Turntable car preview reacting to selected item',['root-38','root-40','root-43','root-49'],[],['gar_car_preview'],conf=0.5,notes='3D render, not a UI asset')
# Matchmaking / loading / dialogs
c('matchmaking','comp_mm_loading_screen','Loading screen','RL logo, car+ball art, double chevrons, PRO TIP text, spinner',['sele-14..16'],[],conf=0.3,status='not_measured',anims=['anim_loading_chevrons'])
c('dialogs','comp_dialog_create_preset','Dialog: CREAR PREDEFINIDO','Modal with name field and CANCELAR/CONFIRMAR over blurred scene',['root-12'],[],conf=0.3,status='not_measured')
c('dialogs','comp_dialog_item_actions','Dialog: ACCIONES DE OBJETO','Modal with input and button over garage',['root-14'],[],conf=0.3,status='not_measured')
c('global','comp_transition_wipe','Screen transition wipe','Dark wave pattern + white blocks',['anim-00..34'],[],{},[],['anim_screen_transition_wipe'],0.35,status='behaviour_documented_asset_missing')
for cat in('scoreboard','settings','results'):
    C.append(dict(id=f'comp_{cat}_none',name=f'{cat} components',category=cat,description='No evidence in archive',source_references=[],associated_assets=[],dimensions='not_measured',styling={},states=[],animation_refs=[],confidence=0.0,status='not_observed'))
# write per-component files
for d in ('global','navigation','menus','panels','buttons','cards','hud','scoreboard','notifications','garage','inventory','matchmaking','settings','dialogs','loading','results'): os.makedirs(f'components/{d}',exist_ok=True)
for x in C:
    os.makedirs(f"components/{x['category']}",exist_ok=True); json.dump(x,open(f"components/{x['category']}/{x['id']}.json",'w'),indent=1,ensure_ascii=False)
json.dump(dict(count=len(C),components=C),open('components/components_catalog.json','w'),indent=1,ensure_ascii=False)
# screens folder
sd={'main_menu':'main-menu','selector':'matchmaking','garage':'garage','hud':'gameplay'}
for k,d in sd.items():
    os.makedirs(f'screens/{d}',exist_ok=True); shutil.copy(f'specifications/screens/{k}.json',f'screens/{d}/{k}.json')
for d in('inventory','settings','results'): os.makedirs(f'screens/{d}',exist_ok=True)
open('screens/settings/NOT_OBSERVED.md','w').write('No evidence in the archive.\n');open('screens/results/NOT_OBSERVED.md','w').write('No post-match/results screen in the archive.\n');open('screens/inventory/NOT_OBSERVED.md','w').write('Inventory list screen not distinct from garage grids; see screens/garage.\n')
# assets folder layout (copies)
lay={'icons':[U+'*.svg',T+'*.svg'],'hud':[H+'*.svg'],'buttons':[],'panels':[],'backgrounds':[],'textures':[],'decorative':['assets/svg/menu_highlight_selected.svg'],'garage':['assets/svg/swatches/*.svg'],'inventory':['assets/extracted/keyed/items/*.png'],'notifications':[],'typography':[],'reconstructed':[]}
for d,pats in lay.items():
    os.makedirs(f'assets/{d}',exist_ok=True)
    for pat in pats:
        for f in glob.glob(pat): shutil.copy(f,f'assets/{d}/'+os.path.basename(f))
for d in('buttons','panels','backgrounds','textures','notifications','typography'): open(f'assets/{d}/EMPTY_NOT_EXTRACTED.md','w').write('No clean asset extracted for this category (see research/missing_assets.json).\n')
print(len(C))
