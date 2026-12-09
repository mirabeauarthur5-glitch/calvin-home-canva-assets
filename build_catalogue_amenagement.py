from common import *
from PIL import Image
# Catalogue Aménagement p32-33 — gris clair / turquoise / blanc (09/12/2026)
N='#33414A'; S='#1AA6B0'; W=182; GAP=4; CAP=4.6
def ar(n): w,h=Image.open(A/n).size; return w/h
WAVE=lambda y,flip='': f'<svg class="wv" style="top:{y}mm;{flip}" viewBox="0 0 210 14" preserveAspectRatio="none"><path d="M0,6 C35,0 70,0 105,6 C140,12 175,12 210,5 L210,0 L0,0 Z" fill="{N}"/><path d="M0,6 C35,0 70,0 105,6 C140,12 175,12 210,5" fill="none" stroke="{S}" stroke-width=".6"/></svg>'
PAL=f'''
.page{{background:#F2F5F6;color:#1F2A30}}
.hd{{position:absolute;left:0;right:0;top:0;height:40mm;background:{N}}}
.wv{{position:absolute;left:0;width:210mm;height:8mm}}
.logo{{position:absolute;left:14mm;top:10mm;background:#fff;border-radius:2mm;padding:1.8mm 3mm}} .logo img{{width:24mm;display:block}}
.head{{position:absolute;right:14mm;top:10mm;text-align:right}}
.head .k{{font-size:6.2pt;letter-spacing:.32em;text-transform:uppercase;color:{S}}}
.head h1{{font-family:'Cormorant Garamond',serif;font-weight:500;font-size:28pt;line-height:1;color:#fff;margin-top:2mm}} .head h1 em{{color:{S}}}
.lab{{position:absolute;left:14mm;right:14mm;display:flex;align-items:center;gap:2.6mm;height:6mm}}
.lab b{{background:{S};color:#fff;font-size:6.4pt;font-weight:500;padding:1mm 1.8mm;letter-spacing:.06em}}
.lab span{{font-size:7pt;letter-spacing:.24em;text-transform:uppercase;font-weight:500;color:{N};white-space:nowrap}}
.lab i{{flex:1;height:.3mm;background:#C4D3D8}}
.ph{{position:absolute;margin:0}}
.ph img{{display:block;width:100%;object-fit:cover;border-radius:1.2mm;outline:.2mm solid #D3DEE2}}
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
def mosaic(n,title,big,stack,y):
    a=ar(big[0]); b=[ar(i) for i,_ in stack]
    k=sum(1/x for x in b); ex=(CAP+1)*len(b)+GAP*(len(b)-1)
    # big: height H ; stack: sum(w2/r)+ex = H ; w1=a*H ; w1+GAP+w2=W
    w2=(W-GAP-a*ex)/(1+a*k); H=w2*k+ex; w1=a*H
    out=[f'<div class="lab" style="top:{y}mm"><b>{n}</b><span>{title}</span><i></i></div>']; y+=8.4
    out.append(f'<figure class="ph" style="left:14mm;top:{y:.2f}mm;width:{w1:.2f}mm"><img src="{b64(big[0])}" style="height:{H-CAP-1:.2f}mm" alt=""><figcaption>{big[1]}</figcaption></figure>')
    yy=y
    for (i,cap),r in zip(stack,b):
        h=w2/r; out.append(f'<figure class="ph" style="left:{14+w1+GAP:.2f}mm;top:{yy:.2f}mm;width:{w2:.2f}mm"><img src="{b64(i)}" style="height:{h:.2f}mm" alt=""><figcaption>{cap}</figcaption></figure>'); yy+=h+CAP+1+GAP
    return out,y+H
def build(num,fname,k,h1,S_,pre=None):
    top,hmax,sgap=52,100,6
    pre_out=[]
    if pre: pre_out,top=pre(top); top+=6
    s,y=layout(S_,top,hmax,sgap) if S_ else ([],top)
    while S_ and y>266 and hmax>40: hmax-=1; s,y=layout(S_,top,hmax,sgap)
    if S_ and y<264 and len(S_)>1: sgap+=min((264-y)/2,14); s,y=layout(S_,top,hmax,sgap)
    if S_ and y<258: top+=min((262-y)/2,12); s,y=layout(S_,top,hmax,sgap)
    print(num,'bas',round(y,1),'hmax',hmax)
    body=f'<style>{PAL}</style><div class="hd"></div>{WAVE(39.6)}<div class="logo"><img src="{b64("logo_calvin_home.png","image/png")}" alt="CALVIN HOME"></div><div class="head"><div class="k">{k}</div><h1>{h1}</h1></div>{"".join(pre_out+s)}<div class="bt"></div>'
    open(ROOT/fname,'w').write(page(f'Page {num} · Catalogue aménagement',body,num).replace('Visuels d’inspiration','Visuels d’illustration'))
c=lambda i:f'am09_{i:02d}.jpg'
o=lambda i:f'cat09_{i:02d}.jpg'
PF=[('Bois massif','Poteaux et lames en bois traité, assemblés avec soin.'),('Sur mesure','Dimensions, teinte et ombrage adaptés à votre terrasse.'),('Clé en main','Dalles, mobilier et décoration pour un espace prêt à vivre.')]
PAL+=('.pf{position:absolute;left:14mm;right:14mm;display:grid;grid-template-columns:repeat(3,1fr);gap:6mm;border-top:.3mm solid #C4D3D8;padding-top:3.6mm}'
'.pf span{display:inline-block;font-size:6pt;letter-spacing:.14em;color:#fff;background:'+S+';padding:.6mm 1.5mm}'
".pf h4{font-family:'Cormorant Garamond',serif;font-weight:500;font-size:12pt;color:"+N+";margin:1.6mm 0 1mm}"
'.pf p{font-size:6.6pt;line-height:1.5;color:#55636B;font-weight:300}')
def perg(top):
    out,y=mosaic('01','Pergolas &amp; terrasses',(c(13),'Pergola bois sur dalles'),[(c(8),'Pergola bois et métal noir'),(c(16),'Patio couvert et coin salon')],top)
    out.append(f'<div class="pf" style="top:{y+4:.1f}mm">'+''.join(f'<div><span>{i+1:02d}</span><h4>{t}</h4><p>{d}</p></div>' for i,(t,d) in enumerate(PF))+'</div>')
    print('perg bas',round(y+30,1))
    return out,y+30
build('32','page32_catalogue_amenagement_pergolas.html','Catalogue · Aménagement &amp; décoration','Pergolas <em>&amp; terrasses</em>',[],pre=perg)
build('33','page33_catalogue_amenagement_salons.html','Catalogue · Aménagement &amp; décoration','Maisons <em>&amp; salons</em>',[
 ('02','Salons',[[(c(7),'Salon velours et bois sombre'),(c(9),'Salon vert et rouille'),(c(11),'Salon contemporain graphique')]]),
 ('03','Séjours ouverts',[[(c(15),'Séjour et salle à manger'),(c(6),'Pièce de vie, cuisine ouverte')]])])
build('34','page34_catalogue_amenagement_sejours.html','Catalogue · Aménagement &amp; décoration','Maisons <em>&amp; séjours</em>',[
 ('04','Salles à manger &amp; pièces de vie',[[(c(5),'Salle à manger élégante'),(c(2),'Salle à manger bois et rotin'),(c(4),'Séjour lumineux et végétal')]]),
 ('05','Décoration &amp; caractère',[[(o(3),'Salon décoré d’art africain'),(o(1),'Séjour aux matières naturelles')]])])
d=lambda i:f'dc09_{i:02d}.jpg'
build('35','page35_catalogue_amenagement_decoration.html','Catalogue · Aménagement &amp; décoration','Décoration <em>&amp; art de vivre</em>',[
 ('06','Salles à manger &amp; buffets',[[(d(1),'Table en bois massif'),(d(6),'Salle à manger noir et bois'),(d(2),'Buffet et paniers tressés'),(d(3),'Buffet et lampes')]]),
 ('07','Entrées &amp; coins déco',[[(d(9),'Coin déco sous l’escalier'),(d(10),'Entrée noir et laiton'),(d(5),'Fauteuils à motifs africains')]])])
build('36','page36_catalogue_amenagement_afro.html','Catalogue · Aménagement &amp; décoration','Salons <em>afro-contemporains</em>',[
 ('08','Motifs, matières &amp; caractère',[[(d(4),'Salon blanc et art graphique'),(d(7),'Salon noir et blanc'),(d(8),'Salon jaune et motifs')],[(d(11),'Double hauteur et paniers muraux'),(d(12),'Salon beige et noir'),(d(13),'Salon ouvert sur la salle à manger')]])])
h=lambda i:f'ch09_{i:02d}.jpg'
build('37','page37_catalogue_amenagement_chambres.html','Catalogue · Aménagement &amp; décoration','Chambres <em>&amp; suites parentales</em>',[
 ('09','Chambres parentales',[[(h(1),'Chambre noir et moutarde'),(h(2),'Suite bleu nuit et terracotta'),(h(3),'Chambre aux masques africains')],[(h(5),'Chambre bois et lumière douce'),(h(6),'Chambre chocolat et crème'),(h(7),'Chambre terracotta et miroir')]])])
build('38','page38_catalogue_amenagement_chambres_amis.html','Catalogue · Aménagement &amp; décoration','Chambres <em>d’amis &amp; d’enfants</em>',[
 ('10','Chambres doubles &amp; d’invités',[[(h(8),'Lits jumeaux bois et brun'),(h(9),'Lits jumeaux et paniers muraux'),(h(10),'Chambre bohème et moutarde')],[(h(11),'Chambre naturelle et macramé'),(h(12),'Chambre mur de pierre'),(h(4),'Chambre graphique et laiton')]])])
build('39','page39_catalogue_amenagement_bureaux.html','Catalogue · Aménagement &amp; décoration','Bureaux <em>&amp; espaces pro</em>',[
 ('11','Bureaux de direction',[[(c(1),'Bureau et coin salon'),(c(10),'Bureau de direction'),(c(3),'Studio d’enregistrement')]]),
 ('12','Bureaux &amp; rangements sur mesure',[[(c(12),'Bureau en noyer'),(o(9),'Coin bureau intégré'),(o(11),'Bibliothèque et placards')]])])
