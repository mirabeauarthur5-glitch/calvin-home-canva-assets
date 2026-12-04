import pathlib,base64
A=pathlib.Path('assets')
def b64(n,mime='image/jpeg'): return f"data:{mime};base64,"+base64.b64encode((A/n).read_bytes()).decode()
fonts=pathlib.Path('fonts/fonts.css').read_text()
metiers=["Menuiserie aluminium","Menuiserie bois","Mobilier & décoration","Literie",
 "Garnissage & tapisserie","Aménagement intérieur","Charpente & construction bois","Bâches & sellerie nautique"]
pos={1:'40% 50%',2:'50% 55%',3:'45% 60%',4:'50% 50%',5:'60% 50%',6:'40% 50%',7:'50% 45%',8:'40% 55%'}
frames="".join(f'''<figure class="m"><div class="ph"><img src="{b64(f'm{i+1:02d}.jpg')}" style="object-position:{pos[i+1]}" alt=""><span class="n">{i+1:02d}</span></div><figcaption>{t}</figcaption></figure>''' for i,t in enumerate(metiers))
html=f'''<!DOCTYPE html><html lang="fr"><head><meta charset="utf-8"><title>CALVIN HOME — Page 1 · Couverture</title>
<style>{fonts}
@page{{size:A4;margin:0}}
*{{box-sizing:border-box;margin:0;padding:0}}
html,body{{background:#d9cfbf}}
:root{{--bg:#EFE5D3;--cream:#F6EEE0;--wood:#6B4A2E;--anth:#2E2B28;--bronze:#A27B4C;--line:#C9B59A}}
.page{{width:210mm;height:297mm;margin:0 auto;background:var(--bg);position:relative;overflow:hidden;
 padding:12mm 14mm 9mm;display:flex;flex-direction:column;font-family:'Jost',sans-serif;color:var(--anth)}}
.page:before{{content:"";position:absolute;inset:6mm;border:0.35mm solid var(--line);pointer-events:none}}
.top{{display:flex;flex-direction:column;align-items:center}}
.logo{{width:68mm;height:auto;display:block}}
.kick{{margin-top:3.6mm;font-size:7.6pt;letter-spacing:.42em;color:var(--wood);font-weight:500;margin-right:-.42em}}
.hero{{margin-top:5mm;flex:1 1 auto;min-height:0;position:relative}}
.hero img{{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;object-position:50% 46%;
 clip-path:polygon(0 0,100% 0,100% 84%,91% 100%,0 100%);border-radius:2.5mm 2.5mm 0 2.5mm}}
.hero:after{{content:"";position:absolute;right:-2.2mm;bottom:-2.2mm;width:22mm;height:22mm;
 border-right:.5mm solid var(--bronze);border-bottom:.5mm solid var(--bronze)}}
.title{{text-align:center;padding:6.5mm 0 5mm}}
h1{{font-family:'Cormorant Garamond',serif;font-weight:500;font-size:38pt;letter-spacing:.16em;line-height:1;color:var(--anth);margin-right:-.16em}}
.slogan{{font-family:'Cormorant Garamond',serif;font-style:italic;font-size:17pt;color:var(--wood);margin-top:2.4mm}}
.rule{{width:16mm;height:.4mm;background:var(--bronze);margin:3mm auto}}
.accroche{{font-size:10pt;font-weight:300;letter-spacing:.04em}}
.sig{{margin-top:2.2mm;font-size:7.8pt;letter-spacing:.3em;text-transform:uppercase;color:var(--bronze);font-weight:500;margin-right:-.3em}}
.band{{display:flex;align-items:center;gap:4mm;margin-bottom:3mm;font-family:'Cormorant Garamond',serif;font-style:italic;font-size:11.5pt;color:var(--wood)}}
.band:before,.band:after{{content:"";flex:1;height:.3mm;background:var(--line)}}
.grid{{display:grid;grid-template-columns:repeat(8,1fr);gap:0 2.6mm}}
.m .ph{{aspect-ratio:3/4;border-radius:1.8mm;position:relative;overflow:hidden;background:#d8c7ab}}
.m img{{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}}
.m .n{{position:absolute;top:1.4mm;left:1.6mm;font-family:'Cormorant Garamond',serif;font-size:7.5pt;line-height:1;color:var(--wood);
 background:rgba(239,229,211,.92);padding:.6mm 1.2mm .8mm;border-radius:.8mm}}
figcaption{{margin-top:1.8mm;text-align:center;font-size:6.3pt;letter-spacing:.02em;font-weight:500;color:var(--anth);line-height:1.25;min-height:2.5em}}
.contact{{margin-top:3mm;border-top:.3mm solid var(--line);padding-top:2.4mm;display:flex;justify-content:center;gap:5mm;
 font-size:6.2pt;letter-spacing:.14em;text-transform:uppercase;color:#9a8670}}
.contact span{{border:.3mm dashed var(--line);padding:.9mm 2.4mm;border-radius:1mm}}
.note{{text-align:center;margin-top:1.8mm;font-size:5.2pt;letter-spacing:.08em;color:#9a8670}}
@media print{{html,body{{background:none}}}}
</style></head><body><section class="page">
<div class="top"><img class="logo" src="{b64('logo_calvin_home.png','image/png')}" alt="CALVIN HOME">
<div class="kick">CONSTRUCTION · ARCHITECTURE · AMÉNAGEMENT</div></div>
<div class="hero"><img src="{b64('hero.jpg')}" alt=""></div>
<div class="title"><h1>CALVIN HOME</h1><div class="slogan">« Votre maison, notre passion. »</div><div class="rule"></div>
<div class="accroche">Des espaces pensés pour mieux vivre.</div>
<div class="sig">Concevoir · Fabriquer · Aménager · Transformer</div></div>
<div class="band">Nos métiers</div>
<div class="grid">{frames}</div>
<div class="contact"><span>Adresse</span><span>Téléphone / WhatsApp</span><span>E-mail</span><span>Site web</span><span>Réseaux sociaux</span></div>
<div class="note">Photographies d’ambiance non contractuelles</div>
</section></body></html>'''
pathlib.Path('page01_couverture.html').write_text(html)
