dots=''.join(f'<circle cx="{x}" cy="{y}" r="1.6" fill="#ffb21a" fill-opacity="{.55*(x-300)/137:.2f}"/>' for x in range(300,436,7) for y in range(10,108,7))
svg=f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 437 111" width="437" height="111"><title>menu_highlight_selected</title><desc>status: reconstructed from one estimated, rectified frame (menu text removed); colours sampled (249,89,5)</desc>
<defs><linearGradient id="o" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#ff5a05"/><stop offset=".6" stop-color="#fa5f08"/><stop offset="1" stop-color="#ff7a12"/></linearGradient>
<linearGradient id="s" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset=".5" stop-color="#ffd0a0" stop-opacity=".22"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient>
<clipPath id="c"><path d="M12 2H437L420 109H0L12 2z"/></clipPath></defs>
<path d="M0 6L12 0V6z" fill="#1a1a1a"/>
<path d="M12 2H437L420 109H0L12 2z" fill="url(#o)"/>
<g clip-path="url(#c)"><path d="M150 0H250L200 111H100z" fill="url(#s)"/>{dots}</g></svg>'''
open('assets/svg/menu_highlight_selected.svg','w').write(svg)
