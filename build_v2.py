import pathlib,base64
A=pathlib.Path('assets')
def b64(n,mime='image/jpeg'): return f"data:{mime};base64,"+base64.b64encode((A/n).read_bytes()).decode()
fonts=pathlib.Path('fonts/fonts.css').read_text()
metiers=["Menuiserie aluminium","Menuiserie bois","Mobilier & décoration","Literie",
 "Garnissage & tapisserie","Aménagement intérieur","Charpente & construction bois","Bâches & sellerie nautique"]
pos={1:'40% 50%',2:'50% 55%',3:'45% 60%',4:'50% 50%',5:'60% 50%',6:'40% 50%',7:'50% 45%',8:'40% 55%'}
frames="".join(f'''<figure class="m"><div class="ph"><img src="{b64(f'm{i+1:02d}.jpg')}" style="object-position:{pos[i+1]}" alt=""><span class="n">{i+1:02d}</span></div><figcaption>{t}</figcaption></figure>''' for i,t in enumerate(metiers))
# roof-chevron motif (echo of the logo's house) cutting into the photo
svg='''<svg class="chev" viewBox="0 0 210 46" preserveAspectRatio="none" xmlns="http://www.w3.org/2000/svg">
<polygon points="0,46 0,24 58,4 112,30 146,15 210,36 210,46" fill="#6B4A2E" fill-opacity=".55"/>
<polygon points="0,46 0,31 58,12 112,38 146,23 210,41 210,46" fill="#A27B4C" fill-opacity=".85"/>
<polygon points="0,46 0,35 58,17 112,42 146,28 210,44 210,70 0,70" fill="#EFE5D3"/>
</svg>'''
html=f'''<!DOCTYPE html><html lang="fr"><head><meta charset="utf-8"><title>CALVIN HOME — Page 1 · Couverture</title>
<style>{fonts}
@page{{size:A4;margin:0}}
*{{box-sizing:border-box;margin:0;padding:0}}
html,body{{background:#d9cfbf}}
:root{{--bg:#EFE5D3;--cream:#F6EEE0;--wood:#6B4A2E;--anth:#2E2B28;--bronze:#A27B4C;--line:#C9B59A}}
.page{{width:210mm;height:297mm;margin:0 auto;background:var(--bg);position:relative;overflow:hidden;font-family:'Jost',sans-serif;color:var(--anth)}}
.hero{{position:absolute;left:0;top:0;width:210mm;height:176mm}}
.hero img.ph{{width:100%;height:calc(100% - 4mm);object-fit:cover;object-position:50% 40%;display:block}}
.chev{{overflow:visible;position:absolute;left:0;bottom:-1.5mm;width:210mm;height:47mm}}
.logo-plate{{position:absolute;top:0;left:14mm;background:var(--bg);padding:7mm 6mm 5mm;border-radius:0 0 2mm 2mm}}
.logo-plate img{{width:58mm;display:block}}
.logo-plate .kick{{margin-top:2.6mm;font-size:5.6pt;letter-spacing:.3em;color:var(--wood);font-weight:500;text-align:center;margin-right:-.3em}}
.vbar{{position:absolute;top:0;right:14mm;width:1.2mm;height:26mm;background:var(--bronze)}}
.body{{position:absolute;left:14mm;right:14mm;top:178mm;bottom:10mm;display:flex;flex-direction:column}}
.head{{display:flex;justify-content:space-between;align-items:flex-end}}
.left{{width:70mm;padding-bottom:1mm}}
.tag{{display:inline-block;font-size:6.6pt;letter-spacing:.28em;font-weight:500;color:var(--cream);background:var(--wood);padding:1.1mm 2.6mm}}
.left .acc{{margin-top:3.4mm;font-family:'Cormorant Garamond',serif;font-style:italic;font-size:13pt;color:var(--wood);line-height:1.25}}
.left .sig{{margin-top:3mm;padding-left:3mm;border-left:.5mm solid var(--bronze);font-size:6.6pt;letter-spacing:.2em;text-transform:uppercase;line-height:1.8;color:var(--anth)}}
.right{{text-align:right}}
.t1{{font-family:'Cormorant Garamond',serif;font-weight:400;font-size:44pt;letter-spacing:.12em;line-height:.95;color:var(--anth);margin-right:-.12em}}
.t2{{font-family:'Jost',sans-serif;font-weight:500;font-size:33pt;letter-spacing:.34em;line-height:1.05;color:var(--bronze);margin-right:-.34em}}
.slogan{{margin-top:2.6mm;font-family:'Cormorant Garamond',serif;font-style:italic;font-size:15pt;color:var(--wood)}}
.band{{margin-top:auto;display:flex;align-items:center;gap:3mm;margin-bottom:3mm}}
.band b{{font-size:6.6pt;letter-spacing:.3em;font-weight:500;color:var(--wood);white-space:nowrap}}
.band i{{flex:1;height:.3mm;background:var(--line)}}
.band s{{width:6mm;height:1.2mm;background:var(--bronze);text-decoration:none}}
.grid{{display:grid;grid-template-columns:repeat(8,1fr);gap:0 2.6mm}}
.m .ph{{aspect-ratio:3/4;position:relative;overflow:hidden;background:#d8c7ab;clip-path:polygon(0 0,100% 0,100% 88%,82% 100%,0 100%)}}
.m img{{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}}
.m .n{{position:absolute;top:0;left:0;font-size:6.4pt;font-weight:500;letter-spacing:.06em;line-height:1;color:var(--cream);background:var(--wood);padding:1mm 1.4mm}}
figcaption{{margin-top:1.8mm;text-align:center;font-size:6.3pt;font-weight:500;color:var(--anth);line-height:1.25;min-height:2.5em}}
.foot{{margin-top:3mm;display:flex;align-items:center;justify-content:space-between;border-top:.3mm solid var(--line);padding-top:2.4mm}}
.contact{{display:flex;gap:3mm;font-size:5.9pt;letter-spacing:.12em;text-transform:uppercase;color:#9a8670}}
.contact span{{border:.3mm dashed var(--line);padding:.8mm 2mm}}
.note{{font-size:5pt;letter-spacing:.06em;color:#9a8670}}
@media print{{html,body{{background:none}}}}
</style></head><body><section class="page">
<div class="hero"><img class="ph" src="{b64('hero.jpg')}" alt="">{svg}
<div class="logo-plate"><img src="{b64('logo_calvin_home.png','image/png')}" alt="CALVIN HOME"><div class="kick">CONSTRUCTION · ARCHITECTURE · AMÉNAGEMENT</div></div>
<div class="vbar"></div></div>
<div class="body">
<div class="head">
<div class="left"><span class="tag">PLAQUETTE D’ENTREPRISE</span>
<div class="acc">Des espaces pensés<br>pour mieux vivre.</div>
<div class="sig">Concevoir · Fabriquer<br>Aménager · Transformer</div></div>
<div class="right"><div class="t1">CALVIN</div><div class="t2">HOME</div><div class="slogan">« Votre maison, notre passion. »</div></div>
</div>
<div class="band"><s></s><b>NOS MÉTIERS</b><i></i></div>
<div class="grid">{frames}</div>
<div class="foot"><div class="contact"><span>Adresse</span><span>Téléphone / WhatsApp</span><span>E-mail</span><span>Site web</span><span>Réseaux sociaux</span></div>
<div class="note">Photographies d’ambiance non contractuelles</div></div>
</div></section></body></html>'''
pathlib.Path('page01_couverture.html').write_text(html)
