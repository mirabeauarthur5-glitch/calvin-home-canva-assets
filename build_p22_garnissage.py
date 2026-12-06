from common import *
# Page 22 · ouverture Garnissage en pleine page (consigne client 06/12/2026) — photo canapé bleu
L=[("Canapés et fauteuils","Garnissage neuf ou réfection complète de vos canapés, fauteuils et chaises."),
("Têtes de lit et banquettes","Têtes de lit capitonnées, banquettes et poufs réalisés sur mesure."),
("Tissus et coussins","Velours, bouclettes, lins et cuirs, coussins et finitions assortis.")]
it="".join(f'<div class="it"><span class="n">{i+1:02d}</span><h4>{t}</h4><p>{d}</p></div>' for i,(t,d) in enumerate(L))
body=f'''<style>
.page{{background:#161412;color:#F4F2EF}}
.bg{{position:absolute;inset:0;background:url({b64('r07_canape_bleu.jpg')}) 50% 50%/cover}}
.sh{{position:absolute;inset:0;background:linear-gradient(180deg,rgba(14,12,10,.55) 0%,rgba(14,12,10,0) 22%,rgba(14,12,10,0) 40%,rgba(14,12,10,.72) 62%,rgba(14,12,10,.94) 100%)}}
.logo{{position:absolute;left:14mm;top:12mm;background:#F4F2EF;border-radius:2mm;padding:2.2mm 3.4mm}} .logo img{{width:30mm;display:block}}
.top{{position:absolute;right:14mm;top:15mm;font-size:6.6pt;letter-spacing:.34em;text-transform:uppercase;color:#F4F2EF}}
.txt{{position:absolute;left:14mm;right:14mm;top:142mm}}
.num{{font-family:'Cormorant Garamond',serif;font-size:88pt;line-height:.8;color:transparent;-webkit-text-stroke:.35mm #F4F2EF}}
.k{{margin-top:10mm;font-size:6.8pt;letter-spacing:.34em;text-transform:uppercase;color:#CFC7BF}}
h1{{font-family:'Cormorant Garamond',serif;font-weight:400;font-size:40pt;line-height:1;color:#F4F2EF;margin-top:2mm}} h1 em{{color:#C9B8A6}}
.lead{{margin-top:5mm;width:118mm;font-size:8.6pt;line-height:1.6;font-weight:300;color:#E7E1DA}}
.q{{margin-top:3mm;font-family:'Cormorant Garamond',serif;font-style:italic;font-size:14pt;color:#C9B8A6}}
.items{{position:absolute;left:14mm;right:14mm;top:236mm;display:grid;grid-template-columns:repeat(3,1fr);gap:7mm;border-top:.25mm solid rgba(244,242,239,.35);padding-top:5mm}}
.items .n{{font-size:6.4pt;letter-spacing:.2em;color:#C9B8A6}}
.items h4{{font-family:'Cormorant Garamond',serif;font-weight:500;font-size:13pt;color:#F4F2EF;margin:1.4mm 0 1.4mm}}
.items p{{font-size:6.8pt;line-height:1.5;color:#CFC7BF;font-weight:300}}
.foot{{border-top:none;color:#B9AFA5;z-index:2}} .foot b{{color:#F4F2EF}}
.note{{color:#8F857B;z-index:2;bottom:4.2mm}}
</style>
<div class="bg"></div><div class="sh"></div>
<div class="logo"><img src="{b64('logo_calvin_home.png','image/png')}" alt="CALVIN HOME"></div>
<div class="top">Nos domaines d’activité</div>
<div class="txt"><div class="num">07</div><div class="k">Garnissage · Tapisserie · Réfection</div>
<h1>Garnissage <em>et tapisserie</em></h1>
<p class="lead">Nos tapissiers habillent et redonnent vie à vos meubles{F}: canapés, fauteuils, têtes de lit et banquettes, garnis à la main avec des tissus choisis.</p>
<p class="q">Le confort, cousu main.</p></div>
<div class="items">{it}</div>'''
open(ROOT/'page22_garnissage_tapisserie.html','w').write(page('Page 22 · Garnissage et tapisserie',body,'22'))
