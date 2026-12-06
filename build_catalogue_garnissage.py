from common import *
from PIL import Image
K='#161412'; C='#3F3630'; G='#8A7C70'; BG='#ECE9E5'
def ar(n): w,h=Image.open(A/n).size; return w/h
def sw(n):
    im=Image.open(A/n).convert('RGB'); w,h=im.size
    c=im.crop((int(w*.2),int(h*.3),int(w*.8),int(h*.8))).resize((120,120)).quantize(8)
    p=c.getpalette(); out=[]
    for cnt,i in sorted(c.getcolors(),reverse=True):
        r,g,b=p[i*3:i*3+3]
        if min(r,g,b)>215 or (max(r,g,b)-min(r,g,b)<14 and r>150): continue  # murs / sols clairs
        if any(abs(r-a)+abs(g-b2)+abs(b-c2)<60 for a,b2,c2 in out): continue
        out.append((r,g,b))
        if len(out)==3: break
    return ''.join(f'<i style="background:#{r:02X}{g:02X}{b:02X}"></i>' for r,g,b in out)
CSS=f'''
.page{{background:{BG};color:#1E1E1E}}
.vbar{{background:{C};left:14mm}}
.logo{{position:absolute;right:14mm;top:9mm;width:26mm}} .logo img{{width:100%;display:block}}
.head{{position:absolute;left:14mm;right:14mm;top:22mm;height:30mm;background:{C};color:#F4F2EF;padding:0 8mm;display:flex;align-items:center;justify-content:space-between;border-radius:2.5mm}}
.head .k{{font-size:6.6pt;letter-spacing:.34em;text-transform:uppercase;color:#CFC7BF}}
.head h1{{color:#F4F2EF;font-size:25pt;margin-top:1.5mm;line-height:1}} .head h1 em{{color:#BFB2A6}}
.head .sub{{font-family:'Cormorant Garamond',serif;font-style:italic;font-size:12pt;color:#E4DDD5;text-align:right;line-height:1.25}}
.gc{{position:absolute;background:#FFFFFF;border-radius:2.5mm;display:flex;align-items:center;gap:4mm;padding:3mm;box-shadow:0 .4mm 1.2mm rgba(0,0,0,.06)}}
.gc.gr{{flex-direction:row-reverse}}
.gc .gim{{flex:none;height:100%;display:flex;align-items:center;justify-content:center;background:#FFFFFF;border-radius:1.6mm;overflow:hidden}}
.gc .gim img{{display:block;max-width:100%;max-height:100%;object-fit:contain}}
.gc .gtx{{flex:1;min-width:0}}
.gc .ref{{font-size:6pt;letter-spacing:.2em;color:{G}}}
.gc h3{{font-family:'Jost',sans-serif;font-weight:500;font-size:11pt;color:{K};margin:1mm 0 1.2mm;line-height:1.15}}
.gc p{{font-size:7pt;line-height:1.45;color:#5B524B;margin:0}}
.gc .gsw{{display:flex;gap:1.4mm;margin-top:2.4mm;align-items:center}}
.gc .gsw i{{width:3.6mm;height:3.6mm;border-radius:50%;display:block;flex:none;outline:.2mm solid rgba(0,0,0,.08)}}
.gc .gsw span{{font-size:5.4pt;letter-spacing:.14em;text-transform:uppercase;color:{G};margin-left:1mm;line-height:1.25}}
.band{{position:absolute;left:0;right:0;bottom:0;height:21mm;background:{C}}}
.foot{{border-top:none;color:#CFC7BF;z-index:2;bottom:8.4mm}} .foot b{{color:#F4F2EF}}
.note{{color:#A99D92;z-index:2;bottom:4.2mm}}
'''
def build(num,kicker,h1,sub,items,out):
    top=58; bottom=270; rows=(len(items)+1)//2; gap=4
    ch=(bottom-top-gap*(rows-1))/rows; cw=(182-gap)/2
    cards=[]
    for k,it in enumerate(items):
        img,name,desc=it[:3]; lab=it[3] if len(it)>3 else 'Tissus au choix'
        r,c=divmod(k,2); x=14+c*(cw+gap); y=top+r*(ch+gap)
        imw=min(max(ar(img)*(ch-6),30),cw*0.5)
        rev=' gr' if (r+c)%2 else ''
        cards.append(f'<div class="gc{rev}" style="left:{x:.2f}mm;top:{y:.2f}mm;width:{cw:.2f}mm;height:{ch:.2f}mm"><div class="gim" style="width:{imw:.2f}mm"><img src="{b64(img)}" alt=""></div><div class="gtx"><div class="ref">N° {k+1:02d}</div><h3>{name}</h3><p>{desc}</p><div class="gsw">{sw(img)}<span>{lab}</span></div></div></div>')
    body=f'<style>{CSS}</style><div class="vbar"></div><div class="logo"><img src="{b64("logo_calvin_home.png","image/png")}" alt="CALVIN HOME"></div><div class="head"><div><div class="k">{kicker}</div><h1>{h1}</h1></div><div class="sub">{sub}</div></div>{"".join(cards)}<div class="band"></div>'
    open(ROOT/f'{out}.html','w').write(page(f'Page {num} · Catalogue garnissage',body,num).replace('Visuels d’inspiration','Visuels d’illustration'))

