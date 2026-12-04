import pathlib,base64
A=pathlib.Path('/home/user/calvin-home/assets')
def b64(n,mime='image/jpeg'): return f"data:{mime};base64,"+base64.b64encode((A/n).read_bytes()).decode()
FONTS=pathlib.Path('/home/user/calvin-home/fonts/fonts.css').read_text()
F=' '
CSS=FONTS+'''
@page{size:A4;margin:0}
*{box-sizing:border-box;margin:0;padding:0}
html,body{background:#d9cfbf}
:root{--bg:#EFE5D3;--cream:#F6EEE0;--wood:#6B4A2E;--anth:#2E2B28;--bronze:#A27B4C;--line:#C9B59A;--muted:#6f6254}
.page{width:210mm;height:297mm;margin:0 auto;background:var(--bg);position:relative;overflow:hidden;font-family:'Jost',sans-serif;color:var(--anth)}
.vbar{position:absolute;top:0;width:1.2mm;height:22mm;background:var(--bronze)}
.big{font-family:'Cormorant Garamond',serif;font-variant-numeric:lining-nums;font-size:64pt;line-height:.8;color:var(--bronze);font-weight:400}
.tag{display:inline-block;font-size:6.2pt;letter-spacing:.26em;font-weight:500;color:var(--cream);background:var(--wood);padding:1.1mm 2.4mm}
h1{font-family:'Cormorant Garamond',serif;font-weight:500;font-size:25pt;line-height:1.06;color:var(--anth)}
h1 em{color:var(--wood)}
.rule{width:12mm;height:.5mm;background:var(--bronze);margin:4.5mm 0}
.lead{font-size:8pt;line-height:1.6;font-weight:300}
.quote{font-family:'Cormorant Garamond',serif;font-style:italic;font-size:13pt;line-height:1.3;color:var(--wood)}
.no{font-size:6.6pt;font-weight:500;letter-spacing:.08em;color:var(--cream);background:var(--wood);padding:1mm 1.8mm}
h4{font-family:'Cormorant Garamond',serif;font-weight:500;font-size:13.5pt;line-height:1.12;color:var(--anth)}
.r{width:9mm;height:.4mm;background:var(--bronze);margin:2.4mm 0}
.it p{font-size:7.6pt;line-height:1.55;font-weight:300}
.cap{font-size:6pt;letter-spacing:.12em;color:var(--muted);margin-top:1.8mm;text-transform:uppercase}
.foot{position:absolute;left:14mm;right:14mm;bottom:10mm;display:flex;justify-content:space-between;align-items:center;border-top:.3mm solid var(--line);padding-top:2.4mm;font-size:6pt;letter-spacing:.2em;color:var(--muted)}
.foot b{font-weight:500;color:var(--wood)}
.note{position:absolute;right:14mm;bottom:5.5mm;font-size:5pt;letter-spacing:.08em;color:#9a8670}
@media print{html,body{background:none}}
'''
def page(title,body,num):
    return f'''<!DOCTYPE html><html lang="fr"><head><meta charset="utf-8"><title>CALVIN HOME — {title}</title><style>{CSS}</style></head><body><section class="page">{body}
<div class="foot"><span><b>CALVIN HOME</b> — MENUISERIE · CONSTRUCTION · AMÉNAGEMENT · MOBILIER · DÉCORATION</span><span>{num}</span></div>
<div class="note">Visuels d’inspiration</div></section></body></html>'''
def items(lst):
    return "".join(f'<div class="it"><span class="no">{i+1:02d}</span><h4 style="margin-top:3.6mm">{t}</h4><div class="r"></div><p>{d}</p></div>' for i,(t,d) in enumerate(lst))
