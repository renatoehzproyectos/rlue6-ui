import json,collections
inv=json.load(open('research/archive_inventory.json'))['files']; idx=json.load(open('research/contact_sheet_index.json'))
p2id={v:k for k,v in idx.items()}
def secs(t): return int(t[9:11])*3600+int(t[11:13])*60+int(t[13:15])
seqs=[]
by=collections.defaultdict(list)
for r in inv:
    if r['path'] in p2id: by[r['folder']].append(r)
for f,rs in by.items():
    rs.sort(key=lambda r:(r['timestamp'],r['filename'])); cur=[]
    for r in rs:
        if cur and r['timestamp'][:8]==cur[-1]['timestamp'][:8] and secs(r['timestamp'])-secs(cur[-1]['timestamp'])<=3: cur.append(r)
        else:
            if len(cur)>1: seqs.append(cur)
            cur=[r]
    if len(cur)>1: seqs.append(cur)
seqs_out=[dict(folder=s[0]['folder'],frame_ids=[p2id[r['path']] for r in s],capture_clock=[s[0]['timestamp'][9:],s[-1]['timestamp'][9:]],clock_span_s=secs(s[-1]['timestamp'])-secs(s[0]['timestamp'])) for s in seqs]
TIM=dict(status='estimated',range_ms=[150,600],basis='ASSUMPTION - typical UI transition scale. Screenshot timestamps are phone clock times of manual captures, NOT video time, so real duration is unmeasurable from the archive.',confidence=0.1)
A=dict(
 timing_caveat='Capture timestamps cannot give animation duration or easing. Only the ORDER/STAGES of frames are evidence. All timing/easing below is estimated and low confidence.',
 animations=[
  dict(id='anim_menu_highlight_wipe_in',name='Menu highlight wipe-in with white leading bar',component='menu_item',
   evidence_frames=['main-34','main-35','main-36','main-29','main-30','main-32','main-33'],verification='verified_stages_from_multiple_frame_sets (2 sequences: PLAY 34-36 and 29-30; GARAGE 32-33)',
   initial_state='previous item white, no highlight on target',final_state='orange parallelogram full width (~437 px @1080p est.), dark text',
   intermediate=[dict(frame='main-34',desc='orange occupies left part, wide white block at right end, blue field stripe visible beyond'),dict(frame='main-35',desc='white block narrow, orange extended further right'),dict(frame='main-36',desc='no white block, highlight complete')],
   properties_changed=['highlight width/clip (left->right)','white leading-edge bar width shrinks then disappears'],direction='left_to_right',repetition='once per selection change',timing=TIM,easing=dict(status='unknown',confidence=0),
   note='The white bar may be a fixed-width leading edge that exits at the right; frames cannot distinguish shrinking vs exiting.'),
  dict(id='anim_menu_item_reselect',name='Previous item de-highlights while new highlight enters',component='menu_item',evidence_frames=['main-32','main-33'],
   verification='single sequence',intermediate=[dict(frame='main-32',desc='PLAY already white/unhighlighted while GARAGE highlight is entering with white block')],timing=TIM,confidence=0.3,
   note='No evidence about whether old highlight fades or retracts.'),
  dict(id='anim_screen_transition_wipe',name='Full-screen transition: content <-> dark wave pattern with white blocks',component='screen_transition',
   evidence_frames=[f'anim-{i:02d}' for i in range(35)],verification='verified_stages_across_5_sequence_groups; geometry of blocks not measurable',
   stages=['content visible (gameplay field / garage / goal-explosion preview / grass+Octane)','axis-aligned white rectangular blocks appear over part of content','content replaced by dark background with diagonal wave texture','blocks sweep again as next content appears'],
   observed_pairs=[dict(frames='anim-00..09',from_to='gameplay (car with prompts) -> pattern -> gameplay'),dict(frames='anim-10..15',from_to='gameplay <-> pattern'),dict(frames='anim-16..21',from_to='grass/Octane -> pattern'),dict(frames='anim-22..25',from_to='pattern -> garage presets (Octane, PRESET 4)'),dict(frames='anim-26..30',from_to='garage grid (anthem) -> pattern -> goal-explosion garage'),dict(frames='anim-31..34',from_to='pattern -> gameplay arena')],
   properties_changed=['block position','block size','content opacity/visibility'],direction='varies (blocks appear at different positions across frames)',timing=TIM,confidence=0.35,
   note='Blocks might be video-compression artifacts of a fast wipe rather than a design element; the repeated white rectangles across sequences suggest a designed wipe but this is unproven.'),
  dict(id='anim_selector_cards_reveal',name='Mode cards reveal',component='mode_selector',evidence_frames=['sele-00','sele-01','sele-02','sele-03'],verification='one sequence',
   initial_state='grey placeholder cards with spinner glyph; middle card has orange border',final_state='three illustrated cards, titles visible',intermediate=[dict(frame='sele-01',desc='artwork appearing, white blocks over cards 1-2'),dict(frame='sele-02..03',desc='artwork nearly complete, small white block remains on card 1')],timing=TIM,confidence=0.35),
  dict(id='anim_selector_focus_move',name='Focus border moves between cards',component='selector_card',evidence_frames=['sele-04','sele-05','sele-06','sele-07','sele-08','sele-09','sele-10','sele-11'],verification='sequence of stable states only (no tween frames)',timing=dict(status='unknown'),confidence=0.3),
  dict(id='anim_banner_slot_focus',name='Focus outline moves among 3 banner slots',component='banner_slots',evidence_frames=[f'root-{i:02d}' for i in range(4,12)],verification='stable states only',timing=dict(status='unknown'),confidence=0.3),
  dict(id='anim_loading_chevrons',name='Loading screen chevrons / spinner',component='loading_screen',evidence_frames=['sele-14','sele-15','sele-16'],verification='NOT verified: chevron and spinner identical position across frames; motion cannot be established',confidence=0.0),
  dict(id='anim_goal_banner_in_out',name='Goal scorer banner entrance/exit',component='goal_banner',evidence_frames=['match-06..11','match-18..22','match-30..31'],verification='NOT verified: only static appearances',confidence=0.0)],
 capture_sequences=seqs_out)
json.dump(A,open('animations/animations.json','w'),indent=1)
print(len(seqs_out),'sequences')