ECSS=f'''
.page{{background:#ECE6DE;color:#1E1E1E}}
.vbar{{background:{C};left:14mm}}
.elogo{{position:absolute;right:14mm;top:11mm;width:26mm}} .elogo img{{width:100%;display:block}}
.eh{{position:absolute;right:14mm;top:30mm;text-align:right}}
.eh .k{{font-size:6.6pt;letter-spacing:.42em;text-transform:uppercase;color:{G}}}
.eh h1{{font-family:'Cormorant Garamond',serif;font-weight:400;font-size:27pt;line-height:1;color:{K};margin-top:1.5mm;letter-spacing:.01em}} .eh h1 em{{color:{G}}}
.eh .s{{margin-top:2mm;font-size:6.4pt;letter-spacing:.34em;text-transform:uppercase;color:#6E6157}}
.ei{{position:absolute;margin:0}}
.ei img{{display:block;width:100%;border-radius:1.8mm}}
.ei .cp{{display:flex;align-items:center;gap:2.4mm;margin-top:1.6mm}} .ei .dl{{font-size:6.3pt;color:#6E6157;margin-top:.6mm;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}}
.ei .nn{{font-size:5.8pt;letter-spacing:.2em;color:{G};flex:none}}
.ei b{{font-family:'Jost',sans-serif;font-weight:500;font-size:8.6pt;color:{K};white-space:nowrap;overflow:hidden;text-overflow:ellipsis;min-width:0}}
.ei .d{{font-size:6.2pt;color:#6E6157;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;flex:1;min-width:0}}
.ei .sw{{display:flex;gap:1.1mm;flex:none}} .ei .sw i{{width:2.8mm;height:2.8mm;border-radius:50%;display:block;outline:.2mm solid rgba(0,0,0,.08)}}
.band{{position:absolute;left:0;right:0;bottom:0;height:21mm;background:{C}}}
.foot{{border-top:none;color:#CFC7BF;z-index:2;bottom:8.4mm}} .foot b{{color:#F4F2EF}}
.note{{color:#A99D92;z-index:2;bottom:4.2mm}}
'''
def editorial(num,kicker,h1,sub,items,out):
    CAP=10.5; GAP=4; W=88
    cols=[items[0::2],items[1::2]]
    tops=[24,58]; bottom=268
    figs=[]; k=0
    for ci,col in enumerate(cols):
        avail=bottom-tops[ci]-len(col)*CAP-(len(col)-1)*GAP
        hs=[W/ar(i) for i,_,_ in col]; f=min(1,avail/sum(hs)); w=W*f
        extra=avail-sum(hs)*f; g=GAP+(extra/(len(col)-1) if len(col)>1 else 0)
        x=14+ci*(182-W)+(W-w)*(1 if ci==0 else 0)*0
        x=14 if ci==0 else 196-w
        y=tops[ci]
        for (img,name,desc),h in zip(col,hs):
            idx=items.index((img,name,desc))+1
            figs.append(f'<figure class="ei" style="left:{x:.2f}mm;top:{y:.2f}mm;width:{w:.2f}mm"><img src="{b64(img)}" alt=""><div class="cp"><span class="nn">N° {idx:02d}</span><b>{name}</b><span style="flex:1"></span><span class="sw">{sw(img)}</span></div><div class="dl">{desc}</div></figure>')
            y+=h*f+CAP+g
    body=f'<style>{ECSS}</style><div class="vbar"></div><div class="elogo"><img src="{b64("logo_calvin_home.png","image/png")}" alt="CALVIN HOME"></div><div class="eh"><div class="k">{kicker}</div><h1>{h1}</h1><div class="s">{sub}</div></div>{"".join(figs)}<div class="band"></div>'
    open(ROOT/f'{out}.html','w').write(page(f'Page {num} · Catalogue garnissage',body,num).replace('Visuels d’inspiration','Visuels d’illustration'))
