import pathlib,base64
A=pathlib.Path('assets')
def b64(n,mime='image/jpeg'): return f"data:{mime};base64,"+base64.b64encode((A/n).read_bytes()).decode()
fonts=pathlib.Path('fonts/fonts.css').read_text()
f=' '  # espace fine insécable
dom=["La construction et les travaux de bâtiment","La menuiserie aluminium","La menuiserie bois","La charpente et la couverture","L’ébénisterie et la fabrication de mobilier","Le garnissage et la tapisserie","La sellerie nautique","L’aménagement et la décoration intérieure"]
dom_html="".join(f"<li>{d}{f};</li>" if i<len(dom)-1 else f"<li>{d}.</li>" for i,d in enumerate(dom))
vals=[("Qualité","apporter un soin particulier à chaque réalisation."),("Professionnalisme","travailler avec rigueur, méthode et responsabilité."),("Innovation","proposer des solutions modernes et adaptées aux nouvelles tendances."),("Engagement","respecter nos engagements envers nos clients et partenaires."),("Satisfaction client","placer les attentes du client au centre de nos préoccupations.")]
vals_html="".join(f'<div class="v"><span class="vn">{i+1:02d}</span><h5>{n}</h5><p>{d[0].upper()+d[1:]}</p></div>' for i,(n,d) in enumerate(vals))
svg='''<svg class="chev" viewBox="0 0 210 34" preserveAspectRatio="none"><polygon points="0,34 0,16 58,2 112,22 146,10 210,26 210,34" fill="#6B4A2E" fill-opacity=".5"/><polygon points="0,34 0,22 58,8 112,28 146,16 210,30 210,34" fill="#A27B4C" fill-opacity=".85"/><polygon points="0,26 58,12 112,31 146,20 210,33 210,60 0,60" fill="#EFE5D3"/></svg>'''
html=f'''<!DOCTYPE html><html lang="fr"><head><meta charset="utf-8"><title>CALVIN HOME — Page 2 · Présentation générale</title>
<style>{fonts}
@page{{size:A4;margin:0}}
*{{box-sizing:border-box;margin:0;padding:0}}
html,body{{background:#d9cfbf}}
:root{{--bg:#EFE5D3;--cream:#F6EEE0;--wood:#6B4A2E;--anth:#2E2B28;--bronze:#A27B4C;--line:#C9B59A;--muted:#6f6254}}
.page{{width:210mm;height:297mm;margin:0 auto;background:var(--bg);position:relative;overflow:hidden;font-family:'Jost',sans-serif;color:var(--anth)}}
.hero{{position:absolute;top:0;left:0;width:210mm;height:95mm}}
.hero img{{width:100%;height:calc(100% - 3mm);object-fit:cover;object-position:50% 58%;display:block}}
.chev{{overflow:visible;position:absolute;left:0;bottom:0;width:210mm;height:34mm}}
.vbar{{position:absolute;top:0;right:14mm;width:1.2mm;height:22mm;background:var(--bronze)}}
.head{{position:absolute;top:95mm;left:14mm;right:14mm;display:flex;justify-content:space-between;align-items:flex-end}}
.tag{{display:inline-block;font-size:6.4pt;letter-spacing:.28em;font-weight:500;color:var(--cream);background:var(--wood);padding:1.1mm 2.6mm}}
h1{{margin-top:3.6mm;font-family:'Cormorant Garamond',serif;font-weight:500;font-size:30pt;line-height:1;color:var(--anth)}}
h1 em{{color:var(--wood)}}
.year{{text-align:right;border-right:.5mm solid var(--bronze);padding-right:3mm}}
.year b{{display:block;font-family:'Cormorant Garamond',serif;font-variant-numeric:lining-nums;font-weight:500;font-size:26pt;line-height:.9;color:var(--bronze)}}
.year span{{font-size:6pt;letter-spacing:.24em;color:var(--muted)}}
h3{{font-size:6.4pt;letter-spacing:.26em;font-weight:500;color:var(--bronze);margin-bottom:2mm;text-transform:uppercase}}
p,li{{font-size:7.5pt;line-height:1.5;font-weight:300}}
.body{{position:absolute;top:120mm;left:14mm;right:14mm;bottom:43mm;display:flex;flex-direction:column;justify-content:space-between}}
.rowA{{display:grid;grid-template-columns:1.12fr 1fr;gap:9mm}}
.intro p+p{{margin-top:1.8mm}}
.intro p:first-child{{font-weight:400}}
.dom{{background:var(--cream);padding:4mm 4.6mm 4.4mm;clip-path:polygon(0 0,100% 0,100% 88%,92% 100%,0 100%)}}
.dom ul{{list-style:none;margin-bottom:2mm}}
.dom li{{padding-left:4mm;position:relative;line-height:1.3}}
.dom li:before{{content:"—";position:absolute;left:0;top:0;color:var(--bronze);font-weight:500;font-size:6pt;line-height:inherit}}
.rowB{{display:grid;grid-template-columns:repeat(3,1fr);gap:6mm;border-top:.3mm solid var(--line);padding-top:4mm}}
.rowB h4{{font-family:'Cormorant Garamond',serif;font-weight:500;font-size:14pt;color:var(--anth);margin-bottom:1.6mm}}
.rowC{{}}
.vals{{display:grid;grid-template-columns:repeat(5,1fr);gap:3.4mm}}
.v{{border-top:.5mm solid var(--wood);padding-top:1.8mm}}
.vn{{font-size:6pt;font-weight:500;letter-spacing:.1em;color:var(--bronze)}}
.v h5{{font-family:'Cormorant Garamond',serif;font-weight:600;font-size:11pt;line-height:1.1;margin:1mm 0 1.2mm;color:var(--anth)}}
.v p{{font-size:6.9pt;line-height:1.45}}
.close{{position:absolute;left:0;right:0;bottom:0;height:38mm;background:#262320;text-align:center;padding:6.5mm 16mm 0}}
.close:before{{content:"";position:absolute;top:0;left:50%;width:16mm;height:.7mm;margin-left:-8mm;background:var(--bronze)}}
.close p{{font-family:'Cormorant Garamond',serif;font-style:italic;font-size:12pt;line-height:1.3;color:#FFFFFF;font-weight:400}}
.close .s{{margin-top:2.4mm;font-family:'Jost',sans-serif;font-style:normal;font-size:7pt;letter-spacing:.34em;color:#FFFFFF;font-weight:500}}
.foot{{position:absolute;left:14mm;right:14mm;bottom:5mm;display:flex;justify-content:space-between;align-items:center;border-top:.3mm solid rgba(255,255,255,.22);padding-top:2.2mm;font-size:5.8pt;letter-spacing:.2em;color:rgba(255,255,255,.62)}}
.foot b{{font-weight:500;color:#FFFFFF}}
@media print{{html,body{{background:none}}}}
</style></head><body><section class="page">
<div class="hero"><img src="{b64('p02_canape_vert.jpg')}" alt="">{svg}<div class="vbar"></div></div>
<div class="head"><div><span class="tag">PRÉSENTATION GÉNÉRALE DE CALVIN HOME</span><h1>Qui sommes-<em>nous{f}?</em></h1></div>
<div class="year"><b>2018</b><span>ANNÉE DE CRÉATION</span></div></div>
<div class="body"><div class="rowA">
<div class="intro">
<p>CALVIN HOME est une entreprise congolaise spécialisée dans la conception, la fabrication, la réalisation et l’aménagement d’espaces résidentiels et professionnels.</p>
<p>Créée en 2018, notre entreprise s’est progressivement développée autour d’une ambition{f}: proposer des solutions complètes et personnalisées dans les domaines de la construction, de la menuiserie, de l’ameublement et de la décoration intérieure.</p>
<p>Grâce à notre savoir-faire technique, à notre équipe qualifiée et à notre expérience dans la transformation du bois, de l’aluminium et des matériaux d’ameublement, nous accompagnons nos clients dans la concrétisation de leurs projets, de la conception à la réalisation finale.</p>
</div>
<div class="dom"><h3>Nos domaines d’expertise</h3><p style="margin-bottom:1.4mm">CALVIN HOME intervient dans plusieurs secteurs complémentaires{f}:</p><ul>{dom_html}</ul>
<p>Cette diversité de compétences nous permet d’apporter des réponses adaptées aux besoins des particuliers, des entreprises, des administrations et des professionnels du secteur immobilier.</p></div>
</div>
<div class="rowB">
<div><h3>Notre vision</h3><p>Devenir une référence dans les domaines de la menuiserie, de l’ameublement, de la construction et de l’aménagement intérieur au Congo, en développant une entreprise reconnue pour la qualité de ses réalisations, son sérieux et son professionnalisme.</p></div>
<div><h3>Notre mission</h3><p>Concevoir et réaliser des ouvrages durables, fonctionnels et esthétiques, tout en proposant à chaque client des solutions adaptées à ses besoins, à ses exigences et à son budget.</p></div>
<div><h3>Nos engagements</h3><p>Chez CALVIN HOME, chaque projet représente un engagement envers la qualité et la satisfaction de nos clients. Nous privilégions l’écoute, le conseil, l’étude personnalisée et le suivi rigoureux des travaux afin de garantir des réalisations à la hauteur des attentes.</p></div>
</div>
<div class="rowC"><h3>Nos valeurs</h3><div class="vals">{vals_html}</div></div>
</div><div class="close"><p>CALVIN HOME, c’est la combinaison du savoir-faire, de la créativité<br>et de l’engagement au service de vos projets.</p><div class="s">VOTRE MAISON, NOTRE PASSION.</div><div class="foot"><span><b>CALVIN HOME</b> — MENUISERIE · CONSTRUCTION · AMÉNAGEMENT · MOBILIER · DÉCORATION</span><span>02</span></div></div>
</section></body></html>'''
pathlib.Path('page02_presentation.html').write_text(html)
