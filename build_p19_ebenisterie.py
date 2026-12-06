from common import *
L=[("Meubles sur mesure","Tables, bureaux, commodes et bibliothèques fabriqués selon vos dimensions et vos envies."),
("Assises et salons","Chaises, fauteuils et structures de canapés en bois massif, solides et confortables."),
("Finitions et vernis","Ponçage, teinte, vernis et laque pour un mobilier durable et soigné.")]
it="".join(f'<div class="it"><span class="no">{i+1:02d}</span><h4>{t}</h4><div class="r"></div><p>{d}</p></div>' for i,(t,d) in enumerate(L))
J='#9C7040'; N='#3A2A1C'; C='#E3C79E'  # bois clair (consigne client 06/12/2026) : chêne clair, accent chêne doré, texte brun
body=f'''
<style>
.page{{background:#FBF6EE;color:#1E1E1E}}
.tag{{background:{N};color:#F5EDE1}}
.big{{color:{J}}}
h1{{color:{N}}} h1 em{{color:{J}}}
.rule{{background:{J}}}
.lead{{color:#2E2E2E}}
.quote{{color:#8C6238}}
.vbar{{background:{J};left:14mm}}
.photo{{position:absolute;left:96mm;right:0;top:0;height:221mm}}
.photo img{{width:100%;height:100%;object-fit:cover;object-position:42% 30%;display:block}}
.col{{position:absolute;left:14mm;top:48mm;width:74mm}}
.logo{{position:absolute;left:20mm;top:12mm;width:32mm}}
.logo img{{width:100%;display:block}}
.trio{{position:absolute;left:14mm;width:74mm;top:176mm;background:{N};color:#FBF6EE;padding:6mm 6mm;display:flex;flex-direction:column;gap:2.6mm}}
.trio div{{display:flex;align-items:center;gap:3mm;font-size:7pt;letter-spacing:.22em;text-transform:uppercase}}
.trio i{{width:6mm;height:.5mm;background:{C}}}
.col .big{{font-size:60pt}}
.col h1{{margin-top:3mm;font-size:26pt}}
.col .quote{{margin-top:6mm}}
.band{{position:absolute;left:0;right:0;bottom:0;height:76mm;background:linear-gradient(rgba(196,154,104,.55),rgba(196,154,104,.55)),#BC9363 url({b64('texture_chene_clair.jpg')}) center/cover}}
.items{{position:absolute;left:14mm;right:14mm;top:232mm;display:grid;grid-template-columns:repeat(3,1fr)}}
.items .it{{padding:0 5mm;border-left:.3mm solid rgba(58,42,28,.25)}}
.items .it:first-child{{padding-left:0;border-left:none}}
.items .no{{color:#FBF6EE;background:{N}}}
.items h4{{margin-top:3.2mm;font-size:12.5pt;color:{N}}}
.items .r{{background:{N};margin:2mm 0}}
.items p{{font-size:7pt;line-height:1.5;font-weight:400;color:#2E2116}}
.foot{{border-top-color:rgba(58,42,28,.25);color:#3A2A1C;z-index:2}} .foot b{{color:{N}}}
.note{{color:#3A2A1C;z-index:2;bottom:4.2mm}}
</style>
<div class="vbar"></div>
<div class="logo"><img src="{b64('logo_calvin_home.png','image/png')}" alt="CALVIN HOME"></div>
<div class="photo"><img src="{b64('r06_ebeniste.jpg')}" alt=""></div>
<div class="col"><div class="big">06</div><div style="margin-top:5mm"><span class="tag">NOS DOMAINES D’ACTIVITÉ</span></div>
<h1>Ébénisterie <em>et mobilier</em></h1>
<div class="rule" style="margin-top:7mm"></div>
<p class="lead">Des meubles en bois fabriqués dans notre atelier{F}: tables, assises, rangements et pièces uniques, pensés pour durer et faits à vos mesures.</p>
<p class="quote">Le bois, façonné avec passion.</p></div>
<div class="trio"><div><i></i>Dessin &amp; choix du bois</div><div><i></i>Fabrication en atelier</div><div><i></i>Finitions &amp; livraison</div></div>
<div class="band"></div><div class="items">{it}</div>'''
html=page('Page 19 · Ébénisterie et mobilier',body,'19')
open(ROOT/'page19_ebenisterie_mobilier.html','w').write(html)
