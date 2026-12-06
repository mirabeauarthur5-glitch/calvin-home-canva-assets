from common import *
from PIL import Image
# Catalogue Sellerie nautique p29-30 — bleu nuit / bleu ciel / blanc (06/12/2026)
N='#0E2240'; S='#8FCBEA'; W=182; GAP=4; CAP=4.6
def ar(n): w,h=Image.open(A/n).size; return w/h
WAVE=lambda y,flip='': f'<svg class="wv" style="top:{y}mm;{flip}" viewBox="0 0 210 14" preserveAspectRatio="none"><path d="M0,6 C35,0 70,0 105,6 C140,12 175,12 210,5 L210,0 L0,0 Z" fill="{N}"/><path d="M0,6 C35,0 70,0 105,6 C140,12 175,12 210,5" fill="none" stroke="{S}" stroke-width=".6"/></svg>'
PAL=f'''
.page{{background:#F7FAFC;color:#1A2433}}
.hd{{position:absolute;left:0;right:0;top:0;height:40mm;background:{N}}}
.wv{{position:absolute;left:0;width:210mm;height:8mm}}
.logo{{position:absolute;left:14mm;top:10mm;background:#fff;border-radius:2mm;padding:1.8mm 3mm}} .logo img{{width:24mm;display:block}}
.head{{position:absolute;right:14mm;top:10mm;text-align:right}}
.head .k{{font-size:6.2pt;letter-spacing:.32em;text-transform:uppercase;color:{S}}}
.head h1{{font-family:'Cormorant Garamond',serif;font-weight:500;font-size:28pt;line-height:1;color:#fff;margin-top:2mm}} .head h1 em{{color:{S}}}
.lab{{position:absolute;left:14mm;right:14mm;display:flex;align-items:center;gap:2.6mm;height:6mm}}
.lab b{{background:{S};color:{N};font-size:6.4pt;font-weight:500;padding:1mm 1.8mm;letter-spacing:.06em}}
.lab span{{font-size:7pt;letter-spacing:.24em;text-transform:uppercase;font-weight:500;color:{N};white-space:nowrap}}
.lab i{{flex:1;height:.3mm;background:#C9DDEB}}
.ph{{position:absolute;margin:0}}
.ph img{{display:block;width:100%;object-fit:cover;border-radius:1.2mm;outline:.2mm solid #D5E3EE}}
.ph figcaption{{margin-top:1.3mm;font-size:5.6pt;letter-spacing:.14em;text-transform:uppercase;color:#2D3B4E;display:flex;align-items:center;gap:1.6mm;white-space:nowrap;overflow:hidden}}
.ph figcaption:before{{content:"";width:2.4mm;height:.5mm;background:{S};flex:none}}
.bt{{position:absolute;left:0;right:0;bottom:0;height:19mm;background:{N}}}
.foot{{border-top:none;color:#9FB3C6;z-index:2;bottom:8mm}} .foot b{{color:#fff}}
.note{{color:#6F86A0;z-index:2;bottom:4mm}}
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
def build(num,fname,k,h1,S_):
    top,hmax,sgap=52,100,6
    s,y=layout(S_,top,hmax,sgap)
    while y>266 and hmax>40: hmax-=1; s,y=layout(S_,top,hmax,sgap)
    if y<264: sgap+=min((264-y)/2,14); s,y=layout(S_,top,hmax,sgap)
    end=y-sgap+3
    if end<258: top+=min((258-end)/2,10); s,y=layout(S_,top,hmax,sgap); end=y-sgap+3
    print(num,'fin',round(end,1),'hmax',hmax)
    body=f'<style>{PAL}</style><div class="hd"></div>{WAVE(39.6)}<div class="logo"><img src="{b64("logo_calvin_home.png","image/png")}" alt="CALVIN HOME"></div><div class="head"><div class="k">{k}</div><h1>{h1}</h1></div>{"".join(s)}<div class="bt"></div>'
    open(ROOT/fname,'w').write(page(f'Page {num} · Catalogue sellerie nautique',body,num).replace('Visuels d’inspiration','Visuels d’illustration'))
c=lambda i:f'cat08_{i:02d}.jpg'
build('29','page29_catalogue_nautique_sieges.html','Catalogue · Sellerie nautique','Sièges <em>&amp; banquettes</em>',[
 ('01','Banquettes regarnies',[[(c(1),'Banquette matelassée'),(c(2),'Banquette cuir capitonné'),(c(3),'Banquette d’angle')],[(c(4),'Banquettes longues'),(c(8),'Jeu de coussins complet')]]),
 ('02','Sièges sur mesure',[[(c(6),'Siège de pilotage'),(c(7),'Siège rabattable'),(c(9),'Sièges pilote capitonnés')]])])
build('30','page30_catalogue_nautique_baches.html','Catalogue · Sellerie nautique','Intérieurs <em>&amp; bâches</em>',[
 ('03','Intérieurs complets',[[(c(10),'Sellerie cuir intégrale'),(c(11),'Intérieur blanc et noir'),(c(12),'Banquette et coussins')]]),
 ('04','Bâches de protection &amp; biminis',[[(c(13),'Bâche de pont sur mesure'),(c(14),'Bâche intégrale sur remorque')],[(c(15),'Bimini noir'),(c(16),'Bimini beige'),(c(17),'Bimini bleu nuit')]])])
