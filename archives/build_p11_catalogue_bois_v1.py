from common import *
G='#4B5320'
PAL=f'''
.page{{background:#F4F3EE;color:#1E1E1E}}
.tag{{background:#161616;color:#F4F3EE}}
h1{{color:#161616}} h1 em{{color:{G}}}
.vbar{{background:{G};left:14mm}}
.head{{position:absolute;left:14mm;right:14mm;top:22mm;display:flex;justify-content:space-between;align-items:flex-end}}
.head h1{{font-size:27pt;margin-top:3mm}}
.head .sub{{font-family:'Cormorant Garamond',serif;font-style:italic;font-size:12pt;color:{G};text-align:right;line-height:1.25}}
.sec{{position:absolute;left:14mm;right:14mm}}
.lab{{display:flex;align-items:center;gap:2.6mm;height:6mm;margin-bottom:2.4mm}}
.lab b{{background:{G};color:#fff;font-size:6.4pt;font-weight:500;padding:1mm 1.8mm;letter-spacing:.06em}}
.lab span{{font-size:7pt;letter-spacing:.24em;text-transform:uppercase;font-weight:500;color:#161616;white-space:nowrap}}
.lab i{{flex:1;height:.3mm;background:#C4C6B4}}
.row{{display:flex;gap:3mm}}
.ph{{flex:1;position:relative;overflow:hidden;margin:0;background:#e6e5df}}
.ph img{{width:100%;height:100%;object-fit:cover;display:block}}
.ph.w{{background:#fff}} .ph.w img{{object-fit:contain;padding:3mm 4mm 8mm}}
.ph figcaption{{position:absolute;left:0;bottom:0;background:rgba(22,22,22,.84);color:#F4F3EE;font-size:5.4pt;letter-spacing:.14em;text-transform:uppercase;padding:1.2mm 2.4mm;border-left:1mm solid #8A9A5B}}
.band{{position:absolute;left:0;right:0;bottom:0;height:21mm;background:{G}}}
.foot{{border-top:none;color:#E3E5D6;z-index:2;bottom:8.4mm}} .foot b{{color:#FFFFFF}}
.note{{color:#C9CCB5;z-index:2;bottom:4.2mm}}
'''
WHITE={2,23,24,25,27,28,'n00','n01','n08','n09'}
def ph(i,cap,pos='50% 50%',w=1):
    return f'<figure class="ph{' w' if i in WHITE else ''}" style="flex:{w}"><img src="{b64(f"cat04_{i:02d}.jpg" if isinstance(i,int) else f"cat04_{i}.jpg")}" style="object-position:{pos}" alt=""><figcaption>{cap}</figcaption></figure>'
def secs(h,lst,top=52,gap=6):
    out=[]
    for n,title,tiles in lst:
        out.append(f'<div class="sec" style="top:{top}mm"><div class="lab"><b>{n}</b><span>{title}</span><i></i></div><div class="row" style="height:{h}mm">{"".join(tiles)}</div></div>')
        top+=8.4+h+gap
    return out
def build(fname,num,h1,sub,s):
    body=f'<style>{PAL}</style><div class="vbar"></div><div class="head"><div><span class="tag">CATALOGUE · MENUISERIE BOIS</span><h1>{h1}</h1></div><div class="sub">{sub}</div></div>{"".join(s)}<div class="band"></div>'
    open(f'/home/user/calvin-home/{fname}.html','w').write(page('Catalogue menuiserie bois',body,num).replace('Visuels d’inspiration','Visuels d’illustration'))

build('page11_catalogue_bois_portes_cuisines','11','Portes <em>&amp; cuisines</em>','Portes intérieures, d’entrée<br>et cuisines sur mesure',secs(56,[
 ('01','Portes intérieures',[ph('n07','Porte moulurée'),ph('n14','Porte lisse','50% 50%'),ph('n11','Porte veinée'),ph('n09','Porte à panneaux'),ph('n08','Porte rainurée')]),
 ('02','Portes d’entrée',[ph('n13','Porte vitrée latérale',w=1.2),ph('n21','Porte pivotante',w=1.2),ph('n15','Pose sur chantier')]),
 ('03','Cuisines',[ph('n16','Cuisine en U éclairée',w=1.2),ph('n17','Cuisine à îlot'),ph('n10','Cuisine chêne'),ph('n12','Cuisine linéaire','50% 60%'),ph('n22','Cuisine en L',w=1.2)]),
]))
build('page12_catalogue_bois_chambres','12','Chambres <em>à coucher</em>','Lits adultes, enfants<br>et superposés',secs(56,[
 ('04','Lits &amp; chambres adultes',[ph(0,'Chambre complète','50% 50%',1.5),ph(3,'Lit chêne clair'),ph(5,'Lit noyer','40% 50%'),ph(52,'Lit tête pleine'),ph(56,'Lit capitonné')]),
 ('05','Chambres enfants',[ph(36,'Lit &amp; armoire'),ph(42,'Lit à barreaux'),ph(34,'Tête de lit ourson'),ph(41,'Lit junior'),ph(55,'Lit coquillage')]),
 ('06','Lits superposés &amp; mezzanines',[ph(1,'Superposé à escalier'),ph(33,'Superposé gigogne'),ph(45,'Mezzanine'),ph(51,'Superposé bois'),ph(2,'Superposé à échelle')]),
]))
build('page13_catalogue_bois_rangements','13','Dressings <em>&amp; rangements</em>','Dressings, placards,<br>armoires et commodes',secs(56,[
 ('07','Dressings sur mesure',[ph(20,'Dressing en U'),ph(18,'Dressing éclairé'),ph(19,'Dressing blanc'),ph(21,'Dressing ouvert','50% 60%')]),
 ('08','Placards intégrés',[ph(9,'Placard à miroirs',w=1.2),ph(22,'Placard toute hauteur'),ph('n06','Placard à tiroirs'),ph(25,'Placard 5 portes')]),
 ('09','Armoires &amp; commodes',[ph(23,'Armoire battante'),ph(24,'Armoire coulissante'),ph(28,'Armoire 4 portes'),ph('n00','Commode 6 tiroirs',w=1.2),ph('n01','Commode chêne',w=1.2)]),
]))
build('page14_catalogue_bois_sejour','14','Séjour <em>&amp; mobilier</em>','Tables, meubles TV,<br>buffets et bureaux',secs(40,[
 ('10','Tables &amp; salles à manger',[ph(7,'Table ovale 8 places',w=1.3),ph(14,'Table marquetée'),ph(11,'Table piétement noir'),ph(13,'Table plateau verni'),ph(16,'Piétement croisé')]),
 ('11','Coins repas &amp; bar',[ph(8,'Table ronde cannelée'),ph(17,'Table ovale claire'),ph(15,'Table massive','50% 60%'),ph(10,'Tabourets de bar','50% 60%')]),
 ('12','Meubles TV &amp; habillages muraux',[ph('n04','Meuble TV suspendu',w=1.2),ph('n03','Mur TV &amp; vitrines',w=1.2),ph('n18','Habillage bois couloir')]),
 ('13','Buffets, consoles &amp; bureaux',[ph(61,'Buffet 2 portes'),ph(64,'Console 3 tiroirs'),ph(62,'Bureau droit'),ph(63,'Bureau de direction','50% 60%'),ph('n02','Meuble vasque')]),
]))
