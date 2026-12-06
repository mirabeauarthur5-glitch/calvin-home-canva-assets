import pathlib,base64
def b64(n,m='image/jpeg'): return f'data:{m};base64,'+base64.b64encode(pathlib.Path('assets/'+n).read_bytes()).decode()
fonts=pathlib.Path('fonts/fonts.css').read_text()
S=[("Présentation générale de l’entreprise",["Historique et évolution de CALVIN HOME","Vision, mission et objectifs","Valeurs et engagements professionnels"]),
("Construction et travaux de bâtiment",["Travaux de construction","Rénovation et réhabilitation","Travaux de bâtiment et finitions"]),
("Menuiserie aluminium",["Fabrication et installation de portes et fenêtres","Baies vitrées et ouvertures coulissantes","Menuiseries aluminium à la française","Ouvrages et structures en aluminium"]),
("Menuiserie bois",["Fabrication et pose de portes et fenêtres","Fabrication de cuisines et placards","Dressings et meubles de rangement","Conception et réalisation d’ouvrages sur mesure"]),
("Charpente et couverture",["Conception et réalisation de charpentes","Travaux de toiture et couverture","Construction de paillotes et structures en bois"]),
("Ébénisterie et fabrication de mobilier",["Conception et fabrication de meubles","Mobilier résidentiel et professionnel","Tables, bureaux, commodes et bibliothèques","Restauration et finition de mobilier"]),
("Garnissage et tapisserie",["Fabrication et réfection de fauteuils et canapés","Garnissage de lits et têtes de lit","Réfection de chaises et banquettes","Confection de coussins, housses et rideaux","Rénovation de mobilier rembourré"]),
("Sellerie nautique",["Coussins et sellerie de bateau","Bâches et tauds de soleil","Housses de protection sur mesure","Réfection de sièges et banquettes nautiques"]),
("Aménagement et décoration intérieure",["Aménagement d’espaces résidentiels et professionnels","Aménagement de bureaux et locaux commerciaux","Décoration et personnalisation des espaces","Optimisation et valorisation des espaces intérieurs"]),
("Nos réalisations et références",["Projets résidentiels","Projets commerciaux et professionnels","Réalisations sur mesure","Présentation de nos principaux ouvrages"]),
("Nos engagements et nos coordonnées",["Qualité des prestations","Respect des engagements et des délais","Accompagnement et satisfaction client","Coordonnées et implantations de l’entreprise"])]
IMG=['s01.jpg','s02.jpg','s03.jpg','s04.jpg','s05.jpg','s06.jpg','s07.jpg','s_nautique.jpg','s08.jpg','s09.jpg','s10.jpg']
POS={1:'50% 50%',2:'45% 55%',3:'50% 50%',4:'50% 50%',5:'50% 50%',6:'50% 50%',7:'50% 50%',8:'38% 50%',9:'50% 50%',10:'40% 55%',11:'50% 50%'}
def th(i):
    return f'<div class="th"><img src="{b64(IMG[i-1])}" style="object-position:{POS[i]}" alt=""><span class="n">{i:02d}</span></div>'
