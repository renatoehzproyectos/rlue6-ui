import json
K=1920/1456
cap=lambda disp_h: round(disp_h*K)
T=dict(
 note='Font families could NOT be identified from filmed, compressed frames. Entries give visual class and open-source look-alikes as stand-ins; sizes are derived from estimated glyph-box heights (cap height ~0.7 em) and carry large error.',
 styles=[
  dict(id='type_menu_item',used_in=['mm_item_*'],visual_class='heavy condensed italic sans, uppercase, slanted ~10-12 deg, soft outer shadow on dim items',
       similar_open_fonts=['Barlow Condensed ExtraBold Italic','Oswald Bold Italic','Rajdhani Bold'],cap_height_px_1080=cap(45),font_size_px_range=[70,90],
       colors=dict(selected='dark (~#2a2a2a) on orange',adjacent='white',dim='white at reduced opacity (fades with distance - unverified)'),letter_spacing='tight (unmeasured)',text_transform='uppercase',alignment='left',dynamic=False,confidence=0.3,status='estimated'),
  dict(id='type_selector_card_title',used_in=['sel_title1..3'],visual_class='extra-heavy condensed sans, uppercase, white with dark soft shadow/outline',similar_open_fonts=['Anton','Bebas Neue','Barlow Condensed Black'],
       cap_height_px_1080=cap(42),font_size_px_range=[60,80],note='card 3 title (PARTIDO PERSONALIZADO) rendered visibly smaller/narrower: probable auto-fit for long text',alignment='center',text_transform='uppercase',dynamic=True,confidence=0.3,status='estimated'),
  dict(id='type_garage_category_title',used_in=['gar_title'],visual_class='bold condensed sans, uppercase, white',similar_open_fonts=['Barlow Condensed Bold','DIN Condensed Bold'],cap_height_px_1080=cap(39),font_size_px_range=[62,78],alignment='left',text_transform='uppercase',dynamic=True,confidence=0.3,status='estimated'),
  dict(id='type_panel_item_name',used_in=['gar_info_panel title (CLÁSICO)'],visual_class='bold condensed sans uppercase',similar_open_fonts=['Barlow Condensed Bold'],cap_height_px_1080=cap(25),font_size_px_range=[38,48],dynamic=True,confidence=0.25,status='estimated'),
  dict(id='type_panel_item_desc',used_in=['gar_info_panel subtitle'],visual_class='regular/medium humanist sans, sentence case, white',similar_open_fonts=['Inter','Roboto'],font_size_px_range=[20,26],dynamic=True,confidence=0.2,status='estimated'),
  dict(id='type_button_label',used_in=['gar_btn_primary','gar_btn_secondary'],visual_class='bold condensed sans uppercase; white on blue (primary), dark grey on white (secondary)',similar_open_fonts=['Barlow Condensed SemiBold'],cap_height_px_1080=cap(17),font_size_px_range=[26,34],dynamic=True,confidence=0.25,status='estimated'),
  dict(id='type_hud_prompt',used_in=['hud_prompts'],visual_class='medium rounded/grotesque sans, Title Case, white with soft dark shadow',similar_open_fonts=['Inter Medium','Roboto Medium'],font_size_px_range=[22,28],cap_height_px_1080=cap(13),dynamic=True,confidence=0.3,status='estimated',
       note='sheet-based SVGs use 22 px Inter as stand-in'),
  dict(id='type_hud_label_ballcam',used_in=['hud_ballcam_label'],visual_class='bold condensed uppercase (per AI sheet 04_ball_cam); too small to verify in footage',similar_open_fonts=['Barlow Condensed Bold'],confidence=0.2,status='unverified'),
  dict(id='type_subtitle_overlay',used_in=['YouTube captions'],note='NOT game UI; exclude',status='excluded')],
 dynamic_text_regions=['menu item labels (localized EN/ES)','selector card titles','garage category title','item name/description','player name on banner','scorer banner text','pro-tip text on loading screen','preset names','dialog fields'],
 localization_evidence='Menu and garage appear in English and Spanish (JUGAR/GARAJE/ENTRENAMIENTO vs PLAY/GARAGE/TRAINING); SHOP and ROCKET PASS remain untranslated.',
 number_formatting='not observed (no scoreboard/timer/boost number visible)')
