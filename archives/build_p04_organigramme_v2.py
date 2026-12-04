from common import *
def card(cls,img,role,name):
    return f'<div class="card {cls}"><div class="ph"><img src="{b64(img)}" alt=""></div><div class="tx"><div class="role">{role}</div><div class="nm">{name}</div></div></div>'
body=f'''
<style>
.vbar{{left:14mm}}
.head{{position:absolute;left:14mm;right:14mm;top:28mm}}
.head h1{{font-size:31pt;margin-top:4mm}}
.head .lead{{max-width:110mm;margin-top:3mm}}
.lines{{position:absolute;left:0;top:0;width:210mm;height:297mm}}
.card{{position:absolute;text-align:center}}
.ph{{border-radius:50%;overflow:hidden;background:#262320;box-shadow:0 0 0 1.4mm var(--bg),0 0 0 1.8mm var(--bronze);margin:0 auto}}
.ph img{{width:100%;height:100%;object-fit:cover;display:block}}
.role{{font-size:5.6pt;letter-spacing:.16em;font-weight:500;color:var(--cream);background:var(--wood);display:inline-block;padding:.9mm 2mm;text-transform:uppercase;line-height:1.45}}
.nm{{font-family:'Cormorant Garamond',serif;font-size:12.5pt;font-weight:500;margin-top:1.8mm;line-height:1.08}}
.g{{left:70mm;width:70mm;top:69mm}} .g .ph{{width:40mm;height:40mm}} .g .tx{{margin-top:3.6mm}} .g .nm{{font-size:17pt}} .g .role{{font-size:6.2pt;letter-spacing:.22em}}
.a{{left:122mm;top:126mm;display:flex;align-items:center;gap:4.5mm;text-align:left}} .a .ph{{width:25mm;height:25mm;flex:none;margin:0}} .a .tx{{width:50mm}}
.k1,.k2,.c1,.c2,.c3{{width:56mm}} .k1 .ph,.k2 .ph,.c1 .ph,.c2 .ph,.c3 .ph{{width:27mm;height:27mm}} .tx{{margin-top:3.4mm}}
.k1{{left:32mm;top:163mm}} .k2{{left:122mm;top:163mm}}
.c1{{left:15mm;top:228mm}} .c2{{left:77mm;top:228mm}} .c3{{left:139mm;top:228mm}}
.pole{{position:absolute;font-family:'Cormorant Garamond',serif;font-style:italic;font-size:10.5pt;color:var(--wood);background:var(--bg);padding:0 2mm}}
</style>
<div class="vbar"></div>
<svg class="lines" viewBox="0 0 210 297">
 <polyline points="52,100 105,65 158,100" fill="none" stroke="#C9B59A" stroke-width=".45"/>
 <polyline points="58,100 105,69 152,100" fill="none" stroke="#C9B59A" stroke-width=".2"/>
 <g stroke="#A27B4C" stroke-width=".45" fill="none">
  <line x1="105" y1="129" x2="105" y2="221"/>
  <line x1="105" y1="138.5" x2="122" y2="138.5"/>
  <line x1="60" y1="157" x2="150" y2="157"/><line x1="60" y1="157" x2="60" y2="161"/><line x1="150" y1="157" x2="150" y2="161"/>
  <line x1="43" y1="221" x2="167" y2="221"/><line x1="43" y1="221" x2="43" y2="226"/><line x1="105" y1="221" x2="105" y2="226"/><line x1="167" y1="221" x2="167" y2="226"/>
 </g>
 <g fill="#A27B4C"><circle cx="105" cy="138.5" r=".8"/><circle cx="105" cy="157" r=".8"/><circle cx="105" cy="221" r=".8"/></g>
</svg>
<div class="head">
 <span class="tag">PRÉSENTATION GÉNÉRALE</span>
 <h1>Notre équipe <em>&amp; organisation</em></h1>
 <p class="lead">Une organisation claire, de la direction jusqu’aux ateliers, pour accompagner chaque projet avec rigueur.</p>
</div>
{card('g','pt_gerant.jpg','Gérant','Alvine Djembo')}
{card('a','pt_assistante.jpg','Assistante comptable<br>et administrative','MBANGO Thiéfaine Reggiana')}
<div class="pole" style="left:14mm;top:152.6mm">Pôle commercial</div>
{card('k1','pt_commerciale1.jpg','Commerciale','Reine Claude Eliézère<br>Wouatimou')}
{card('k2','pt_commerciale2.jpg','Commerciale','Bintoma‑Ngonne<br>Michelle‑Syllia')}
<div class="pole" style="left:14mm;top:216.6mm">Ateliers</div>
{card('c1','pt_menuiserie.jpg','Chef d’équipe menuiserie','Malouenda Espoir')}
{card('c2','pt_garnissage.jpg','Chef d’équipe garnissage','Ibouanga Ngoma Blaise')}
{card('c3','pt_finition.jpg','Chef d’équipe finition','Mwanza Sounda')}
'''
html=page('Page 4 · Notre équipe & organisation',body,'04').replace('<div class="note">Visuels d’inspiration</div>','')
open('/home/user/calvin-home/page04_organigramme.html','w').write(html)
