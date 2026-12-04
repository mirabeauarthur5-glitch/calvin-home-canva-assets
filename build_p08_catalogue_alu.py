from common import *
PAL='''
.page{background:#F3F3F1;color:#2B2B2B}
.tag{background:#1C1C1C;color:#F3F3F1}
h1{color:#1C1C1C} h1 em{color:#5A5A5A}
.vbar{background:#E8742A;left:14mm}
.head{position:absolute;left:14mm;right:14mm;top:22mm;display:flex;justify-content:space-between;align-items:flex-end}
.head h1{font-size:27pt;margin-top:3mm}
.head .sub{font-family:'Cormorant Garamond',serif;font-style:italic;font-size:12pt;color:#5A5A5A;text-align:right;line-height:1.25}
.sec{position:absolute;left:14mm;right:14mm}
.lab{display:flex;align-items:center;gap:2.6mm;height:6mm;margin-bottom:2.4mm}
.lab b{background:#E8742A;color:#fff;font-size:6.4pt;font-weight:500;padding:1mm 1.8mm;letter-spacing:.06em}
.lab span{font-size:7pt;letter-spacing:.24em;text-transform:uppercase;font-weight:500;color:#1C1C1C;white-space:nowrap}
.lab i{flex:1;height:.3mm;background:#BDBDBD}
.row{display:flex;gap:3mm}
.ph{flex:1;position:relative;overflow:hidden;margin:0;background:#ddd}
.ph img{width:100%;height:100%;object-fit:cover;display:block}
.ph figcaption{position:absolute;left:0;bottom:0;background:rgba(28,28,28,.84);color:#F3F3F1;font-size:5.4pt;letter-spacing:.14em;text-transform:uppercase;padding:1.2mm 2.4mm;border-left:1mm solid #E8742A}
.band{position:absolute;left:0;right:0;bottom:0;height:21mm;background:#1C1C1C}
.foot{border-top:none;color:#BDBDBD;z-index:2;bottom:8.4mm} .foot b{color:#E8742A}
.note{color:#8C8C8C;z-index:2;bottom:4.2mm}
'''
def ph(i,cap,pos='50% 50%',w=1):
    return f'<figure class="ph" style="flex:{w}"><img src="{b64(f"cat03_{i}.jpg")}" style="object-position:{pos}" alt=""><figcaption>{cap}</figcaption></figure>'
def sec(top,h,n,title,tiles):
    return f'<div class="sec" style="top:{top}mm"><div class="lab"><b>{n}</b><span>{title}</span><i></i></div><div class="row" style="height:{h}mm">{"".join(tiles)}</div></div>'
def build(fname,num,tag,h1,sub,secs):
    body=f'<style>{PAL}</style><div class="vbar"></div><div class="head"><div><span class="tag">{tag}</span><h1>{h1}</h1></div><div class="sub">{sub}</div></div>{"".join(secs)}<div class="band"></div>'
    html=page('Catalogue aluminium',body,num).replace('Visuels d’inspiration','Visuels d’illustration')
    open(f'/home/user/calvin-home/{fname}.html','w').write(html)

build('page08_catalogue_aluminium','08','CATALOGUE · ALUMINIUM','Ouvertures <em>&amp; façades</em>','Baies, fenêtres,<br>volets et bardages',[
 sec(52,40,'01','Baies vitrées coulissantes',[ph(46,'Baie toute hauteur','40% 50%',1.25),ph(43,'Baie 3 vantaux'),ph(45,'Baie grand format')]),
 sec(106.4,38,'02','Fenêtres coulissantes &amp; ouvrantes',[ph(67,'Coulissant noir'),ph(47,'Coulissant 4 vantaux'),ph(66,'Avec moustiquaire'),ph(65,'Oscillo-battant bois'),ph(64,'Finition champagne')]),
 sec(158.8,40,'03','Façades &amp; bardage aluminium',[ph(60,'Habillage composite'),ph(44,'Bardage anthracite'),ph(58,'Auvent &amp; habillage'),ph(59,'Façade cintrée','30% 50%')]),
 sec(213.2,44,'04','Volets roulants &amp; modules vitrés',[ph(63,'Volet roulant'),ph(61,'Module vitré noir','40% 50%',1.2),ph(62,'Module vitré orange','40% 50%',1.2)]),
])
build('page09_catalogue_garde_corps','09','CATALOGUE · ALUMINIUM','Garde-corps <em>&amp; rampes</em>','Verre, inox<br>et aluminium',[
 sec(52,56,'05','Garde-corps en verre',[ph(41,'Balcon verre teinté'),ph(42,'Balcons filants'),ph(48,'Escalier · pinces'),ph(51,'Terrasse verre &amp; inox','50% 70%')]),
 sec(124,56,'06','Garde-corps &amp; rampes inox',[ph(56,'Inox &amp; verre','50% 60%',1.2),ph(52,'Poteaux carrés'),ph(50,'Pince de fixation'),ph(57,'Rampe d’entrée'),ph(55,'Rampe à lisses')]),
 sec(196,64,'07','Garde-corps &amp; rampes aluminium',[ph(40,'Rampe géométrique'),ph(53,'Balcon décoratif'),ph(49,'Rampe ornementale'),ph(54,'Cage d’escalier','50% 40%')]),
])
