import sys;sys.path.insert(0,'/home/user/calvin-home')
from common import *
it=items([("Portes et fenêtres","Fabrication et installation de portes et fenêtres aluminium, adaptées à vos dimensions."),
("Baies vitrées et coulissants","Baies vitrées et ouvertures coulissantes pour des espaces lumineux et ouverts."),
("Ouverture à la française","Menuiseries aluminium à la française, alliant élégance, robustesse et facilité d’usage."),
("Ouvrages et structures","Ouvrages et structures en aluminium réalisés sur mesure selon vos projets.")])
body=f'''
<style>
.main{{position:absolute;right:0;top:0;width:118mm;height:168mm}}
.main img{{width:100%;height:100%;object-fit:cover;object-position:45% 50%;display:block;clip-path:polygon(18% 0,100% 0,100% 100%,0 100%,0 12%)}}
.inset{{position:absolute;left:56mm;top:118mm;width:44mm}}
.inset .f{{height:53mm;border:1.6mm solid var(--bg);background:var(--bg);box-shadow:0 0 0 .3mm var(--line)}}
.inset img{{width:100%;height:100%;object-fit:cover;object-position:50% 50%;display:block}}
.col{{position:absolute;left:14mm;top:30mm;width:70mm}}
.items{{position:absolute;left:14mm;right:14mm;top:190mm;display:grid;grid-template-columns:1fr 1fr;gap:7mm 12mm}}
.items .it{{border-top:.3mm solid var(--line);padding-top:3.4mm}}
</style>
<div class="vbar" style="left:14mm"></div>
<div class="main"><img src="{b64('r03_atelier.jpg')}" alt=""></div>
<div class="col"><div class="big">03</div><div style="margin-top:6mm"><span class="tag">NOS DOMAINES D’ACTIVITÉ</span></div>
<h1 style="margin-top:5mm">Menuiserie <em>aluminium</em></h1><div class="rule"></div>
<p class="lead" style="width:58mm">Lumière, espace et modernité{F}: nous fabriquons et installons des menuiseries aluminium sur mesure, pensées pour durer et valoriser chaque ouverture.</p></div>
<div class="inset"><div class="f"><img src="{b64('r03_porte.jpg')}" alt=""></div><div class="cap">Porte-fenêtre aluminium,<br>2 vantaux à la française</div></div>
<div class="items">{it}</div>'''
open('/home/user/calvin-home/page07_menuiserie_aluminium.html','w').write(page('Page 7 · Menuiserie aluminium',body,'07'))
