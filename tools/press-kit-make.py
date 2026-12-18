import json,html,sys
R='/home/claude/gh-naoba'
P=json.load(open(R+'/src/content/press.json')); A=json.load(open(R+'/src/content/awards.json'))
S=json.load(open(R+'/src/content/site.json')); SH=json.load(open(R+'/src/content/shorts.json'))
e=html.escape
F='/home/claude/epk/node_modules/@fontsource'
ff=''
for fam,file,w,st in [('Jost','jost/files/jost-latin-300-normal',300,'normal'),('Jost','jost/files/jost-latin-400-normal',400,'normal'),('Jost','jost/files/jost-latin-500-normal',500,'normal'),
 ('Italiana','italiana/files/italiana-latin-400-normal',400,'normal'),('Fraunces','fraunces/files/fraunces-latin-300-normal',300,'normal'),('Fraunces','fraunces/files/fraunces-latin-400-normal',400,'normal'),('Fraunces','fraunces/files/fraunces-latin-300-italic',300,'italic'),('Fell','im-fell-english/files/im-fell-english-latin-400-italic',400,'italic')]:
    ff+=f"@font-face{{font-family:'{fam}';src:url('file://{F}/{file}.woff2');font-weight:{w};font-style:{st}}}\n"
bio=''.join(f'<p>{e(x.strip())}</p>' for x in P['bio_short'].split('\n') if x.strip())
awards=''.join(f'<li><b>{e(a["prize"])}</b><span>{e(a["org"])}</span></li>' for a in A['awards'])
press=''.join(f'<li><b>{e(a["outlet"])}</b><span class="d">{e(a["date"])}</span><em>{e(a["title"])}</em></li>' for a in P['articles'])
listen=''.join(f'<li><a href="{e(l["url"])}">{e(l["label"])}</a><span>{e(l["url"].replace("https://",""))}</span></li>' for l in P.get('listen',[]))
watch=''.join(f'<li><a href="{e(s["url"])}">{e(s["caption"])}</a></li>' for s in SH['items'])
stages=''.join(f'<li><b>{e(x["place"])}</b><span>{e(", ".join(v for v in [x.get("city"),x.get("country")] if v))}</span></li>' for x in P['performed'])
img=lambda f: f'file://{R}/public/press/{f}.jpg'
hl=A['highlight']
socials=[('Instagram','instagram'),('SoundCloud','soundcloud'),('Spotify','spotify'),('Bandcamp','bandcamp'),('YouTube','youtube'),('TikTok','tiktok')]
soc=''.join(f'<li><a href="{e(S[k])}">{n}</a><span>{e(S[k].replace("https://","").replace("www.",""))}</span></li>' for n,k in socials if S.get(k))
doc=f'''<!doctype html><html><head><meta charset="utf-8"><style>{ff}
@page{{size:A4;margin:0}}
*{{box-sizing:border-box}}
body{{margin:0;font-family:'Fraunces',Georgia,serif;font-weight:300}}
a{{color:inherit;text-decoration:none}}
.pg{{width:210mm;height:297mm;position:relative;overflow:hidden;page-break-after:always}}
.dark{{background:#0F2619;color:#EFE3C8}}
.cream{{background:#F3EDE1;color:#2a2418}}
.mono{{font-family:'Jost',sans-serif;font-weight:400;font-size:7.6pt;letter-spacing:.28em;text-transform:uppercase}}
h2{{font-family:'Italiana',serif;font-weight:400;font-size:25pt;margin:0 0 4mm;letter-spacing:.02em}}
.dark h2{{color:#E6C37F}} .cream h2{{color:#93702F}}
.hero{{height:142mm;background:url('{img("naoba-dj-candlelight")}') center 35%/cover;position:relative}}
.hero::after{{content:'';position:absolute;inset:0;background:linear-gradient(to bottom,rgba(15,38,25,.15),rgba(15,38,25,.1) 55%,#0F2619)}}
.logo{{text-align:center;margin-top:-10mm;position:relative;z-index:2}}
.logo img{{width:96mm}}
.p1 .tag{{text-align:center;font-family:'Fell',serif;font-style:italic;font-size:13pt;color:#E6C37F;margin:3mm 0 0}}
.p1 .kick{{text-align:center;color:#BC9855;margin:4mm 0 0}}
.bio{{padding:5mm 22mm 0;font-size:10pt;line-height:1.62;text-align:center}}
.bio p{{margin:0 0 3mm}}
.foot{{position:absolute;left:22mm;right:22mm;bottom:11mm;display:flex;justify-content:space-between;align-items:center;color:#BC9855}}
.inner{{padding:18mm 20mm 0}}
.cols{{display:grid;grid-template-columns:1fr 1fr;gap:0 12mm}}
ul{{list-style:none;margin:0;padding:0}}
.list li{{padding:2.1mm 0;border-top:.3mm solid rgba(147,112,47,.3);font-size:9.4pt;line-height:1.35}}
.list li b{{font-weight:400;display:block;font-size:10.4pt}}
.list li span{{font-family:'Jost',sans-serif;font-size:7.4pt;letter-spacing:.14em;text-transform:uppercase;opacity:.75}}
.hlbox{{display:flex;gap:7mm;align-items:center;border:.3mm solid #c9a55a;padding:5mm 6mm;margin:0 0 9mm}}
.hlbox img{{width:38mm}}
.hlbox .t{{font-family:'Italiana',serif;font-size:21pt;color:#93702F;line-height:1.1;margin:2mm 0}}
.press li em{{display:block;font-style:italic;font-size:9pt;opacity:.85;margin-top:.6mm}}
.press li .d{{margin-left:2mm}}
.press li b{{display:inline}}
.sec{{margin-top:8mm}}
.links li{{padding:2mm 0;border-top:.3mm solid rgba(147,112,47,.3)}}
.links a{{font-size:10.6pt;color:#93702F;text-decoration:underline;text-underline-offset:.8mm;text-decoration-thickness:.2mm}}
.links span{{display:block;font-family:'Jost',sans-serif;font-size:7pt;letter-spacing:.06em;opacity:.65}}
.strip{{display:grid;grid-template-columns:1fr 1fr 1fr;gap:3mm;padding:0 20mm;margin-top:8mm}}
.strip div{{height:52mm;background-size:cover;background-position:center 30%}}
.p3 .list li{{border-color:rgba(230,195,127,.22);padding:1.6mm 0}}
.p3 .list li b{{font-size:10pt}}
.book{{margin:8mm 20mm 0;border:.3mm solid rgba(230,195,127,.5);padding:6mm 7mm;display:grid;grid-template-columns:1fr 32mm;gap:7mm;align-items:center}}
.book p{{margin:0 0 3mm;font-size:10pt;line-height:1.55}}
.book .big{{font-family:'Italiana',serif;font-size:17pt;color:#E6C37F}}
.book img{{width:32mm;display:block}}
.book .soc li{{display:inline;font-family:'Jost',sans-serif;font-size:7.6pt;letter-spacing:.14em;text-transform:uppercase;color:#E6C37F;margin-right:4mm}}
.book .soc span{{display:none}}
</style></head><body>
<section class="pg dark p1">
 <div class="hero"></div><div class="logo"><img src="file://{R}/public/images/logo.webp"></div>
 <p class="mono kick">Press kit · Producer · DJ · Sound artist</p>
 <p class="tag">{e(S["tagline_1"])} {e(S["tagline_2"])} {e(S["tagline_3"])}</p>
 <div class="bio">{bio}</div>
 <div class="foot mono"><span>naobasounds.com</span><span>Tamara Montenegro</span></div>
</section>
<section class="pg cream">
 <div class="inner">
  <div class="hlbox"><img src="file://{R}/public{hl["image"][1:]}"><div><p class="mono" style="margin:0;color:#93702F">{e(hl["title"])}</p><p class="t">{e(hl["detail"])}</p></div></div>
  <div class="cols">
   <div><h2>Awards</h2><ul class="list">{awards}</ul></div>
   <div><h2>In the press</h2><ul class="list press">{press}</ul></div>
  </div>
  <div class="cols sec">
   <div><h2>Listen</h2><ul class="links">{listen}</ul></div>
   <div><h2>See NAOBA live</h2><ul class="links">{watch}</ul></div>
  </div>
 </div>
</section>
<section class="pg dark p3">
 <div class="inner"><h2>Where I have played</h2><ul class="list cols">{stages}</ul></div>
 <div class="strip"><div style="background-image:url('{img("naoba-live-circle")}')"></div><div style="background-image:url('{img("naoba-portrait-flowers")}')"></div><div style="background-image:url('{img("naoba-sound-ceremony")}')"></div></div>
 <div class="book">
  <div><p class="mono" style="color:#BC9855;margin-bottom:2mm">Booking</p><p class="big"><a href="https://naobasounds.com/contact.html">naobasounds.com/contact</a></p>
  <p>{e(P.get("booking_text",""))}</p>
  <p class="mono" style="color:#BC9855;margin:4mm 0 1mm">Photos, music and videos</p><p><a href="https://naobasounds.com/press.html" style="color:#E6C37F">naobasounds.com/press</a></p>
  <ul class="soc">{soc}</ul></div>
  <img src="file:///home/claude/epk/qr.png">
 </div>
</section>
</body></html>'''
open('/home/claude/epk/epk.html','w').write(doc)
