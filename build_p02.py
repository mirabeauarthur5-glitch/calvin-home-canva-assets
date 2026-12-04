import pathlib,base64
A=pathlib.Path('assets')
def b64(n,mime='image/jpeg'): return f"data:{mime};base64,"+base64.b64encode((A/n).read_bytes()).decode()
fonts=pathlib.Path('fonts/fonts.css').read_text()
N=' '  # espace fine insécable (typographie française)
html=f'''<!DOCTYPE html><html lang="fr"><head><meta charset="utf-8"><title>CALVIN HOME — Page 2 · Qui sommes-nous ?</title>
<style>{fonts}
@page{{size:A4;margin:0}}
*{{box-sizing:border-box;margin:0;padding:0}}
html,body{{background:#d9cfbf}}
:root{{--bg:#EFE5D3;--cream:#F6EEE0;--wood:#6B4A2E;--anth:#2E2B28;--bronze:#A27B4C;--line:#C9B59A;--muted:#6f6254}}
.page{{width:210mm;height:297mm;margin:0 auto;background:var(--bg);position:relative;overflow:hidden;font-family:'Jost',sans-serif;color:var(--anth)}}
/* visuel principal à droite, coupé en biseau (motif toit) */
.main{{position:absolute;top:0;right:0;width:112mm;height:150mm}}
.main img{{width:100%;height:100%;object-fit:cover;object-position:40% 50%;display:block;
 clip-path:polygon(22% 0,100% 0,100% 100%,0 100%,0 14%)}}
.main .cap{{position:absolute;right:14mm;bottom:3mm;font-size:5.4pt;letter-spacing:.16em;color:var(--cream);background:rgba(46,43,40,.55);padding:1mm 2mm}}
.inset{{position:absolute;top:104mm;left:74mm;width:44mm;height:56mm;border:1.6mm solid var(--bg);background:var(--bg)}}
.inset img{{width:100%;height:100%;object-fit:cover;object-position:50% 40%;display:block}}
.vbar{{position:absolute;top:0;left:14mm;width:1.2mm;height:22mm;background:var(--bronze)}}
.head{{position:absolute;top:34mm;left:14mm;width:62mm}}
.tag{{display:inline-block;font-size:6.6pt;letter-spacing:.28em;font-weight:500;color:var(--cream);background:var(--wood);padding:1.1mm 2.6mm}}
h1{{margin-top:6mm;font-family:'Cormorant Garamond',serif;font-weight:500;font-size:31pt;line-height:1.04;color:var(--anth);white-space:nowrap}}
h1 em{{font-style:italic;color:var(--wood);font-weight:400}}
.slogan{{margin-top:5mm;padding-left:3mm;border-left:.5mm solid var(--bronze);font-family:'Cormorant Garamond',serif;font-style:italic;font-size:13pt;color:var(--wood)}}
.lead{{margin-top:7mm;font-size:8.6pt;line-height:1.6;font-weight:400;color:var(--anth);width:56mm}}
/* texte */
.cols{{position:absolute;top:176mm;left:14mm;right:14mm;display:grid;grid-template-columns:1fr 1fr;gap:10mm}}
.cols h3{{font-size:6.8pt;letter-spacing:.28em;font-weight:500;color:var(--bronze);margin-bottom:2.4mm}}
.cols p{{font-size:8.4pt;line-height:1.6;font-weight:300;color:var(--anth)}}
/* processus */
.steps{{position:absolute;top:211mm;left:14mm;right:14mm;display:flex;align-items:center;gap:3mm}}
.steps .lbl{{font-family:'Cormorant Garamond',serif;font-style:italic;font-size:11pt;color:var(--wood);white-space:nowrap;margin-right:2mm}}
.steps span{{font-size:6.6pt;letter-spacing:.2em;font-weight:500;text-transform:uppercase;white-space:nowrap}}
.steps i{{flex:1;min-width:4mm;height:.3mm;background:var(--line)}}
/* piliers */
.pillars{{position:absolute;top:226mm;left:14mm;right:14mm;display:grid;grid-template-columns:repeat(3,1fr);gap:5mm}}
.pil{{background:var(--cream);padding:9mm 5mm 7mm;min-height:46mm;position:relative;clip-path:polygon(0 0,100% 0,100% 86%,88% 100%,0 100%)}}
.pil .no{{position:absolute;top:0;left:0;font-size:7pt;font-weight:500;letter-spacing:.06em;color:var(--cream);background:var(--wood);padding:1.2mm 2mm}}
.pil h4{{font-family:'Cormorant Garamond',serif;font-weight:500;font-size:14.5pt;color:var(--anth);line-height:1.1}}
.pil .r{{width:9mm;height:.4mm;background:var(--bronze);margin:2.6mm 0}}
.pil p{{font-size:7.8pt;line-height:1.55;font-weight:300}}
.foot{{position:absolute;left:14mm;right:14mm;bottom:10mm;display:flex;justify-content:space-between;align-items:center;border-top:.3mm solid var(--line);padding-top:2.4mm;
 font-size:6.2pt;letter-spacing:.2em;color:var(--muted)}}
.foot b{{font-weight:500;color:var(--wood)}}
@media print{{html,body{{background:none}}}}
</style></head><body><section class="page">
<div class="vbar"></div>
<div class="main"><img src="{b64('p02_main.jpg')}" alt=""><span class="cap">VISUEL D’INSPIRATION — AMBIANCE &amp; AMÉNAGEMENT</span></div>
<div class="inset"><img src="{b64('p02_inset.jpg')}" alt=""></div>
<div class="head"><span class="tag">PROFIL D’ENTREPRISE</span>
<h1>Qui sommes-<br><em>nous{N}?</em></h1>
<div class="slogan">« Votre maison, notre passion. »</div>
<p class="lead">Concevoir, fabriquer, aménager et transformer des espaces résidentiels et professionnels, avec exigence et sur mesure.</p></div>
<div class="cols">
<div><h3>NOTRE ENTREPRISE</h3><p>CALVIN HOME réunit plusieurs savoir-faire sous une même signature : menuiserie bois et aluminium, mobilier, literie, garnissage et tapisserie, aménagement intérieur, charpente et sellerie nautique. Nous accompagnons particuliers, entreprises, hôtels, restaurants et administrations.</p></div>
<div><h3>NOTRE VISION</h3><p>Créer des espaces beaux, fonctionnels et durables, qui ressemblent à ceux qui les habitent. Nous valorisons le savoir-faire local, la qualité des matériaux et le soin du détail, pour des réalisations accessibles et pensées pour durer.</p></div>
</div>
<div class="steps"><div class="lbl">De la conception à la réalisation</div><span>Écoute</span><i></i><span>Conception</span><i></i><span>Fabrication</span><i></i><span>Réalisation</span></div>
<div class="pillars">
<div class="pil"><span class="no">01</span><h4>Écoute &amp; conseil</h4><div class="r"></div><p>Nous prenons le temps de comprendre vos besoins, vos usages et vos envies pour vous orienter vers les meilleures solutions.</p></div>
<div class="pil"><span class="no">02</span><h4>Qualité &amp; créativité</h4><div class="r"></div><p>Des matériaux choisis, des finitions soignées et un regard créatif pour des ouvrages esthétiques et durables.</p></div>
<div class="pil"><span class="no">03</span><h4>Sur mesure</h4><div class="r"></div><p>Dimensions, matériaux, couleurs, tissus et styles : chaque réalisation est adaptée à votre espace et à votre projet.</p></div>
</div>
<div class="foot"><span><b>CALVIN HOME</b> — VOTRE MAISON, NOTRE PASSION</span><span>02</span></div>
</section></body></html>'''
pathlib.Path('page02_qui_sommes_nous.html').write_text(html)