items="".join(f'<div class="it">{th(i+1)}<div><h3>{t}</h3><ul>'+"".join(f"<li>{x}</li>" for x in sub)+'</ul></div></div>' for i,(t,sub) in enumerate(S))
svg='''<svg class="chev" viewBox="0 0 210 30" preserveAspectRatio="none"><polygon points="0,0 210,0 210,14 146,4 112,20 58,2 0,18" fill="#262320"/><polyline points="0,22 58,6 112,24 146,8 210,18" fill="none" stroke="#A27B4C" stroke-width=".5"/></svg>'''
html=f'''<!DOCTYPE html><html lang="fr"><head><meta charset="utf-8"><title>CALVIN HOME — Page 3 · Sommaire</title>
<style>{fonts}
@page{{size:A4;margin:0}}
*{{box-sizing:border-box;margin:0;padding:0}}
html,body{{background:#d9cfbf}}
:root{{--bg:#EFE5D3;--cream:#F6EEE0;--wood:#6B4A2E;--anth:#2E2B28;--bronze:#A27B4C;--line:#C9B59A;--muted:#6f6254}}
.page{{width:210mm;height:297mm;margin:0 auto;background:var(--bg);position:relative;overflow:hidden;font-family:'Jost',sans-serif;color:var(--anth)}}
.chev{{position:absolute;top:0;left:0;width:210mm;height:30mm}}
.vbar{{position:absolute;top:0;right:14mm;width:1.2mm;height:22mm;background:var(--bronze)}}
.head{{position:absolute;top:30mm;left:14mm;right:14mm;display:flex;justify-content:space-between;align-items:flex-end}}
.tag{{display:inline-block;font-size:6.6pt;letter-spacing:.28em;font-weight:500;color:var(--cream);background:var(--wood);padding:1.1mm 2.6mm}}
h1{{margin-top:5mm;font-family:'Cormorant Garamond',serif;font-weight:500;font-size:40pt;line-height:1;color:var(--anth)}}
.sub{{text-align:right;font-family:'Cormorant Garamond',serif;font-style:italic;font-size:12.5pt;color:var(--wood);line-height:1.35}}
.grid{{position:absolute;top:64mm;left:14mm;right:14mm;display:grid;grid-template-columns:1fr 1fr;column-gap:9mm}}
.it{{display:grid;grid-template-columns:25mm 1fr;column-gap:4.5mm;padding:2.8mm 0 2.8mm;border-top:.3mm solid var(--line);min-height:34.5mm}}
.th{{position:relative;width:25mm;height:28mm;overflow:hidden;background:#d8c7ab;clip-path:polygon(0 0,100% 0,100% 86%,80% 100%,0 100%)}}
.th img{{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}}
.th.logo{{background:#262320}}
.th.logo img{{object-fit:contain;inset:auto;left:2.5mm;top:9mm;width:20mm;height:auto}}
.th .n{{position:absolute;top:0;left:0;font-size:6.4pt;font-weight:500;letter-spacing:.06em;color:var(--cream);background:var(--wood);padding:.9mm 1.6mm;font-variant-numeric:lining-nums}}
.no{{font-family:"Cormorant Garamond",serif;font-variant-numeric:lining-nums;font-size:22pt;line-height:.9;color:var(--bronze)}}
h3{{font-size:6.9pt;letter-spacing:.14em;text-transform:uppercase;font-weight:500;color:var(--anth);line-height:1.35;margin-bottom:2mm}}
ul{{list-style:none}}
li{{font-size:7pt;font-weight:300;line-height:1.45;color:var(--anth);padding-left:3mm;position:relative}}
li:before{{content:"";position:absolute;left:0;top:.6em;width:1.4mm;height:.45mm;background:var(--bronze)}}
.foot{{position:absolute;left:14mm;right:14mm;bottom:10mm;display:flex;justify-content:space-between;align-items:center;border-top:.3mm solid var(--line);padding-top:2.4mm;font-size:6.2pt;letter-spacing:.2em;color:var(--muted)}}
.foot b{{font-weight:500;color:var(--wood)}}
@media print{{html,body{{background:none}}}}
</style></head><body><section class="page">{svg}<div class="vbar"></div>
<div class="head"><div><span class="tag">PRÉSENTATION GÉNÉRALE</span><h1>Sommaire</h1></div>
<div class="sub">L’entreprise et ses domaines d’activité</div></div>
<div class="grid">{items}</div>
<div class="foot"><span><b>CALVIN HOME</b> — MENUISERIE · CONSTRUCTION · AMÉNAGEMENT · MOBILIER · DÉCORATION</span><span>03</span></div>
</section></body></html>'''
pathlib.Path('page03_sommaire.html').write_text(html)
