# NAOBA press kit, "Music & Ecstatic Dance" edition (2 pages, A4).
# Run: python3 tools/press-kit-dance.py  -> public/files/NAOBA-Press-Kit-Ecstatic-Dance.pdf
import json, html, os, qrcode
from qrcode.image.styledpil import StyledPilImage
from qrcode.image.styles.moduledrawers.pil import CircleModuleDrawer, RoundedModuleDrawer
from qrcode.image.styles.colormasks import SolidFillColorMask
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
A = R + '/tools/press-kit-assets/'
FONTS = '/home/claude/epk/node_modules/@fontsource'
P = json.load(open(R+'/src/content/press.json')); SH = json.load(open(R+'/src/content/shorts.json'))
e = html.escape
q = qrcode.QRCode(error_correction=qrcode.constants.ERROR_CORRECT_M, box_size=20, border=1)
q.add_data('https://naobasounds.com/press.html'); q.make(fit=True)
q.make_image(image_factory=StyledPilImage, module_drawer=CircleModuleDrawer(), eye_drawer=RoundedModuleDrawer(radius_ratio=1),
             color_mask=SolidFillColorMask(back_color=(27,17,11), front_color=(230,195,127))).save(A+'qr-press.png')
ff = ''
for fam, f, w, st in [('Jost','jost/files/jost-latin-400-normal',400,'normal'),('Jost','jost/files/jost-latin-500-normal',500,'normal'),
    ('Italiana','italiana/files/italiana-latin-400-normal',400,'normal'),('Fraunces','fraunces/files/fraunces-latin-300-normal',300,'normal'),
    ('Fraunces','fraunces/files/fraunces-latin-300-italic',300,'italic'),('Fell','im-fell-english/files/im-fell-english-latin-400-italic',400,'italic')]:
    ff += f"@font-face{{font-family:'{fam}';src:url('file://{FONTS}/{f}.woff2');font-weight:{w};font-style:{st}}}\n"
img = lambda n: f"file://{A}{n}.jpg"
BIO = ("NAOBA is the sound of Tamara Montenegro, a Nicaraguan-German producer, DJ and sound artist. "
       "A dancer herself, she weaves ecstatic dance journeys that travel from slow organic downtempo to driving melodic bass: "
       "ancestral world music, Latin, afro-house, Balkan and Middle-Eastern grooves, shamanic chants and her own field recordings from the rainforest. "
       "Each set is a somatic story, soothing or activating the nervous system and returning dancers to a remembrance.")
