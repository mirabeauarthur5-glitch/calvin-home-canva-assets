from common import *
from PIL import Image
J='#D29B1E'; W=182; GAP=4; CAP=4.6
def ar(n): w,h=Image.open(A/n).size; return w/h
PAL=f'''
.page{{background:#F6F1E4;color:#1E1E1E}}
.tag{{background:#161616;color:#F6F1E4}}
h1{{color:#161616}} h1 em{{color:#B07F10}}
.vbar{{background:{J};left:14mm}}
.logo{{position:absolute;right:14mm;top:9mm;width:26mm}} .logo img{{width:100%;display:block}}
.head{{position:absolute;left:14mm;right:14mm;top:24mm;display:flex;justify-content:space-between;align-items:flex-end}}
.head h1{{font-size:27pt;margin-top:3mm}}
.head .sub{{font-family:'Cormorant Garamond',serif;font-style:italic;font-size:12pt;color:#9A6E0C;text-align:right;line-height:1.25}}
.lab{{position:absolute;left:14mm;right:14mm;display:flex;align-items:center;gap:2.6mm;height:6mm}}
.lab b{{background:{J};color:#161616;font-size:6.4pt;font-weight:500;padding:1mm 1.8mm;letter-spacing:.06em}}
.lab span{{font-size:7pt;letter-spacing:.24em;text-transform:uppercase;font-weight:500;color:#161616;white-space:nowrap}}
.lab i{{flex:1;height:.3mm;background:#D8CBA6}}
.ph{{position:absolute;margin:0}}
.ph img{{display:block;width:100%;object-fit:cover;outline:.2mm solid #E2D8BE}}
.ph figcaption{{margin-top:1.3mm;font-size:5.6pt;letter-spacing:.14em;text-transform:uppercase;color:#3A3A3A;display:flex;align-items:center;gap:1.6mm;white-space:nowrap;overflow:hidden}}
.ph figcaption:before{{content:"";width:2.4mm;height:.5mm;background:{J};flex:none}}
.band{{position:absolute;left:0;right:0;bottom:0;height:21mm;background:{J}}}
.foot{{border-top:none;color:#3A2F14;z-index:2;bottom:8.4mm}} .foot b{{color:#161616}}
.note{{color:#5A4818;z-index:2;bottom:4.2mm}}
'''
def layout(sections,top,hmax,sgap):
    out=[];y=top
    for n,title,rows in sections:
        out.append(f'<div class="lab" style="top:{y}mm"><b>{n}</b><span>{title}</span><i></i></div>'); y+=8.4
        for row in rows:
            a=[ar(i) for i,_ in row]; h=min(hmax,(W-GAP*(len(row)-1))/sum(a))
            tw=sum(x*h for x in a)+GAP*(len(row)-1); x=14+(W-tw)/2
            for (i,cap),r in zip(row,a):
                w=r*h; out.append(f'<figure class="ph" style="left:{x:.2f}mm;top:{y:.2f}mm;width:{w:.2f}mm"><img src="{b64(i)}" style="height:{h:.2f}mm" alt=""><figcaption>{cap}</figcaption></figure>'); x+=w+GAP
            y+=h+CAP+3
        y+=sgap-3
    return out,y
S=[('06','Charpentes 4 pans',[[('cat05_16.jpg','Charpente à croupes'),('cat05_17.jpg','Charpente 4 pans avec rive')]]),
   ('07','Montage sur chantier',[[('cat05_18.jpg','Grande charpente de villa'),('cat05_19.jpg','Fermes sur pignon'),('cat05_20.jpg','Sur dalle')]]),
   ('08','Chantiers de couverture',[[('cat05_11.jpg','Couverture bac acier bleu'),('cat05_12.jpg','Tôles prêtes à poser')]])]
top,hmax,sgap=50,100,6
s,y=layout(S,top,hmax,sgap)
while y>264 and hmax>40: hmax-=1; s,y=layout(S,top,hmax,sgap)
if y<262: sgap+=min((262-y)/2,8); s,y=layout(S,top,hmax,sgap)
print('bas',round(y,1),'hmax',hmax)
body=f'<style>{PAL}</style><div class="vbar"></div><div class="logo"><img src="{b64("logo_calvin_home.png","image/png")}" alt="CALVIN HOME"></div><div class="head"><div><span class="tag">CATALOGUE · CHARPENTE &amp; COUVERTURE</span><h1>Charpentes <em>&amp; chantiers</em></h1></div><div class="sub">Fermes, croupes et montage<br>sur nos chantiers</div></div>{"".join(s)}<div class="band"></div>'
open(ROOT/'page18_catalogue_charpentes.html','w').write(page('Page 18 · Catalogue charpentes',body,'18').replace('Visuels d’inspiration','Visuels d’illustration'))