E=[('23','Catalogue · Garnissage','Canapés <em>intemporels</em>','Confort · Style · Maison',[
 ('cat07_s01.jpg','Canapé bouclette','Formes douces, tissu bouclé écru'),
 ('cat07_s02.jpg','Canapé cuir cognac','Coussins capitonnés, cuir naturel'),
 ('cat07_s03.jpg','Canapé d’angle velours','Méridienne, velours vert olive'),
 ('cat07_s04.jpg','Canapé housse lin','Housse amovible, lin naturel'),
 ('cat07_s05.jpg','Canapé arrondi','Bouclette vieux rose'),
 ('cat07_s06.jpg','Canapé velours bleu nuit','Lignes droites, pieds dorés'),
 ('cat07_s07.jpg','Canapé bois et cannage','Structure bois, flancs cannés'),
 ('cat07_s08.jpg','Canapé profond','Grandes assises, tissu taupe'),
 ('cat07_s09.jpg','Canapé d’angle gris clair','Méridienne, tissu chiné'),
 ('cat07_s10.jpg','Canapé capitonné rouille','Capitonnage en carrés, velours')],'page23_catalogue_garnissage_intemporels'),
 ('24','Catalogue · Garnissage','Formes <em>&amp; caractère</em>','Courbes · Cuir · Grand format',[
 ('cat07_c01.jpg','Canapé courbe','Silhouette en arc, bouclette'),
 ('cat07_c02.jpg','Canapé organique','Forme libre, bouclette chocolat'),
 ('cat07_c03.jpg','Canapé vague','Dossier ondulé, bouclette rouille'),
 ('cat07_c04.jpg','Canapé asymétrique','Grand angle arrondi, écru'),
 ('cat07_c05.jpg','Canapé modulable','Modules et pouf, bouclette olive'),
 ('cat07_55.jpg','Canapé bouclette orange','Coussins boudins assortis'),
 ('cat07_54.jpg','Canapé cuir chocolat','Cuir pleine fleur, pieds métal'),
 ('cat07_56.jpg','Canapé bouclette bleu gris','Accoudoirs en chêne massif'),
 ('cat07_58.jpg','Canapé bouclette marine','Pieds sculptés en noyer'),
 ('cat07_57.jpg','Canapé boudins et noyer','Assise lin, piètement noyer')],'page24_catalogue_garnissage_formes')]
