from common import *
L=[("Charpentes","Conception et réalisation de charpentes en bois, solides et adaptées à chaque toiture."),
("Toiture et couverture","Travaux de toiture et de couverture, de la pose des fermes jusqu’aux finitions."),
("Paillotes et structures bois","Construction de paillotes et de structures en bois pour vos espaces extérieurs.")]
it="".join(f'<div class="it"><span class="no">{i+1:02d}</span><h4>{t}</h4><div class="r"></div><p>{d}</p></div>' for i,(t,d) in enumerate(L))
J='#D29B1E'  # jaune moutarde (choix du client, 06/12/2026)
body=f'''
<style>
.page{{background:#F6F1E4;color:#1E1E1E}}
.tag{{background:#161616;color:#F6F1E4}}
.big{{color:{J}}}
h1{{color:#161616}} h1 em{{color:#B07F10}}
.rule{{background:{J}}}
.lead{{color:#2E2E2E}}
.quote{{color:#9A6E0C}}
.vbar{{background:{J};left:14mm}}
.photo{{position:absolute;left:96mm;right:0;top:0;height:221mm}}
.photo img{{width:100%;height:100%;object-fit:cover;object-position:50% 40%;display:block}}
.col{{position:absolute;left:14mm;top:48mm;width:74mm}}
.logo{{position:absolute;left:20mm;top:12mm;width:32mm}}
.logo img{{width:100%;display:block}}
.trio{{position:absolute;left:14mm;width:74mm;top:176mm;background:#161616;color:#F6F1E4;padding:6mm 6mm;display:flex;flex-direction:column;gap:2.6mm}}
.trio div{{display:flex;align-items:center;gap:3mm;font-size:7pt;letter-spacing:.22em;text-transform:uppercase}}
.trio i{{width:6mm;height:.5mm;background:{J}}}
.col .big{{font-size:60pt}}
.col h1{{margin-top:3mm;font-size:26pt}}
.col .quote{{margin-top:6mm}}
.band{{position:absolute;left:0;right:0;bottom:0;height:76mm;background:{J}}}
.items{{position:absolute;left:14mm;right:14mm;top:232mm;display:grid;grid-template-columns:repeat(3,1fr)}}
.items .it{{padding:0 5mm;border-left:.3mm solid rgba(22,22,22,.25)}}
.items .it:first-child{{padding-left:0;border-left:none}}
.items .no{{color:#F6F1E4;background:#161616}}
.items h4{{margin-top:3.2mm;font-size:12.5pt;color:#161616}}
.items .r{{background:#161616;margin:2mm 0}}
.items p{{font-size:7pt;line-height:1.5;font-weight:400;color:#2A2416}}
.foot{{border-top-color:rgba(22,22,22,.25);color:#3A2F14;z-index:2}} .foot b{{color:#161616}}
.note{{color:#5A4818;z-index:2;bottom:4.2mm}}
</style>
<div class="vbar"></div>
<div class="logo"><img src="{b64('logo_calvin_home.png','image/png')}" alt="CALVIN HOME"></div>
<div class="photo"><img src="{b64('r05_charpente_client.jpg')}" alt=""></div>
<div class="col"><div class="big">05</div><div style="margin-top:5mm"><span class="tag">NOS DOMAINES D’ACTIVITÉ</span></div>
<h1>Charpente <em>et couverture</em></h1>
<div class="rule" style="margin-top:7mm"></div>
<p class="lead">Des charpentes en bois taillées et montées par nos équipes{F}: toitures à plusieurs pans, couvertures et paillotes, pour des ouvrages solides et durables.</p>
<p class="quote">Solidité, précision &amp; savoir-faire.</p></div>
<div class="trio"><div><i></i>Étude &amp; plans</div><div><i></i>Taille &amp; montage</div><div><i></i>Couverture &amp; finitions</div></div>
<div class="band"></div><div class="items">{it}</div>'''
html=page('Page 15 · Charpente et couverture',body,'15')
open(ROOT/'page15_charpente_couverture.html','w').write(html)
