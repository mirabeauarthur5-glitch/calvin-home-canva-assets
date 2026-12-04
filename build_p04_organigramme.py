from common import *
NB='‑'
def card(cls,img,role,name):
    return f'<div class="card {cls}"><div class="ph"><img src="{b64(img)}" alt=""></div><div class="role">{role}</div><div class="nm">{name}</div></div>'
def lv(n,label,top,dark=False):
    return f'<div class="lv{" dk" if dark else ""}" style="top:{top}mm"><b>{n}</b><span>{label}</span></div>'
body=f'''
<style>
.vbar{{left:14mm}}
.head{{position:absolute;left:14mm;right:14mm;top:24mm}}
.head h1{{font-size:29pt;margin-top:3.5mm}}
.card{{position:absolute;text-align:center;width:60mm}}
.ph{{border-radius:50%;overflow:hidden;background:#262320;box-shadow:0 0 0 1.3mm var(--bg),0 0 0 1.7mm var(--bronze);margin:0 auto 3.4mm}}
.ph img{{width:100%;height:100%;object-fit:cover;display:block}}
.role{{font-size:5.6pt;letter-spacing:.16em;font-weight:500;color:var(--cream);background:var(--wood);display:inline-block;padding:.9mm 2mm;text-transform:uppercase;line-height:1.45}}
.nm{{font-family:'Cormorant Garamond',serif;font-size:12pt;font-weight:500;margin-top:1.6mm;line-height:1.08}}
.g{{left:75mm;top:58mm}} .g .ph{{width:33mm;height:33mm}} .g .nm{{font-size:16pt}} .g .role{{font-size:6.2pt;letter-spacing:.22em}}
.a{{left:75mm;top:115mm}} .a .ph{{width:23mm;height:23mm}}
.k1,.k2{{top:163mm}} .k1 .ph,.k2 .ph{{width:23mm;height:23mm}} .k1{{left:30mm}} .k2{{left:120mm}}
.band{{position:absolute;left:0;right:0;bottom:0;height:21mm;background:#262320}}
.c1,.c2,.c3{{top:223mm}} .c1 .ph,.c2 .ph,.c3 .ph{{width:25mm;height:25mm;box-shadow:0 0 0 1.3mm var(--bg),0 0 0 1.7mm var(--bronze)}}
.c1{{left:22mm}} .c2{{left:75mm}} .c3{{left:128mm}}
.lines{{position:absolute;left:0;top:0;width:210mm;height:297mm}}
.lv{{position:absolute;left:14mm;display:flex;flex-direction:column;gap:.6mm}}
.lv b{{font-family:'Cormorant Garamond',serif;font-variant-numeric:lining-nums;font-size:19pt;font-weight:400;color:var(--bronze);line-height:1}}
.lv span{{font-size:5.4pt;letter-spacing:.24em;text-transform:uppercase;color:var(--muted)}}
.lv.dk span{{color:#b9ab97}}
.foot{{border-top:none;color:#d9cdb9;z-index:2;bottom:8.4mm}} .foot b{{color:var(--bronze)}}
</style>
<div class="vbar"></div>
<div class="head">
 <span class="tag">PRÉSENTATION GÉNÉRALE</span>
 <h1>Notre équipe <em>&amp; organisation</em></h1>
</div>
<div class="band"></div>
<svg class="lines" viewBox="0 0 210 297">
 <g stroke="#A27B4C" stroke-width=".45" fill="none">
  <line x1="105" y1="109.5" x2="105" y2="113.5"/>
  <line x1="105" y1="154.5" x2="105" y2="158"/>
  <line x1="60" y1="158" x2="150" y2="158"/><line x1="60" y1="158" x2="60" y2="161"/><line x1="150" y1="158" x2="150" y2="161"/>
  <line x1="105" y1="158" x2="105" y2="217"/>
  <line x1="52" y1="217" x2="158" y2="217"/><line x1="52" y1="217" x2="52" y2="221"/><line x1="105" y1="217" x2="105" y2="221"/><line x1="158" y1="217" x2="158" y2="221"/>
 </g>
 <g fill="#A27B4C"><circle cx="105" cy="158" r=".8"/><circle cx="105" cy="217" r=".8"/></g>
</svg>
{lv('01','Direction',66)}
{lv('02','Administration',120)}
{lv('03','Commercial',167)}
{lv('04','Production',226)}
{card('g','pt_gerant.jpg','Gérant','Alvine Djembo')}
{card('a','pt_assistante.jpg','Assistante comptable et administrative','MBANGO Thiéfaine Reggiana')}
{card('k1','pt_commerciale1.jpg','Commerciale','Reine Claude Eliézère<br>Wouatinou')}
{card('k2','pt_commerciale2.jpg','Commerciale',f'Bintoma{NB}Ngonne<br>Michelle{NB}Syllia')}
{card('c1','pt_menuiserie.jpg','Chef d’équipe menuiserie','Malouenda Espoir')}
{card('c2','pt_garnissage.jpg','Chef d’équipe garnissage','Ibouanga Ngoma Blaise')}
{card('c3','pt_finition.jpg','Chef d’équipe finition','Mwanza Sounda')}
'''
html=page('Page 4 · Notre équipe & organisation',body,'04').replace('<div class="note">Visuels d’inspiration</div>','')
open('/home/user/calvin-home/page04_organigramme.html','w').write(html)
