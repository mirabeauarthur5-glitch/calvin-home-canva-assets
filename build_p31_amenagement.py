from common import *
# Page 31 · ouverture Aménagement et décoration, pleine page — couleurs client : gris clair, bleu turquoise, blanc (09/12/2026)
T='#1AA6B0'; G='#E9EDEF'; D='#33414A'
L=[("Espaces résidentiels et professionnels","Maisons, appartements, bureaux et commerces aménagés sur mesure."),
("Bureaux et locaux commerciaux","Postes de travail, accueils et rangements pensés pour votre activité."),
("Décoration et personnalisation","Matières, couleurs et mobilier choisis pour donner du caractère."),
("Optimisation des espaces","Chaque mètre carré mis en valeur, à l’intérieur comme en terrasse.")]
it="".join(f'<div class="it"><span class="n">{i+1:02d}</span><h4>{t}</h4><p>{d}</p></div>' for i,(t,d) in enumerate(L))
body=f'''<style>
.page{{background:{G};color:{D}}}
.bg{{position:absolute;inset:0 0 auto 0;height:196mm;background:url({b64('r09_pergola.jpg')}) 50% 30%/cover}}
.sh{{position:absolute;inset:0;background:linear-gradient(180deg,rgba(233,237,239,0) 0%,rgba(233,237,239,0) 61%,{G} 66%,{G} 100%)}}
.logo{{position:absolute;left:14mm;top:12mm;background:#fff;border-radius:2mm;padding:2.2mm 3.4mm}} .logo img{{width:30mm;display:block}}
.top{{position:absolute;right:14mm;top:15mm;font-size:6.6pt;letter-spacing:.34em;text-transform:uppercase;color:#fff;background:{T};padding:1.2mm 2.6mm;border-radius:1mm}}
.txt{{position:absolute;left:14mm;right:14mm;top:194mm}}
.num{{font-family:'Cormorant Garamond',serif;position:absolute;right:0;top:-2mm;font-size:84pt;line-height:.8;color:transparent;-webkit-text-stroke:.4mm {T}}}
.k{{margin-top:0;font-size:6.8pt;letter-spacing:.34em;text-transform:uppercase;color:{T};font-weight:500}}
h1{{font-family:'Cormorant Garamond',serif;font-weight:500;font-size:38pt;line-height:1;color:{D};margin-top:2mm}} h1 em{{color:{T}}}
.lead{{margin-top:4.5mm;width:128mm;font-size:8.5pt;line-height:1.6;font-weight:300;color:#3E4C55}}
.q{{margin-top:2.6mm;font-family:'Cormorant Garamond',serif;font-style:italic;font-size:14pt;color:{T}}}
.items{{position:absolute;left:14mm;right:14mm;top:242mm;display:grid;grid-template-columns:repeat(4,1fr);gap:5mm;border-top:.3mm solid #C4D3D8;padding-top:4.4mm}}
.items .n{{display:inline-block;font-size:6.2pt;letter-spacing:.14em;color:#fff;background:{T};padding:.7mm 1.6mm}}
.items h4{{font-family:'Cormorant Garamond',serif;font-weight:500;font-size:11.5pt;color:{D};margin:1.8mm 0 1.2mm;line-height:1.1}}
.items p{{font-size:6.6pt;line-height:1.5;color:#55636B;font-weight:300}}
.foot{{border-top:none;color:#6E7C84;z-index:2}} .foot b{{color:{T}}}
.note{{color:#8C989F;z-index:2;bottom:4.2mm}}
</style>
<div class="bg"></div><div class="sh"></div>
<div class="logo"><img src="{b64('logo_calvin_home.png','image/png')}" alt="CALVIN HOME"></div>
<div class="top">Nos domaines d’activité</div>
<div class="txt"><div class="num">09</div><div class="k">Aménagement · Décoration · Agencement</div>
<h1>Aménagement <em>&amp; décoration</em></h1>
<p class="lead">Nous concevons et aménageons vos espaces, de l’intérieur à la terrasse{F}: agencement, mobilier et décoration réunis dans un projet cohérent, à votre image.</p>
<p class="q">Des espaces pensés pour vivre.</p></div>
<div class="items">{it}</div>'''
open(ROOT/'page31_amenagement_decoration.html','w').write(page('Page 31 · Aménagement et décoration',body,'31'))
