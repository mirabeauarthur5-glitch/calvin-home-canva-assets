import pathlib,base64
A=pathlib.Path('assets')
def b64(n,mime='image/jpeg'): return f"data:{mime};base64,"+base64.b64encode((A/n).read_bytes()).decode()
fonts=pathlib.Path('fonts/fonts.css').read_text()
items=[("Travaux de construction","Réalisation de bâtiments résidentiels et professionnels, conduite avec méthode et suivi rigoureux."),
("Rénovation et réhabilitation","Remise en état, modernisation et valorisation de bâtiments existants."),
("Travaux de bâtiment et finitions","Finitions intérieures et extérieures soignées, pour des ouvrages durables et esthétiques.")]
it="".join(f'<div class="it"><span class="no">{i+1:02d}</span><h4>{t}</h4><div class="r"></div><p>{d}</p></div>' for i,(t,d) in enumerate(items))
html=f'''<!DOCTYPE html><html lang="fr"><head><meta charset="utf-8"><title>CALVIN HOME — Page 5 · Construction et travaux de bâtiment</title>
<style>{fonts}
@page{{size:A4;margin:0}}
*{{box-sizing:border-box;margin:0;padding:0}}
html,body{{background:#d9cfbf}}
:root{{--bg:#EFE5D3;--cream:#F6EEE0;--wood:#6B4A2E;--anth:#2E2B28;--bronze:#A27B4C;--line:#C9B59A;--muted:#6f6254}}
.page{{width:210mm;height:297mm;margin:0 auto;background:var(--bg);position:relative;overflow:hidden;font-family:'Jost',sans-serif;color:var(--anth)}}
.photo{{position:absolute;left:0;top:0;width:132mm;height:229mm}}
.photo img{{width:100%;height:100%;object-fit:cover;object-position:62% 50%;display:block;clip-path:polygon(0 0,100% 0,100% 82%,72% 100%,0 100%)}}
.photo .cap{{position:absolute;left:14mm;bottom:5mm;font-size:5.2pt;letter-spacing:.16em;color:var(--cream);background:rgba(46,43,40,.55);padding:1mm 2mm}}
.accent{{position:absolute;left:132mm;top:150mm;width:6mm;height:56mm;background:var(--bronze);clip-path:polygon(0 0,100% 0,100% 100%,0 70%)}}
.vbar{{position:absolute;top:0;right:14mm;width:1.2mm;height:22mm;background:var(--bronze)}}
.col{{position:absolute;left:142mm;right:14mm;top:34mm}}
.big{{font-family:'Cormorant Garamond',serif;font-variant-numeric:lining-nums;font-size:64pt;line-height:.8;color:var(--bronze);font-weight:400}}
.tag{{display:inline-block;margin-top:6mm;font-size:6.2pt;letter-spacing:.26em;font-weight:500;color:var(--cream);background:var(--wood);padding:1.1mm 2.4mm}}
h1{{margin-top:5mm;font-family:'Cormorant Garamond',serif;font-weight:500;font-size:23pt;line-height:1.08;color:var(--anth)}}
h1 em{{color:var(--wood)}}
.rule{{width:12mm;height:.5mm;background:var(--bronze);margin:5mm 0}}
.lead{{font-size:8pt;line-height:1.6;font-weight:300}}
.quote{{margin-top:7mm;font-family:'Cormorant Garamond',serif;font-style:italic;font-size:13pt;line-height:1.3;color:var(--wood)}}
.band{{position:absolute;left:0;right:0;bottom:0;height:68mm;background:var(--wood)}}
.items{{position:absolute;left:14mm;right:14mm;top:241mm;display:grid;grid-template-columns:repeat(3,1fr)}}
.it{{padding:0 6mm;border-left:.3mm solid rgba(246,238,224,.25)}}
.it:first-child{{padding-left:0;border-left:none}}
.no{{font-size:6.6pt;font-weight:500;letter-spacing:.08em;color:#2E2B28;background:var(--bronze);padding:1mm 1.8mm}}
.it h4{{margin-top:3.4mm;font-family:'Cormorant Garamond',serif;font-weight:500;font-size:13pt;line-height:1.12;color:var(--cream)}}
.it .r{{width:9mm;height:.4mm;background:var(--bronze);margin:2.2mm 0}}
.it p{{font-size:7.2pt;line-height:1.5;font-weight:300;color:#E6D8C2}}
.foot{{position:absolute;left:14mm;right:14mm;bottom:10mm;display:flex;justify-content:space-between;align-items:center;border-top:.3mm solid rgba(246,238,224,.25);padding-top:2.4mm;font-size:6pt;letter-spacing:.2em;color:#E6D8C2}}
.foot b{{font-weight:500;color:var(--cream)}}
@media print{{html,body{{background:none}}}}
</style></head><body><section class="page">
<div class="photo"><img src="{b64('r02_facade.jpg')}" alt=""><span class="cap">VISUEL D’INSPIRATION</span></div>
<div class="vbar"></div>
<div class="col"><div class="big">02</div><span class="tag">NOS DOMAINES D’ACTIVITÉ</span>
<h1>Construction <em>et travaux de bâtiment</em></h1><div class="rule"></div>
<p class="lead">De la construction aux finitions, CALVIN HOME réalise vos projets de bâtiment et de rénovation avec rigueur, en accompagnant chaque étape du chantier.</p>
<p class="quote">Bâtir avec solidité, réaliser avec exigence.</p></div>
<div class="band"></div><div class="items">{it}</div>
<div class="foot"><span><b>CALVIN HOME</b> — MENUISERIE · CONSTRUCTION · AMÉNAGEMENT · MOBILIER · DÉCORATION</span><span>05</span></div>
</section></body></html>'''
pathlib.Path('page05_construction.html').write_text(html)
