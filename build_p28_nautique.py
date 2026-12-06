from common import *
# Page 28 · ouverture Sellerie nautique — couleurs client : bleu ciel, bleu nuit, blanc (06/12/2026)
N='#0E2240'; S='#8FCBEA'; W='#FFFFFF'
L=[("Réparation de sièges","Réparation et regarnissage de sièges, chaises et banquettes."),
("Rideaux","Fabrication de rideaux sur mesure, adaptés à chaque espace."),
("Bâches de protection","Bâches taillées et cousues sur mesure, solides et durables."),
("Lits superposés","Fabrication de lits superposés, couchettes et matelas assortis.")]
it="".join(f'<div class="it"><span class="n">{i+1:02d}</span><h4>{t}</h4><p>{d}</p></div>' for i,(t,d) in enumerate(L))
body=f'''<style>
.page{{background:{N};color:{W}}}
.ph{{position:absolute;left:0;right:0;top:0;height:150mm;background:url({b64('r08_bateau.jpg')}) 50% 30%/cover}}
.wave{{position:absolute;left:0;top:128mm;width:210mm;height:30mm}}
.logo{{position:absolute;left:14mm;top:12mm;background:{W};border-radius:2mm;padding:2.2mm 3.4mm}} .logo img{{width:30mm;display:block}}
.top{{position:absolute;right:14mm;top:15mm;font-size:6.6pt;letter-spacing:.34em;text-transform:uppercase;color:{N};background:rgba(255,255,255,.85);padding:1.2mm 2.6mm;border-radius:1mm}}
.txt{{position:absolute;left:14mm;right:14mm;top:160mm}}
.num{{font-family:'Cormorant Garamond',serif;font-size:76pt;line-height:.8;color:transparent;-webkit-text-stroke:.35mm {S}}}
.k{{margin-top:8mm;font-size:6.8pt;letter-spacing:.34em;text-transform:uppercase;color:{S}}}
h1{{font-family:'Cormorant Garamond',serif;font-weight:400;font-size:38pt;line-height:1;color:{W};margin-top:2mm}} h1 em{{color:{S}}}
.lead{{margin-top:4mm;width:125mm;font-size:8.4pt;line-height:1.6;font-weight:300;color:#D6E3EE}}
.q{{margin-top:2.6mm;font-family:'Cormorant Garamond',serif;font-style:italic;font-size:13pt;color:{S}}}
.items{{position:absolute;left:14mm;right:14mm;top:238mm;display:grid;grid-template-columns:repeat(4,1fr);gap:5mm;border-top:.25mm solid rgba(143,203,234,.45);padding-top:4.4mm}}
.items .n{{display:inline-block;font-size:6.2pt;letter-spacing:.14em;color:{N};background:{S};padding:.7mm 1.6mm}}
.items h4{{font-family:'Cormorant Garamond',serif;font-weight:500;font-size:12pt;color:{W};margin:1.8mm 0 1.2mm;line-height:1.1}}
.items p{{font-size:6.6pt;line-height:1.5;color:#BFD0DE;font-weight:300}}
.foot{{border-top:none;color:#9FB3C6;z-index:2}} .foot b{{color:{W}}}
.note{{color:#6F86A0;z-index:2;bottom:4.2mm}}
</style>
<div class="ph"></div>
<svg class="wave" viewBox="0 0 210 30" preserveAspectRatio="none"><path d="M0,14 C30,4 55,4 85,13 C115,22 140,22 170,12 C185,7 198,6 210,8 L210,30 L0,30 Z" fill="{S}" fill-opacity=".9"/><path d="M0,19 C30,9 55,9 85,18 C115,27 140,27 170,17 C185,12 198,11 210,13 L210,30 L0,30 Z" fill="{W}"/><path d="M0,22 C30,12 55,12 85,21 C115,30 140,30 170,20 C185,15 198,14 210,16 L210,30 L0,30 Z" fill="{N}"/></svg>
<div class="logo"><img src="{b64('logo_calvin_home.png','image/png')}" alt="CALVIN HOME"></div>
<div class="top">Nos domaines d’activité</div>
<div class="txt"><div class="num">08</div><div class="k">Réparation · Fabrication</div>
<h1>Sellerie <em>nautique</em></h1>
<p class="lead">Réparation et fabrication sur mesure{F}: nous remettons en état vos sièges et vos chaises, et nous fabriquons rideaux, bâches de protection et lits superposés, avec des matériaux résistants.</p>
<p class="q">Réparer, fabriquer, protéger.</p></div>
<div class="items">{it}</div>'''
open(ROOT/'page28_sellerie_nautique.html','w').write(page('Page 28 · Sellerie nautique',body,'28'))
