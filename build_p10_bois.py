from common import *
L=[("Portes et fenêtres","Fabrication et pose de portes et fenêtres en bois, pleines ou vitrées."),
("Cuisines et placards","Fabrication de cuisines et de placards adaptés à votre espace."),
("Dressings et rangements","Dressings et meubles de rangement pensés pour optimiser chaque mètre carré."),
("Ouvrages sur mesure","Conception et réalisation d’ouvrages en bois sur mesure, selon vos envies.")]
it="".join(f'<div class="it"><span class="no">{i+1:02d}</span><h4>{t}</h4><div class="r"></div><p>{d}</p></div>' for i,(t,d) in enumerate(L))
G='#4B5320'
body=f'''
<style>
.page{{background:#F4F3EE;color:#1E1E1E}}
.tag{{background:#161616;color:#F4F3EE}}
.big{{color:{G}}}
h1{{color:#161616}} h1 em{{color:{G}}}
.rule{{background:{G}}}
.lead{{color:#2E2E2E}}
.quote{{color:{G}}}
.vbar{{background:{G};left:14mm}}
.photo{{position:absolute;left:96mm;right:0;top:0;height:221mm}}
.photo img{{width:100%;height:100%;object-fit:cover;object-position:38% 50%;display:block;clip-path:polygon(0 0,100% 0,100% 100%,0 100%)}}
.col{{position:absolute;left:14mm;top:48mm;width:74mm}}
.trio{{position:absolute;left:14mm;width:74mm;top:176mm;background:#161616;color:#F4F3EE;padding:6mm 6mm;display:flex;flex-direction:column;gap:2.6mm}}
.trio div{{display:flex;align-items:center;gap:3mm;font-size:7pt;letter-spacing:.22em;text-transform:uppercase}}
.trio i{{width:6mm;height:.5mm;background:#8A9A5B}}
.col .big{{font-size:60pt}}
.col h1{{margin-top:3mm;font-size:26pt}}
.col .lead{{margin-top:0}}
.col .quote{{margin-top:6mm}}
.band{{position:absolute;left:0;right:0;bottom:0;height:76mm;background:{G}}}
.items{{position:absolute;left:14mm;right:14mm;top:232mm;display:grid;grid-template-columns:repeat(4,1fr)}}
.items .it{{padding:0 4.5mm;border-left:.3mm solid rgba(255,255,255,.22)}}
.items .it:first-child{{padding-left:0;border-left:none}}
.items .no{{color:#F4F3EE;background:#161616}}
.items h4{{margin-top:3.2mm;font-size:12pt;color:#FFFFFF}}
.items .r{{background:#161616;margin:2mm 0}}
.items p{{font-size:6.9pt;line-height:1.5;font-weight:300;color:#E3E5D6}}
.foot{{border-top-color:rgba(255,255,255,.22);color:#E3E5D6;z-index:2}} .foot b{{color:#FFFFFF}}
.note{{color:#C9CCB5;z-index:2;bottom:4.2mm}}
</style>
<div class="vbar"></div>
<div class="photo"><img src="{b64('r04_buffet.jpg')}" alt=""></div>
<div class="col"><div class="big">04</div><div style="margin-top:5mm"><span class="tag">NOS DOMAINES D’ACTIVITÉ</span></div>
<h1>Menuiserie <em>bois</em></h1>
<div class="rule" style="margin-top:7mm"></div>
<p class="lead">La noblesse du bois, travaillée avec précision{F}: portes, fenêtres, cuisines, placards et dressings conçus et fabriqués sur mesure dans nos ateliers.</p>
<p class="quote">Chaleur, caractère &amp; savoir-faire.</p></div>
<div class="trio"><div><i></i>Conception</div><div><i></i>Fabrication en atelier</div><div><i></i>Pose &amp; finitions</div></div>
<div class="band"></div><div class="items">{it}</div>'''
open('/home/user/calvin-home/page10_menuiserie_bois.html','w').write(page('Page 10 · Menuiserie bois',body,'10'))
