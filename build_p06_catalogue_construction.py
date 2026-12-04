from common import *
def ph(cls,img,n,cap,pos='50% 50%'):
    return f'<figure class="ph {cls}"><img src="{b64(img)}" style="object-position:{pos}" alt=""><figcaption><b>{n}</b>{cap}</figcaption></figure>'
body=f'''
<style>
.vbar{{left:14mm}}
.head{{position:absolute;left:14mm;right:14mm;top:22mm;display:flex;justify-content:space-between;align-items:flex-end}}
.head h1{{font-size:27pt;margin-top:3mm}}
.head .sub{{font-family:'Cormorant Garamond',serif;font-style:italic;font-size:12pt;color:var(--wood);text-align:right;line-height:1.25}}
.ph{{position:absolute;overflow:hidden;margin:0;background:#d8c7ab}}
.ph img{{width:100%;height:100%;object-fit:cover;display:block}}
.ph figcaption{{position:absolute;left:0;bottom:0;display:flex;align-items:center;gap:2mm;background:rgba(38,35,32,.82);color:var(--cream);font-size:5.6pt;letter-spacing:.16em;text-transform:uppercase;padding:1.3mm 2.6mm 1.3mm 0}}
.ph figcaption b{{background:var(--bronze);color:#262320;font-weight:500;padding:1.3mm 1.8mm;margin:-1.3mm 0}}
.p1{{left:14mm;top:52mm;width:118mm;height:80mm;clip-path:polygon(0 0,100% 0,100% 100%,9% 100%,0 87%)}}
.p1 figcaption{{left:9mm}}
.p2{{left:136mm;top:52mm;width:60mm;height:80mm}}
.p3{{left:14mm;top:136mm;width:48mm;height:66mm}}
.p4{{left:66mm;top:136mm;width:72mm;height:66mm}}
.p5{{left:142mm;top:136mm;width:54mm;height:66mm}}
.p6{{left:14mm;top:206mm;width:48mm;height:62mm}}
.p7{{left:66mm;top:206mm;width:48mm;height:62mm}}
.txt{{position:absolute;left:122mm;right:14mm;top:206mm;height:62mm;display:flex;flex-direction:column;justify-content:center;gap:5mm}}
.txt .big{{font-size:40pt}}
.steps{{list-style:none}}
.steps li{{display:grid;grid-template-columns:7mm 1fr;font-size:7.4pt;font-weight:300;padding:1.6mm 0;border-top:.3mm solid var(--line)}}
.steps li:last-child{{border-bottom:.3mm solid var(--line)}}
.steps li span{{color:var(--bronze);font-weight:500;font-variant-numeric:lining-nums}}
.txt .k{{font-size:6pt;letter-spacing:.24em;color:var(--muted);text-transform:uppercase}}
.band{{position:absolute;left:0;right:0;bottom:0;height:21mm;background:var(--wood)}}
.foot{{border-top:none;color:#E6D8C2;z-index:2;bottom:8.4mm}} .foot b{{color:var(--cream)}}
.note{{bottom:23mm;color:#9a8670}}
</style>
<div class="vbar"></div>
<div class="head">
 <div><span class="tag">CATALOGUE · CONSTRUCTION</span><h1>Nos ouvrages <em>en construction</em></h1></div>
 <div class="sub">Du gros œuvre<br>aux finitions</div>
</div>
{ph('p1','cat02_35.jpg','01','Villa plain-pied · finitions extérieures','50% 60%')}
{ph('p2','cat02_32.jpg','02','Villa contemporaine · gros œuvre','30% 50%')}
{ph('p3','cat02_34.jpg','03','Maison à étage · structure','45% 40%')}
{ph('p4','cat02_36.jpg','04','Habillage de façade','50% 50%')}
{ph('p5','cat02_37.jpg','05','Parement pierre','40% 50%')}
{ph('p6','cat02_33.jpg','06','Enduits intérieurs','50% 40%')}
{ph('p7','cat02_38.jpg','07','Finitions intérieures','40% 40%')}
<div class="txt">
 <div><div class="k">Nos étapes de chantier</div></div>
 <ul class="steps">
  <li><span>01</span>Gros œuvre et structure</li>
  <li><span>02</span>Maçonnerie et enduits</li>
  <li><span>03</span>Façades et parements</li>
  <li><span>04</span>Finitions intérieures et extérieures</li>
 </ul>
 <p class="quote" style="font-size:11.5pt">Chaque étape suivie avec rigueur.</p>
</div>
<div class="band"></div>
'''
open('/home/user/calvin-home/page06_catalogue_construction.html','w').write(page('Page 6 · Catalogue construction',body,'06').replace('Visuels d’inspiration','Visuels d’inspiration'))
