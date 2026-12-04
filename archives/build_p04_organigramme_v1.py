from common import *
SIL='<svg viewBox="0 0 40 40" width="46%"><circle cx="20" cy="14" r="7.5" fill="#A27B4C" opacity=".55"/><path d="M5 38c1.5-9 7.5-14 15-14s13.5 5 15 14z" fill="#A27B4C" opacity=".55"/></svg>'
def card(cls,ini,role,name,todo=False):
    face=f'<span class="ini">{ini}</span>' if ini else SIL
    nm=f'<div class="nm{" todo" if todo else ""}">{name}</div>'
    return f'<div class="card {cls}"><div class="ph">{face}</div><div class="tx"><div class="role">{role}</div>{nm}</div></div>'
body=f'''
<style>
.vbar{{left:14mm}}
.head{{position:absolute;left:14mm;right:14mm;top:30mm}}
.head h1{{font-size:34pt;margin-top:5mm}}
.head .lead{{max-width:105mm;margin-top:4mm}}
.roof{{position:absolute;left:0;top:0;width:210mm;height:297mm;pointer-events:none}}
.card{{position:absolute;text-align:center}}
.ph{{border-radius:50%;background:#E2D3BA;display:flex;align-items:center;justify-content:center;box-shadow:0 0 0 1.6mm var(--bg),0 0 0 2mm var(--bronze);overflow:hidden}}
.ph img{{width:100%;height:100%;object-fit:cover}}
.ini{{font-family:'Cormorant Garamond',serif;font-variant-numeric:lining-nums;color:var(--wood);font-weight:500;letter-spacing:.04em}}
.role{{font-size:6.2pt;letter-spacing:.2em;font-weight:500;color:var(--cream);background:var(--wood);display:inline-block;padding:1mm 2.2mm;text-transform:uppercase}}
.nm{{font-family:'Cormorant Garamond',serif;font-size:15pt;font-weight:500;margin-top:2.4mm;line-height:1.1}}
.nm.todo{{font-style:italic;color:var(--muted);font-size:12.5pt}}
.g{{left:65mm;width:80mm;top:84mm}} .g .ph{{width:46mm;height:46mm;margin:0 auto}} .g .ini{{font-size:34pt}} .g .tx{{margin-top:5mm}} .g .nm{{font-size:19pt}}
.a{{left:118mm;top:153mm;display:flex;align-items:center;gap:5mm;text-align:left}} .a .ph{{width:28mm;height:28mm;flex:none}} .a .ini{{font-size:20pt}} .a .tx{{width:52mm}} .a .role{{letter-spacing:.14em;line-height:1.5}}
.c1{{left:22mm;width:72mm;top:212mm}} .c2{{left:116mm;width:72mm;top:212mm}}
.c1 .ph,.c2 .ph{{width:34mm;height:34mm;margin:0 auto}} .c1 .ini,.c2 .ini{{font-size:24pt}} .c1 .tx,.c2 .tx{{margin-top:4.5mm}}
.legend{{position:absolute;left:14mm;top:150mm;width:62mm}}
.legend .lv{{display:grid;grid-template-columns:9mm 1fr;align-items:baseline;padding:2.2mm 0;border-top:.3mm solid var(--line)}}
.legend .lv:last-child{{border-bottom:.3mm solid var(--line)}}
.legend b{{font-family:'Cormorant Garamond',serif;font-variant-numeric:lining-nums;font-size:13pt;font-weight:500;color:var(--bronze)}}
.legend span{{font-size:6.6pt;letter-spacing:.18em;text-transform:uppercase;color:var(--anth)}}
</style>
<div class="vbar"></div>
<svg class="roof" viewBox="0 0 210 297">
 <polyline points="40,118 105,74 170,118" fill="none" stroke="#C9B59A" stroke-width=".45"/>
 <polyline points="46,118 105,78 164,118" fill="none" stroke="#C9B59A" stroke-width=".2"/>
 <g stroke="#A27B4C" stroke-width=".45" fill="none">
  <line x1="105" y1="149" x2="105" y2="200"/>
  <line x1="105" y1="167" x2="118" y2="167"/>
  <line x1="58" y1="200" x2="152" y2="200"/>
  <line x1="58" y1="200" x2="58" y2="208"/><line x1="152" y1="200" x2="152" y2="208"/>
 </g>
 <circle cx="105" cy="200" r=".9" fill="#A27B4C"/><circle cx="105" cy="167" r=".9" fill="#A27B4C"/>
</svg>
<div class="head">
 <span class="tag">PRÉSENTATION GÉNÉRALE</span>
 <h1>Notre équipe <em>&amp; organisation</em></h1>
 <p class="lead">Une organisation claire, de la direction jusqu’aux ateliers, pour accompagner chaque projet avec rigueur.</p>
</div>
<div class="legend">
 <div class="lv"><b>01</b><span>Direction</span></div>
 <div class="lv"><b>02</b><span>Administration &amp; comptabilité</span></div>
 <div class="lv"><b>03</b><span>Ateliers</span></div>
</div>
{card('g','AD','Gérant','Alvine Djembo')}
{card('a','TM','Assistante comptable<br>et administrative','MBANGO Thiéfaine Reggiana')}
{card('c1','EM','Chef d’équipe · Menuiserie','Malouenda Espoir')}
{card('c2','','Chef d’équipe · Garnissage &amp; tapisserie','Nom à confirmer',True)}
'''
open('/home/user/calvin-home/page04_organigramme.html','w').write(page('Page 4 · Notre équipe & organisation',body,'04'))
