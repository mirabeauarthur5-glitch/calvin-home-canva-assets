from common import *
from PIL import Image
G='#4B5320'; W=182; GAP=3; CAP=4.6; HMAX=58
WHITE={'02','23','24','25','27','28','n00','n01','n08','n09'}
def key(i): return f'{i:02d}' if isinstance(i,int) else i
def fn(i):
    k=key(i); return f'cat04_{k}_p.jpg' if k in WHITE else f'cat04_{k}.jpg'
def ar(i):
    w,h=Image.open(f'/home/user/calvin-home/assets/{fn(i)}').size; return w/h
PAL=f'''
.page{{background:#F4F3EE;color:#1E1E1E}}
.tag{{background:#161616;color:#F4F3EE}}
h1{{color:#161616}} h1 em{{color:{G}}}
.vbar{{background:{G};left:14mm}}
.head{{position:absolute;left:14mm;right:14mm;top:22mm;display:flex;justify-content:space-between;align-items:flex-end}}
.head h1{{font-size:27pt;margin-top:3mm}}
.head .sub{{font-family:'Cormorant Garamond',serif;font-style:italic;font-size:12pt;color:{G};text-align:right;line-height:1.25}}
.lab{{position:absolute;left:14mm;right:14mm;display:flex;align-items:center;gap:2.6mm;height:6mm}}
.lab b{{background:{G};color:#fff;font-size:6.4pt;font-weight:500;padding:1mm 1.8mm;letter-spacing:.06em}}
.lab span{{font-size:7pt;letter-spacing:.24em;text-transform:uppercase;font-weight:500;color:#161616;white-space:nowrap}}
.lab i{{flex:1;height:.3mm;background:#C4C6B4}}
.ph{{position:absolute;margin:0}}
.ph img{{display:block;width:100%;background:#fff;outline:.2mm solid #DEDDD4}}
.ph figcaption{{margin-top:1.3mm;font-size:5.4pt;letter-spacing:.14em;text-transform:uppercase;color:#3A3A3A;display:flex;align-items:center;gap:1.6mm;white-space:nowrap;overflow:hidden}}
.ph figcaption:before{{content:"";width:2.4mm;height:.5mm;background:{G};flex:none}}
.band{{position:absolute;left:0;right:0;bottom:0;height:21mm;background:{G}}}
.foot{{border-top:none;color:#E3E5D6;z-index:2;bottom:8.4mm}} .foot b{{color:#FFFFFF}}
.note{{color:#C9CCB5;z-index:2;bottom:4.2mm}}
'''
def layout(sections,top=50,hmax=HMAX,sgap=5.5):
    out=[];y=top
    for n,title,rows in sections:
        out.append(f'<div class="lab" style="top:{y}mm"><b>{n}</b><span>{title}</span><i></i></div>'); y+=8.4
        for row in rows:
            a=[ar(i) for i,_ in row]; h=min(hmax,(W-GAP*(len(row)-1))/sum(a))
            tw=sum(x*h for x in a)+GAP*(len(row)-1); x=14+(W-tw)/2
            for (i,cap),r in zip(row,a):
                w=r*h; out.append(f'<figure class="ph" style="left:{x:.2f}mm;top:{y:.2f}mm;width:{w:.2f}mm"><img src="{b64(fn(i))}" style="height:{h:.2f}mm" alt=""><figcaption>{cap}</figcaption></figure>'); x+=w+GAP
            y+=h+CAP+3
        y+=sgap-3
    return out,y
def build(fname,num,h1,sub,sections,**kw):
    s,y=layout(sections,**kw)
    spare=266-y
    if spare>4 and len(sections)>1:
        kw['sgap']=kw.get('sgap',5.5)+min(spare/(len(sections)-1),9); s,y=layout(sections,**kw); print(fname,'bottom',round(y,1))
    body=f'<style>{PAL}</style><div class="vbar"></div><div class="head"><div><span class="tag">CATALOGUE · MENUISERIE BOIS</span><h1>{h1}</h1></div><div class="sub">{sub}</div></div>{"".join(s)}<div class="band"></div>'
    open(f'/home/user/calvin-home/{fname}.html','w').write(page('Catalogue menuiserie bois',body,num).replace('Visuels d’inspiration','Visuels d’illustration'))
P=[('n07','Porte moulurée'),('n14','Porte lisse'),('n11','Porte veinée'),('n09','Porte à panneaux'),('n08','Porte rainurée')]
build('page11_catalogue_bois_portes_cuisines','11','Portes <em>&amp; cuisines</em>','Portes intérieures, d’entrée<br>et cuisines sur mesure',[
 ('01','Portes intérieures',[P]),
 ('02','Portes d’entrée',[[('n13','Porte vitrée latérale'),('n21','Porte pivotante'),('n15','Pose sur chantier')]]),
 ('03','Cuisines',[[('n16','Cuisine en U éclairée'),('n17','Cuisine à îlot'),('n24','Cuisine noyer'),('n25','Cuisine wengé'),('n22','Cuisine en L')]]),
],top=48)
build('page12_catalogue_bois_chambres','12','Chambres <em>à coucher</em>','Lits adultes, enfants<br>et superposés',[
 ('04','Lits &amp; chambres adultes',[[(0,'Chambre complète'),(5,'Chambre noyer')],[(3,'Lit chêne clair'),(52,'Lit tête pleine'),(56,'Lit capitonné')]]),
 ('05','Chambres enfants',[[(36,'Lit &amp; armoire'),(42,'Lit à barreaux'),(34,'Lit ourson'),(41,'Lit junior'),(55,'Lit coquillage')]]),
 ('06','Lits superposés &amp; mezzanines',[[(1,'Superposé escalier'),(33,'Superposé gigogne'),(45,'Mezzanine'),(51,'Superposé bois'),(2,'Superposé échelle')]]),
],top=48,hmax=44,sgap=4.5)
build('page13_catalogue_bois_rangements','13','Dressings <em>&amp; rangements</em>','Dressings, placards,<br>armoires et commodes',[
 ('07','Dressings sur mesure',[[(20,'Dressing en U'),(18,'Dressing éclairé'),(19,'Dressing blanc'),(21,'Dressing ouvert')]]),
 ('08','Placards intégrés',[[(9,'Placard à miroirs'),(22,'Placard toute hauteur'),('n06','Placard à tiroirs'),(25,'Placard 5 portes')]]),
 ('09','Armoires &amp; commodes',[[(23,'Battante'),(24,'Coulissante'),(28,'4 portes'),('n00','Commode 6 tiroirs'),('n01','Commode chêne')]]),
],top=48,hmax=52)
build('page14_catalogue_bois_sejour','14','Séjour <em>&amp; mobilier</em>','Tables, meubles TV,<br>buffets et bureaux',[
 ('10','Tables &amp; salles à manger',[[(7,'Table ovale 8 places'),(14,'Table marquetée'),(11,'Piétement noir'),(13,'Plateau verni'),(16,'Piétement croisé')]]),
 ('11','Coins repas &amp; bar',[[(8,'Table ronde cannelée'),(17,'Table ovale claire'),(15,'Table massive'),(10,'Tabourets de bar')]]),
 ('12','Meubles TV &amp; habillages muraux',[[('n04','Meuble TV suspendu'),('n03','Mur TV &amp; vitrines'),('n18','Habillage couloir')]]),
 ('13','Buffets, consoles &amp; bureaux',[[(61,'Buffet 2 portes'),(64,'Console 3 tiroirs'),(62,'Bureau droit'),(63,'Direction'),('n02','Meuble vasque')]]),
],top=48,hmax=40,sgap=4.5)