TAGS = ['Ecstatic dance','Organic downtempo','Melodic bass','Afro-house','Latin','World fusion','Shamanic chants','Field recordings']
CRED = [('Latin Grammy','consideration 2026'),('NPR · BBC Radio 4','featured'),('Mixmag · GROOVE','featured'),('Manu Chao','collaboration 2024')]
venues = ' '.join(f"<span class=v><b>{e(v['place'])}</b> {e(', '.join(x for x in [v.get('city'), v.get('country')] if x and x not in v['place']))}{'' if k==len(P['performed'])-1 else ' <i>·</i>'}</span>" for k,v in enumerate(P['performed']))
listen = ''.join(f'<li><a href="{e(l["url"])}">{e(l["label"])}</a></li>' for l in P.get('listen', []))
watch = ''.join(f'<li><a href="{e(s["url"])}">{e(s["caption"])}</a></li>' for s in SH['items'])
covers = ''.join(f'<div style="background-image:url({img(c)})"></div>' for c in ['i-034','i-037','i-029','i-022','i-040','i-026','i-031','i-028'])
doc = f'''<!doctype html><html><head><meta charset="utf-8"><style>{ff}
@page{{size:A4;margin:0}} *{{box-sizing:border-box}}
body{{margin:0;font-family:'Fraunces',Georgia,serif;font-weight:300}}
a{{color:inherit;text-decoration:none}}
.pg{{width:210mm;height:297mm;position:relative;overflow:hidden;page-break-after:always}}
.mono{{font-family:'Jost',sans-serif;font-weight:500;font-size:7pt;letter-spacing:.3em;text-transform:uppercase}}
h2{{font-family:'Italiana',serif;font-weight:400;font-size:22pt;margin:0;letter-spacing:.03em;line-height:1}}
/* page 1 */
.p1{{background:radial-gradient(ellipse at 50% 55%,#3a2312 0%,#1B110B 70%);color:#F1E6D2}}
.hero{{height:118mm;background:url({img('i-015')}) 58% 30%/cover;position:relative}}
.hero::after{{content:'';position:absolute;inset:0;background:linear-gradient(to bottom,rgba(27,17,11,0) 45%,#1B110B 98%)}}
.logo{{text-align:center;margin-top:-8mm;position:relative;z-index:2}}
.logo img{{width:84mm}}
.kick{{text-align:center;color:#D9A55A;margin:2mm 0 0}}
.bio{{margin:4mm auto 0;width:158mm;text-align:center;font-size:10.4pt;line-height:1.6}}
.tags{{display:flex;flex-wrap:wrap;justify-content:center;gap:2mm;margin:4mm 18mm 0}}
.tags span{{font-family:'Jost',sans-serif;font-size:7pt;letter-spacing:.14em;text-transform:uppercase;border:.25mm solid rgba(230,195,127,.55);color:#E6C37F;padding:1.4mm 3mm;border-radius:10mm}}
.cred{{display:grid;grid-template-columns:repeat(4,1fr);margin:5mm 16mm 0;border-top:.25mm solid rgba(230,195,127,.35);border-bottom:.25mm solid rgba(230,195,127,.35)}}
.cred div{{text-align:center;padding:4mm 1mm}} .cred div+div{{border-left:.25mm solid rgba(230,195,127,.25)}}
.cred b{{display:block;font-family:'Italiana',serif;font-weight:400;font-size:13pt;color:#E6C37F}}
.cred span{{font-family:'Jost',sans-serif;font-size:6.4pt;letter-spacing:.2em;text-transform:uppercase;opacity:.75}}
.tri{{position:absolute;left:0;right:0;bottom:0;height:56mm;display:grid;grid-template-columns:1fr 1.25fr 1fr;gap:1.5mm}}
.tri div{{background-size:cover;background-position:center}}
/* page 2 */
.p2{{background:#F1E6D2;color:#2B1C10}}
.p2 h2{{color:#8A5A22}}
.p2 .mono{{color:#A8742F}}
.wrap{{padding:13mm 14mm 0}}
.posters{{display:grid;grid-template-columns:1fr 1fr 1fr 1.6fr;gap:2mm;height:62mm;margin-top:5mm}}
.posters div{{background-size:cover;background-position:center top}}
.posters .t{{background-position:center 30%}}
.venues{{margin-top:4mm;font-size:9.4pt;line-height:1.75;text-align:center}}
.venues b{{font-weight:400;color:#2B1C10}} .venues i{{color:#C08A3E;font-style:normal;margin:0 .8mm}}
.venues{{color:#6b5640}} .venues .v{{white-space:nowrap}}
.two{{display:grid;grid-template-columns:1.35fr 1fr;gap:9mm;margin-top:8mm}}
.covers{{display:grid;grid-template-columns:repeat(4,1fr);gap:1.6mm;margin-top:4mm}}
.covers div{{aspect-ratio:1;background-size:cover;background-position:center}}
ul{{list-style:none;margin:0;padding:0}}
.links li{{padding:1.9mm 0;border-bottom:.25mm solid rgba(138,90,34,.25);font-size:10.4pt}}
.links a{{color:#8A5A22}} .links a::before{{content:'▶';font-size:6pt;margin-right:2.5mm;position:relative;top:-.4mm}}
.book{{position:absolute;left:0;right:0;bottom:0;height:46mm;background:#1B110B;color:#F1E6D2;display:grid;grid-template-columns:1fr 30mm;gap:8mm;align-items:center;padding:0 16mm}}
.book h2{{color:#E6C37F;font-size:24pt}}
.book p{{margin:2.4mm 0 0;font-size:10pt;line-height:1.5}}
.book .mono{{color:#D9A55A}}
.side{{height:54mm;margin-top:6mm;background-size:cover;background-position:center}}
.book img{{width:30mm;display:block}}
</style></head><body>
<section class="pg p1">
 <div class="hero"></div><div class="logo"><img src="file://{R}/public/images/logo.webp"></div>
 <p class="mono kick">Press kit &nbsp;·&nbsp; Music &amp; ecstatic dance</p>
 <p class="bio">{e(BIO)}</p>
 <div class="tags">{''.join(f'<span>{e(t)}</span>' for t in TAGS)}</div>
 <div class="cred">{''.join(f'<div><b>{e(a)}</b><span>{e(b)}</span></div>' for a,b in CRED)}</div>
 <div class="tri"><div style="background-image:url({img('i-013')})"></div><div style="background-image:url({img('i-016')})"></div><div style="background-image:url({img('i-017')})"></div></div>
</section>
<section class="pg p2">
 <div class="wrap">
  <p class="mono" style="margin:0 0 2mm">Festivals, dance floors and communities</p><h2>Where NAOBA has played</h2>
  <div class="posters"><div style="background-image:url({img('i-005')})"></div><div style="background-image:url({img('i-006')})"></div><div style="background-image:url({img('i-007')})"></div><div class="t" style="background-image:url({img('i-014')})"></div></div>
  <p class="venues">{venues}</p>
  <div class="two">
   <div><p class="mono" style="margin:0 0 2mm">Releases, remixes and sets</p><h2>Listen</h2><div class="covers">{covers}</div><ul class="links" style="margin-top:3mm">{listen}</ul></div>
   <div><p class="mono" style="margin:0 0 2mm">Short films from the dance floor</p><h2>Watch</h2><ul class="links" style="margin-top:4mm">{watch}</ul><div class="side" style="background-image:url({img('i-010')})"></div></div>
  </div>
 </div>
 <div class="book">
  <div><p class="mono" style="margin:0">DJ sets · dance journeys · festivals</p><h2 style="margin-top:2.5mm">Book NAOBA</h2>
  <p><a href="mailto:naobamusic@proton.me">naobamusic@proton.me</a> &nbsp;·&nbsp; <a href="https://www.instagram.com/naobamusic">@naobamusic</a> &nbsp;·&nbsp; <a href="https://naobasounds.com">naobasounds.com</a></p>
  <p style="opacity:.75;font-size:9pt">Full press kit, high-res photos and tech rider: naobasounds.com/press</p></div>
  <img src="file://{A}qr-press.png">
 </div>
</section></body></html>'''
open('/tmp/epk-dance.html','w').write(doc)
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--allow-file-access-from-files'])
    pg = b.new_page(); pg.goto('file:///tmp/epk-dance.html'); pg.wait_for_timeout(1500)
    pg.pdf(path=R+'/public/files/NAOBA-Press-Kit-Ecstatic-Dance.pdf', format='A4', print_background=True, prefer_css_page_size=True)
    b.close()
print('ok')