P=[('25','Catalogue · Garnissage','Fauteuils <em>&amp; couleurs</em>','Un fauteuil, mille tissus<br>et coloris au choix',[
 ('cat07_f01.jpg','Fauteuil coquille','Dossier à côtes, tissu gris perle.'),
 ('cat07_f02.jpg','Fauteuil boutonné','Dossier capitonné, tissu anthracite.'),
 ('cat07_f03.jpg','Fauteuil à oreilles','Bergère capitonnée, bleu d’eau.'),
 ('cat07_f04.jpg','Fauteuil large','Capitonnage boutonné, bleu canard.'),
 ('cat07_f05.jpg','Fauteuil club','Accoudoirs roulés, gris souris.'),
 ('cat07_f06.jpg','Fauteuil rondeur','Formes galbées, vert olive.'),
 ('cat07_f07.jpg','Fauteuil scandinave','Coussin d’assise, bleu ciel.'),
 ('cat07_f08.jpg','Fauteuil cocktail','Lignes rétro, orange corail.'),
 ('cat07_f09.jpg','Fauteuil bois et tissu','Cadre bois massif, tissu moutarde.'),
 ('cat07_f10.jpg','Fauteuil bas','Capitonné et moelleux, tissu blanc.')],'page25_catalogue_garnissage_fauteuils'),
 ('26','Catalogue · Garnissage','Assises <em>&amp; banquettes</em>','Chaises, salons<br>et banquettes sur mesure',[
 ('cat07_53.jpg','Salon canapé et fauteuils','Structure en bois massif, tissu vert olive.'),
 ('cat07_06.jpg','Fauteuil bois et tissu','Structure en bois massif, coussins déhoussables.'),
 ('cat07_31.jpg','Chaise de salle à manger','Assise et dossier garnis, pieds bois.'),
 ('cat07_32.jpg','Chaises capitonnées','Dossier haut boutonné, tissu gris.'),
 ('cat07_33.jpg','Chaises enveloppantes','Dossier galbé, tissu clair.'),
 ('cat07_49.jpg','Canapé d’angle en U','Grand format, tissu chiné et coussins boudins.'),
 ('cat07_09.jpg','Banquette velours','Dossier à côtes verticales, velours vert.'),
 ('cat07_08.jpg','Banquettes de restaurant','Garnissage sur mesure pour cafés et restaurants.'),
 ('cat07_34.jpg','Banc boudin','Coussins en rouleaux, velours terracotta.'),
 ('cat07_37.jpg','Banc capitonné','Assise matelassée, piètement doré.')],'page26_catalogue_garnissage_assises'),
 ('27','Catalogue · Garnissage','Lits <em>&amp; textiles</em>','Têtes de lit, coussins<br>et réfection',[
 ('cat07_10.jpg','Tête de lit capitonnée','Haute tête de lit en cuir, banc assorti.'),
 ('cat07_11.jpg','Tête de lit matelassée','Capitonnage losange, tissu clair.'),
 ('cat07_41.jpg','Lit tout garni','Tête et cadre en boudins de velours.'),
 ('cat07_52.jpg','Tête de lit capitonnée grise','Capitonnage boutonné et banc assorti.'),
 ('cat07_51.jpg','Banc capitonné','Banc de pied de lit, garnissage boutonné.'),
 ('cat07_35.jpg','Méridienne','Lignes modernes, tissu texturé.'),
 ('cat07_50.jpg','Tête de lit et coussins','Tête de lit à oreilles et coussins assortis.'),
 ('cat07_47.jpg','Coussins à motifs','Motifs graphiques et couleurs vives.'),
 ('cat07_12.jpg','Réfection de canapé','Nouveau garnissage et nouveau tissu, avant et après.','Avant · après'),
 ('cat07_27.jpg','Nuancier de tissus','Velours, lins et tissus d’ameublement au choix.','Large choix')],'page27_catalogue_garnissage_lits')]
import sys
want=sys.argv[1:]
for num,kk,h1,sub,items,out in E:
    if not want or num in want: editorial(num,kk,h1,sub,items,out)
for num,kk,h1,sub,items,out in P:
    if not want or num in want: build(num,kk,h1,sub,items,out)
