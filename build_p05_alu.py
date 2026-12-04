import sys;sys.path.insert(0,'/home/user/calvin-home')
from common import *
L=[("Portes et fenêtres","Fabrication et installation de portes et fenêtres aluminium, adaptées à vos dimensions."),
("Baies vitrées et coulissants","Baies vitrées et ouvertures coulissantes pour des espaces lumineux et ouverts."),
("Ouverture à la française","Menuiseries aluminium à la française, alliant élégance, robustesse et facilité d’usage."),
("Ouvrages et structures","Ouvrages et structures en aluminium réalisés sur mesure selon vos projets.")]
it="".join(f'<div class="it"><span class="no">{i+1:02d}</span><h4>{t}</h4><div class="r"></div><p>{d}</p></div>' for i,(t,d) in enumerate(L))
body=f'''
<style>
.page{{background:#F3F3F1;color:#2B2B2B}}
.tag{{background:#1C1C1C;color:#F3F3F1}}
.big{{color:#8C8C8C}}
h1{{color:#1C1C1C}} h1 em{{color:#5A5A5A}}
.rule{{background:#E8742A}}
.lead{{color:#3A3A3A}}
.quote{{color:#5A5A5A}}
.vbar{{background:#E8742A}}
.main{{position:absolute;left:0;top:0;width:210mm;height:160mm}}
.main img{{width:100%;height:100%;object-fit:cover;object-position:50% 45%;display:block;clip-path:polygon(0 0,100% 0,100% 100%,24% 100%,0 84%)}}
.main .cap{{position:absolute;right:14mm;bottom:4mm;margin:0;font-size:5.2pt;letter-spacing:.16em;color:var(--cream);background:rgba(46,43,40,.55);padding:1mm 2mm}}
.vbar{{right:14mm;z-index:2}}
.col{{position:absolute;left:14mm;top:167mm;width:92mm}}
.col .big{{font-size:52pt}}
.col h1{{margin-top:3mm;font-size:24pt}}
.side{{position:absolute;left:116mm;right:14mm;top:178mm}}
.side .quote{{margin-top:5mm}}
.band{{position:absolute;left:0;right:0;bottom:0;height:83mm;background:#1C1C1C}}
.items{{position:absolute;left:14mm;right:14mm;top:229mm;display:grid;grid-template-columns:repeat(4,1fr)}}
.items .it{{padding:0 4.5mm;border-left:.3mm solid rgba(255,255,255,.18)}}
.items .it:first-child{{padding-left:0;border-left:none}}
.items .no{{color:#1C1C1C;background:#E8742A}}
.items h4{{margin-top:3.2mm;font-size:12pt;color:#FFFFFF}}
.items .r{{background:#8C8C8C}}
.items .r{{margin:2mm 0}}
.items p{{font-size:6.9pt;line-height:1.5;font-weight:300;color:#BDBDBD}}
.foot{{border-top-color:rgba(255,255,255,.18);color:#BDBDBD;z-index:2}} .foot b{{color:#E8742A}}
.note{{display:none}}
</style>
<div class="main"><img src="{b64('r03_facade_vitree.jpg')}" alt=""><span class="cap">VISUEL D’INSPIRATION</span></div>
<div class="vbar"></div>
<div class="col"><div class="big">03</div><div style="margin-top:4mm"><span class="tag">NOS DOMAINES D’ACTIVITÉ</span></div>
<h1>Menuiserie <em>aluminium</em></h1></div>
<div class="side"><div class="rule" style="margin-top:0"></div>
<p class="lead">Nous fabriquons et installons des menuiseries aluminium sur mesure, pensées pour durer et valoriser chaque ouverture.</p>
<p class="quote">Lumière, espace &amp; modernité.</p></div>
<div class="band"></div><div class="items">{it}</div>'''
open('/home/user/calvin-home/page07_menuiserie_aluminium.html','w').write(page('Page 7 · Menuiserie aluminium',body,'07'))