json.dump(T,open('specifications/typography.json','w'),indent=1,ensure_ascii=False)
ST=dict(note='States are only listed when at least one frame shows them. Frame ids refer to research/contact_sheet_index.json.',components=[
 dict(component='menu_item',states=[
  dict(name='selected',evidence=['main-09','main-10','main-11 (GARAGE: main-12..28)','main-29..31 (PLAY)'],visual='orange slanted highlight, dark text'),
  dict(name='adjacent',evidence=['main-12..28 (PLAY white above selected)'],visual='white text, no highlight'),
  dict(name='dim',evidence=['main-00..08','main-24..28'],visual='low-opacity white/grey text; appears to fade progressively down the list (unverified)'),
  dict(name='highlight_transition',evidence=['main-32..35'],visual='highlight shows a white block at its right end while shrinking/growing - animation frame, see animations.json')]),
 dict(component='selector_card',states=[
  dict(name='loading_placeholder',evidence=['sele-00'],visual='grey blank cards with spinner glyph; middle card has orange border'),
  dict(name='partial_reveal',evidence=['sele-01','sele-02','sele-03'],visual='artwork appears with white wipe blocks'),
  dict(name='focused',evidence=['sele-04 (card1)','sele-05..06 (card2)','sele-07..11 (card3)'],visual='orange border (card1 red art: orange border; others also orange)'),
  dict(name='unfocused',evidence=['sele-04..13'],visual='no border')]),
 dict(component='garage_tile',states=[
  dict(name='default',evidence=['root-47'],visual='navy tile with dot texture, yellow new-dot top-left'),
  dict(name='selected',evidence=['root-47','root-13','root-28..32'],visual='orange border'),
  dict(name='equipped',evidence=['root-47'],visual='blue check badge top-right + blue underline'),
  dict(name='empty_placeholder',evidence=['root-47','root-28'],visual='flat grey tile, no icon')]),
 dict(component='category_tab',states=[dict(name='selected',evidence=['root-47'],visual='white circular background behind icon'),dict(name='unselected',evidence=['root-47'],visual='grey icon on dark pill')]),
 dict(component='paint_swatch',states=[dict(name='none_selected',evidence=['root-24','root-33'],visual='prohibition glyph tile, orange frame when focused'),dict(name='focused',evidence=['root-24','root-36','root-37'],visual='orange frame'),dict(name='default',evidence=['root-24..25'],visual='flat colour tile with folded corner')]),
 dict(component='button',states=[dict(name='primary_default',evidence=['root-47'],visual='solid blue, white label, icon right'),dict(name='secondary_default',evidence=['root-47'],visual='white/light grey, dark label, small icon right'),dict(name='hover/pressed/disabled',evidence=[],status='not observed')]),
 dict(component='dialog',states=[dict(name='open_modal',evidence=['root-12','root-14'],visual='centred modal over blurred scene, fields and 2 buttons'),dict(name='closed',evidence=['root-13'],visual='no modal')]),
 dict(component='hud_boost',states=[dict(name='unlimited(infinity)',evidence=['match-00..35'],visual='ring with infinity symbol'),dict(name='partial/empty boost',evidence=[],status='not observed')]),
 dict(component='hud_prompts',states=[dict(name='visible',evidence=['match-00..29'],visual='6-row list bottom-left'),dict(name='hidden',evidence=['match-30..35'],visual='list absent')]),
 dict(component='save_indicator',states=[dict(name='saving',evidence=['root-37'],visual='SAVING... text top-left')])])
json.dump(ST,open('specifications/states.json','w'),indent=1)
IN=dict(note='Interactions are those demonstrated by sequences of frames; no behaviour is inferred beyond that.',items=[
 dict(id='ix_menu_selection',desc='Selection moves between menu items; highlight re-targets (PLAY<->GARAGE). Mouse cursor visible.',evidence=['main-09..11','main-12..16','main-29..35'],confidence=0.6),
 dict(id='ix_menu_localization',desc='Menu appears in Spanish after language change.',evidence=['main-37..52'],confidence=0.6),
 dict(id='ix_selector_focus',desc='Focus moves across the 3 cards (orange border follows).',evidence=['sele-04..11'],confidence=0.6),
 dict(id='ix_menu_to_selector',desc='PLAY leads to mode selector (cards loading in).',evidence=['sele-00..03'],confidence=0.3,note='no frame shows the click; order inferred from timestamps'),
 dict(id='ix_garage_category_switch',desc='Switching tab changes title (CARROCERÍA, RUEDAS, ADORNO, ANTENA, RASTRO, POTENCIADOR, HIMNO, EXPLOSIÓN DE GOL) and grid content.',evidence=['root-13..53'],confidence=0.7),
 dict(id='ix_garage_item_preview',desc='Focusing an item updates the 3D car preview (red wheels, ghost topper, trail/boost effects).',evidence=['root-38','root-40','root-43','root-49'],confidence=0.7),
 dict(id='ix_item_actions_dialog',desc='ACCIONES DE OBJETO opens a modal.',evidence=['root-14'],confidence=0.5),
 dict(id='ix_create_preset',desc='CREAR PREDEFINIDO modal with name field and CANCELAR/CONFIRMAR.',evidence=['root-12'],confidence=0.5),
 dict(id='ix_paint_pick',desc='Colour swatches selected; SAVING... indicator appears after change.',evidence=['root-24..25','root-36','root-37'],confidence=0.4),
 dict(id='ix_banner_slot_focus',desc='Focus moves among three slot buttons under banner.',evidence=['root-04..11'],confidence=0.5),
 dict(id='ix_scroll',desc='Scrolling of grids',status='not observed'),dict(id='ix_matchmaking_party',desc='Party/queue interactions',status='not observed')])
json.dump(IN,open('specifications/interactions.json','w'),indent=1)
print('ok')
