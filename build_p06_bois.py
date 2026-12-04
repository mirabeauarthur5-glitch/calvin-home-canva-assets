import sys;sys.path.insert(0,'/home/user/calvin-home')
from common import *
it=items([("Portes et fenêtres","Fabrication et pose de portes et fenêtres en bois, pleines ou vitrées."),
("Cuisines et placards","Fabrication de cuisines et de placards adaptés à votre espace."),
("Dressings et rangements","Dressings et meubles de rangement pensés pour optimiser chaque mètre carré."),
("Ouvrages sur mesure","Conception et réalisation d’ouvrages en bois sur mesure, selon vos envies.")])
body=f'''
<style>
.head{{position:absolute;left:14mm;right:14mm;top:32mm;display:grid;grid-template-columns:auto 1fr;gap:9mm;align-items:end}}
.head .lead{{max-width:84mm}}
.mosaic{{position:absolute;left:0;right:14mm;top:82mm;height:128mm;display:grid;grid-template-columns:1.32fr 1fr;grid-template-rows:1fr 54mm;gap:3.5mm}}
.mosaic div{{position:relative;overflow:hidden}}
.mosaic img{{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;display:block}}
.a{{grid-row:1 / 3;clip-path:polygon(0 0,100% 0,100% 100%,0 100%)}}
.b{{}}
.c{{background:rgb(224,216,203)}}
.c img{{object-fit:contain!important}}
.lbl{{position:absolute;left:0;bottom:0;font-size:5.6pt;letter-spacing:.14em;color:var(--cream);background:var(--wood);padding:1mm 2mm}}
.items{{position:absolute;left:14mm;right:14mm;top:222mm;display:grid;grid-template-columns:repeat(4,1fr);gap:6mm}}
.items h4{{font-size:12.5pt}}
</style>
<div class="vbar" style="right:14mm"></div>
<div class="head"><div class="big">04</div>
<div><span class="tag">NOS DOMAINES D’ACTIVITÉ</span><h1 style="margin-top:4mm">Menuiserie <em>bois</em></h1></div></div>
<p class="lead" style="position:absolute;left:14mm;top:66mm;width:150mm">La noblesse du bois, travaillée avec précision{F}: portes, fenêtres, cuisines, placards et dressings conçus et fabriqués sur mesure dans nos ateliers.</p>
<div class="mosaic">
<div class="a"><img src="{b64('r04_atelier.jpg')}" style="object-position:50% 55%" alt=""><span class="lbl" style="left:14mm">FABRICATION EN ATELIER</span></div>
<div class="b"><img src="{b64('r04_cuisine.jpg')}" style="object-position:40% 55%" alt=""><span class="lbl">CUISINE SUR MESURE</span></div>
<div class="c"><img src="{b64('r04_porte.jpg')}" alt=""><span class="lbl">PORTE BOIS VITRÉE</span></div>
</div>
<div class="items">{it}</div>'''
open('/home/user/calvin-home/page07_menuiserie_bois.html','w').write(page('Page 7 · Menuiserie bois',body,'07'))
