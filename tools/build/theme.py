"""Brand, stylesheet and page shell for cheaptherapy.ca. Everything visual that is shared lives here."""
import datetime, hashlib, html, json, os
e = html.escape
SITE = "https://cheaptherapy.ca"
HERE = os.path.dirname(os.path.abspath(__file__))
MARK = open(os.path.join(HERE, "img", "favicon.svg")).read().replace("<svg ", '<svg class="mark" aria-hidden="true" ')

CSS = """
@font-face{font-family:"Source Serif";src:url(/assets/fonts/source-serif.woff2) format("woff2");font-weight:200 900;font-display:swap}
@font-face{font-family:"Public Sans";src:url(/assets/fonts/public-sans.woff2) format("woff2");font-weight:100 900;font-display:swap}
:root{--pine:#0F2A52;--leaf:#1F5FD6;--tag:#FF9478;--sage:#DFECFC;--mist:#F5F9FE;--line:#CFDFF2;--muted:#475E80;--ink:#0F2A52;--sea:#1F5FD6;--deep:#0F2A52;--foam:#F5F9FE;
--display:"Source Serif",Georgia,serif;--body:"Public Sans",system-ui,-apple-system,"Segoe UI",sans-serif}
*{box-sizing:border-box}html{scroll-behavior:smooth;scroll-padding-top:90px}
body{margin:0;font:16.5px/1.6 var(--body);color:var(--ink);background:var(--mist)}
h1,h2,h3{font-family:var(--display);font-weight:600;line-height:1.15;margin:0;letter-spacing:-.012em;text-wrap:balance}
h3{font-weight:650;letter-spacing:-.01em;line-height:1.2}
a{color:var(--leaf);text-underline-offset:3px}a:hover{color:var(--pine)}
:focus-visible{outline:3px solid var(--pine);outline-offset:3px;border-radius:4px}
img,video{max-width:100%}
.wrap{max-width:1160px;margin:0 auto;padding:0 24px}
.crisis{background:var(--pine);color:#E6F0FC;font-size:15px;text-align:center;padding:8px 16px}.crisis a{white-space:nowrap;color:var(--tag);font-weight:700}
header.site{position:sticky;top:0;z-index:20;background:#fff;border-bottom:1px solid var(--line)}
header.site .wrap{display:flex;gap:20px;align-items:center;justify-content:space-between;min-height:72px}
.logo{display:inline-flex;align-items:center;gap:10px;text-decoration:none;color:var(--ink);font:650 24px/1 var(--display);letter-spacing:-.01em;white-space:nowrap}
.logo .mark{width:40px;height:40px;flex:none}
nav.main{display:flex;gap:26px;align-items:center;font-size:16px;font-weight:500}
nav.main a{text-decoration:none;color:var(--ink)}nav.main a:not(.btn):hover{text-decoration:underline;text-decoration-thickness:2px}
#menu{display:none}
.btn{display:inline-flex;align-items:center;justify-content:center;gap:8px;min-height:50px;padding:12px 24px;border-radius:6px;background:var(--leaf);color:#fff!important;text-decoration:none;font:600 17px/1.2 var(--body);border:0;cursor:pointer}
.btn:hover{background:var(--pine)}
.btn.ghost{background:transparent;color:var(--ink)!important;box-shadow:inset 0 0 0 2px var(--pine)}.btn.ghost:hover{background:#fff}
.btn.sun{background:var(--tag);color:var(--pine)!important}.btn.sun:hover{background:#FFAD97}.btn.navy{background:var(--pine)}.btn.navy:hover{background:#1A3D73}
.btn[disabled]{opacity:.6;cursor:not-allowed}
.pill{min-height:44px;padding:8px 15px;border-radius:8px;font:600 16px var(--body);cursor:pointer;border:1px solid #A3BEDF;background:#fff;color:var(--ink)}
.pill[aria-pressed=true]{background:var(--pine);border-color:var(--pine);color:#fff}
.muted{color:var(--muted)}.small{font-size:15px}.tiny{font-size:14px;color:var(--muted)}
.card{background:#fff;border:1px solid var(--line);border-radius:8px;padding:24px}
.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,300px),1fr));gap:18px}
section.band{padding:80px 0;position:relative}section.white{background:#fff}
.badge{display:inline-block;font-size:14px;font-weight:600;color:var(--pine);background:var(--sage);padding:4px 10px;border-radius:6px}
.badge.grey{background:#EAF2FC}.badge.sand{background:#FFE0D6}
label.field,p.field{display:flex;flex-direction:column;gap:6px;font-size:15px;font-weight:600}
input[type=text],input[type=email],input[type=tel],input[type=url],input[type=number],select,textarea{font:inherit;font-weight:400;font-size:17px;padding:11px 13px;min-height:50px;border:1px solid #7D9BC2;border-radius:6px;background:#fff;color:var(--ink);width:100%}
textarea{resize:vertical}
.hero{background:var(--sage);border-bottom:1px solid var(--line);position:relative;overflow:hidden}
.chips{display:flex;flex-wrap:wrap;gap:10px}
.chip{text-decoration:none;color:var(--ink);background:#fff;border:1px solid var(--line);border-radius:8px;padding:9px 15px;font-size:16px;font-weight:500}.chip:hover{border-color:var(--leaf);background:var(--sage)}
.tile{text-decoration:none;color:var(--ink);font:650 19px/1.3 var(--display);padding:20px 22px}.tile:hover{border-color:var(--leaf);color:var(--leaf)}
.trust{display:flex;flex-wrap:wrap;gap:8px 24px;justify-content:center;font-weight:600;font-size:16px}
.trust span{display:inline-flex;align-items:center;gap:8px}.trust span:before{content:"";width:16px;height:9px;border-left:3px solid var(--leaf);border-bottom:3px solid var(--leaf);transform:rotate(-45deg) translate(2px,-2px);width:12px;height:7px}
.icon{width:44px;height:44px;display:flex;align-items:center;justify-content:center;margin-bottom:12px;background:var(--sage);border-radius:6px}
/* fee choice in the search form */
.seg{border:0;padding:0;margin:0;display:flex;flex-wrap:wrap;gap:0;grid-column:1/-1}.seg legend{font-size:15px;font-weight:600;padding:0;margin-bottom:8px}
.seg label{flex:1 1 0;position:relative;text-align:center;border:1px solid #7D9BC2;margin-left:-1px;background:#fff;cursor:pointer;min-width:0}
.seg label:first-of-type{border-radius:8px 0 0 8px;margin-left:0}.seg label:last-of-type{border-radius:0 8px 8px 0}
.seg input{position:absolute;inset:0;opacity:0;margin:0;min-height:0;cursor:pointer}.seg span{display:block;padding:11px 4px;font-weight:600;font-size:17px;line-height:1.25}.seg small{display:block;font-weight:400;font-size:13.5px;color:var(--muted)}
.seg label:hover{background:var(--mist)}.seg label:has(input:checked){background:var(--pine);color:#fff;border-color:var(--pine);z-index:1}.seg label:has(input:checked) small{color:#D3E3F7}.seg label:has(input:focus-visible){outline:3px solid var(--leaf);outline-offset:2px;z-index:2}
.finder{display:grid;grid-template-columns:1.300fr 1fr auto;gap:14px;align-items:end;background:#fff;border-radius:8px;padding:20px}
.finder .btn{min-height:50px}
.facts{display:grid;grid-template-columns:repeat(4,1fr);gap:0 32px;margin:0;padding:34px 0}.facts div{border-left:3px solid var(--tag);padding-left:16px}.facts dt{font:600 19px/1.3 var(--display)}.facts dd{margin:4px 0 0;color:var(--muted);font-size:15.5px;line-height:1.5}
.record{background:#fff;border:1px solid var(--line);border-radius:8px;padding:0;overflow:hidden}.record header{background:var(--pine);color:#fff;padding:16px 24px;font-weight:600;display:flex;justify-content:space-between;gap:12px;flex-wrap:wrap}.record header span{font-weight:400;color:#D3E3F7}
.record dl{margin:0;padding:8px 24px 14px}.record dl div{display:grid;grid-template-columns:minmax(120px,38%) 1fr;gap:16px;padding:13px 0;border-bottom:1px solid var(--line)}.record dl div:last-child{border:0}.record dt{color:var(--muted)}.record dd{margin:0;font-weight:600}
.home .record dl div{padding:10px 0}@media(max-width:980px){.home .record{display:none}}
.ok:before{content:"";display:inline-block;width:12px;height:6px;border-left:3px solid var(--leaf);border-bottom:3px solid var(--leaf);transform:rotate(-45deg) translate(2px,-4px);margin-right:10px}
.plain{list-style:none;margin:0;padding:0}.plain li{padding:10px 0;border-bottom:1px solid var(--line)}
@media(max-width:980px){.facts{grid-template-columns:1fr 1fr;gap:24px 28px}}@media(max-width:520px){.facts{grid-template-columns:1fr}.seg{display:grid;grid-template-columns:repeat(3,1fr)}.seg legend{float:left;grid-column:1/-1}.seg label,.seg label:first-of-type,.seg label:last-of-type{border-radius:0;margin:0 -1px -1px 0}.record dl div{grid-template-columns:1fr;gap:2px}}
/* fee tag used on results, profiles and prices */
.pricetag{font:600 27px/1.1 var(--display);margin:0;color:var(--pine)}
.feebig{font:750 28px var(--display)}
.cols{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,300px),1fr));gap:38px 34px}
.cols h3{font-size:21px;margin-bottom:10px;padding-bottom:10px;border-bottom:2px solid var(--leaf)}
.cols ul{list-style:none;margin:0;padding:0}.cols li a{display:block;padding:5px 0;color:var(--ink);text-decoration:none}.cols li a:hover{text-decoration:underline}
.split{display:grid;grid-template-columns:1fr 1.250fr;gap:56px;align-items:center}
.split.flip{grid-template-columns:1.250fr 1fr}
.stack{display:flex;flex-direction:column;gap:18px}
.vid{margin:0}.vid video{display:block;width:100%;height:auto;aspect-ratio:16/9;border-radius:8px;background:var(--pine)}
.vid details{border:0;padding:10px 0 0}.vid summary{font-size:15px}
.ways{list-style:none;margin:0;padding:0}.ways li{display:grid;grid-template-columns:250px 1fr;gap:8px 30px;padding:22px 0;border-top:1px solid var(--line)}.ways h3{font-size:22px}.ways p{margin:0;color:var(--muted)}
.how{counter-reset:s;list-style:none;margin:0;padding:0}.how li{counter-increment:s;position:relative;padding:0 0 22px 54px}.how li:before{content:counter(s);position:absolute;left:0;top:0;width:36px;height:36px;border-radius:50%;background:var(--pine);color:#fff;font:600 17px/36px var(--body);text-align:center}.how h3{font-size:21px;padding-top:5px;margin-bottom:4px}.how p{margin:0;color:var(--muted)}
.yellow{background:var(--tag)}
.pine{background:var(--pine);color:#E6F0FC}.pine h2{color:#fff}.pine .muted,.pine .ways p{color:#BCD2EF}.pine .ways li{border-color:#2C4D82}.pine .ways h3{color:#fff}.pine a:not(.btn){color:var(--tag)}
.pine .btn.ghost{color:#fff!important;box-shadow:inset 0 0 0 2px #7FA6DC}.pine .btn.ghost:hover{background:#1A3D73}
.crumbs{font-size:15px;margin:0}.crumbs a{color:var(--ink)}
.help988{background:var(--pine);color:#fff;border-radius:8px;padding:24px 26px}.help988 h2{font-size:26px;margin-bottom:6px}.help988 p{margin:0 0 14px;color:#D3E3F7}.help988[hidden]{display:none}
.layout{display:flex;flex-wrap:wrap;gap:28px;align-items:flex-start;padding:32px 0 64px}
aside.filters{flex:1 1 270px;max-width:310px;position:sticky;top:90px;max-height:calc(100vh - 110px);overflow:auto}
aside.filters h2{font:600 15px var(--body);letter-spacing:0;margin-bottom:8px}
aside.filters .opt{display:flex;gap:10px;align-items:center;font-size:16px;margin:8px 0}
input[type=checkbox]{width:19px;height:19px;accent-color:var(--leaf);flex:none}
.results{flex:999 1 560px;min-width:0;display:flex;flex-direction:column;gap:16px}
.tcard{display:flex;flex-wrap:wrap;gap:20px}.tcard:hover{border-color:var(--leaf)}
.avatar{width:92px;height:92px;border-radius:8px;flex:0 0 auto;object-fit:cover;background:var(--sage);display:flex;align-items:center;justify-content:center;color:var(--leaf)}
.tcard .fee{flex:1 1 200px;display:flex;flex-direction:column;gap:8px;border-left:1px solid var(--line);padding-left:20px}
.sample{background:#fff;border:1px solid var(--line);border-left:4px solid var(--tag);color:var(--ink);border-radius:6px;padding:11px 15px;font-size:15px}
details{border-bottom:1px solid var(--line);padding:18px 0}summary{cursor:pointer;font-weight:600;font-size:18px}
.prose{max-width:760px}.prose p,.prose li{font-size:18px;line-height:1.65;color:#2A4266}.prose h2{margin-top:34px}.prose h2:first-child{margin-top:0}
.steps{display:flex;gap:8px;flex-wrap:wrap}.steps span{flex:1 1 60px;height:7px;border-radius:4px;background:var(--sage)}.steps span.on{background:var(--tag)}
fieldset{border:0;padding:0;margin:0;display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,230px),1fr));gap:16px}
.checks{display:flex;flex-wrap:wrap;gap:8px}
.checks label{display:inline-flex;align-items:center;gap:8px;border:1px solid #A3BEDF;border-radius:8px;padding:8px 12px;font-size:15px;background:#fff;cursor:pointer}
.checks label:has(input:checked){background:var(--sage);border-color:var(--leaf)}
.full{grid-column:1/-1}
.skip{position:absolute;left:-9999px;top:8px;z-index:50;background:#fff;padding:10px 14px}.skip:focus{left:12px}
.illus{width:100%;height:auto;display:block;border-radius:8px}
.plist{margin:0;padding-left:18px;color:var(--muted);columns:2 180px;column-gap:24px}.plist li{margin:2px 0;break-inside:avoid}
.prow{display:flex;justify-content:space-between;gap:12px;padding:8px 0;border-bottom:1px solid var(--line)}.prow:last-child{border-bottom:0}
footer.site{background:var(--pine);color:#BCD2EF;font-size:16px}
footer.site a{color:#E6F0FC}footer.site .logo{color:#fff}
footer.site .wrap{padding-top:60px;padding-bottom:40px}
.fcols{display:grid;grid-template-columns:1.400fr 1fr 1.200fr 1.200fr;gap:36px}
footer.site h2{font:650 18px var(--display);color:#fff;margin:0 0 12px;letter-spacing:0}
footer.site ul{list-style:none;margin:0;padding:0}footer.site li a{display:block;padding:4px 0;text-decoration:none}footer.site li a:hover{text-decoration:underline}
.fnote{margin:36px 0 0;padding-top:20px;border-top:1px solid #2C4D82;font-size:15px}
@media(max-width:980px){#menu{display:inline-flex;min-height:44px;padding:8px 16px}.js nav.main{display:none}nav.main{flex-wrap:wrap}.js nav.main.open{display:flex;flex-direction:column;align-items:stretch;gap:4px;position:absolute;left:0;right:0;top:100%;background:#fff;border-bottom:1px solid var(--line);padding:12px 24px 20px}nav.main.open a:not(.btn){padding:10px 0;font-size:19px}.split,.split.flip{grid-template-columns:1fr;gap:32px}.fcols{grid-template-columns:1fr 1fr}html:not(.js) #menu{display:none}}
@media(max-width:760px){h1{font-size:36px!important}h2{font-size:28px!important}.finder{grid-template-columns:1fr}.tcard .fee{border-left:0;padding-left:0}section.band{padding:56px 0}aside.filters{position:static;max-height:none;max-width:none}.ways li{grid-template-columns:1fr}.help988 h2{font-size:24px!important}}
@media(max-width:520px){.fcols{grid-template-columns:1fr}.logo{font-size:21px}}
@media(prefers-reduced-motion:reduce){*,*:before,*:after{animation:none!important;transition:none!important}html{scroll-behavior:auto}}
"""
VER = hashlib.md5(CSS.encode()).hexdigest()[:8]


def ld(obj):
    return '<script type="application/ld+json">' + json.dumps(obj, ensure_ascii=False).replace("</", "<\\/") + "</script>"


def crumbs(items):
    """items: [(name, path)]; returns visible trail + structured data."""
    trail = " › ".join(f'<a href="{p}">{e(n)}</a>' if i < len(items) - 1 else e(n) for i, (n, p) in enumerate(items))
    data = ld({"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": i + 1, "name": n, "item": SITE + p} for i, (n, p) in enumerate(items)]})
    return f'<nav class="crumbs" aria-label="Breadcrumb">{trail}</nav>{data}'


def faq(items):
    data = ld({"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in items]})
    return "".join(f'<details><summary>{e(q)}</summary><p class="muted">{e(a)}</p></details>' for q, a in items) + data


def video(key):
    v = json.load(open(os.path.join(HERE, "videos.json")))[key]
    data = ld({"@context": "https://schema.org", "@type": "VideoObject", "name": v["title"], "description": v["desc"],
               "thumbnailUrl": f"{SITE}/assets/video/{key}.jpg", "contentUrl": f"{SITE}/assets/video/{key}.mp4",
               "uploadDate": "2027-01-01T12:00:00-05:00", "duration": f"PT{v['seconds']}S", "transcript": " ".join(v["lines"])})
    text = "".join(f"<p class=\"small muted\">{e(l)}</p>" for l in v["lines"])
    return f"""<figure class="vid"><video controls playsinline preload="none" width="1920" height="1080" poster="/assets/video/{key}.jpg?v=5" aria-label="{e(v['title'])}"><source src="/assets/video/{key}.mp4?v=5" type="video/mp4"></video>
<figcaption><details><summary>Read the video as text</summary>{text}</details></figcaption></figure>{data}"""


def shell(b, path, title, desc, body, extra_head="", scripts="", og_type="website"):
    d = os.path.join(b.OUT, path)
    os.makedirs(d, exist_ok=True)
    url = SITE + "/" + (path.strip("/") + "/" if path.strip("/") else "")
    canon = "" if 'rel="canonical"' in extra_head or path == "_404tmp" else f'<link rel="canonical" href="{url}">'
    cities = "".join(f'<li><a href="/therapists/ontario/{b.city_slug(c)}/">{c}</a></li>' for c in b.CITIES)
    short = lambda t: (lambda x: x[0].upper() + x[1:])(t[1].replace("Affordable ", "").replace(" in Ontario", ""))
    topics = "".join(f'<li><a href="/{t[0]}/">{e(short(t))}</a></li>' for t in b.TOPICS)
    doc = f"""<!doctype html><html lang="en-CA"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(title)}</title><meta name="description" content="{e(desc)}"><meta name="robots" content="index,follow">{canon}
<meta property="og:type" content="{og_type}"><meta property="og:site_name" content="Cheap Therapy"><meta property="og:locale" content="en_CA"><meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(desc)}"><meta property="og:url" content="{url}"><meta property="og:image" content="{SITE}/assets/og.png"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="/assets/favicon.svg?v=5" type="image/svg+xml"><link rel="apple-touch-icon" href="/assets/icon-180.png?v=5"><meta name="theme-color" content="#0F2A52">
<link rel="preload" href="/assets/fonts/source-serif.woff2" as="font" type="font/woff2" crossorigin><link rel="preload" href="/assets/fonts/public-sans.woff2" as="font" type="font/woff2" crossorigin><link rel="stylesheet" href="/theme.css?v={VER}">{extra_head}<script>document.documentElement.className='js'</script></head><body>
<a class="skip" href="#main">Skip to content</a>
<div class="crisis">In crisis or thinking about suicide? Call or text <a href="tel:988">9-8-8</a> any time. In an emergency, call <a href="tel:911">911</a>.</div>
<header class="site"><div class="wrap"><a class="logo" href="/">{MARK}Cheap Therapy</a>
<button type="button" id="menu" class="btn ghost" aria-expanded="false" aria-controls="nav">Menu</button>
<nav class="main" id="nav" aria-label="Main"><a href="/therapists/">Find a therapist</a><a href="/find-help/">Free help</a><a href="/affordable-online-therapy/">Online therapy</a><a href="/blog/">Guides</a><a class="btn ghost" href="/for-therapists/">For therapists</a></nav></div></header>
<main id="main">{body}</main>
<footer class="site"><div class="wrap"><div class="fcols">
<div class="stack"><div class="logo">{MARK}Cheap Therapy</div><p style="margin:0;max-width:290px">A directory of registered therapists in Ontario, with the fee on every profile. Free for clients.</p><a class="btn sun" href="/therapists/" style="align-self:flex-start">Find a therapist</a></div>
<div><h2>By city</h2><ul>{cities}<li><a href="/therapists/ontario/">All of Ontario</a></li></ul></div>
<div><h2>By concern</h2><ul>{topics}</ul></div>
<div><h2>Good to know</h2><ul><li><a href="/find-help/">Free help plan</a></li><li><a href="/blog/how-much-does-therapy-cost-in-ontario/">Therapy costs in Ontario</a></li><li><a href="/blog/is-therapy-covered-by-ohip/">Is therapy covered by OHIP?</a></li><li><a href="/blog/">All guides</a></li><li><a href="/about/">About us</a></li><li><a href="/contact/">Contact</a></li><li><a href="/privacy/">Privacy</a></li><li><a href="/terms/">Terms</a></li></ul>
<h2 style="margin-top:22px">For therapists</h2><ul><li><a href="/for-therapists/">List your practice</a></li><li><a href="/for-therapists/#pricing">Pricing</a></li><li><a href="/blog/how-to-get-more-therapy-clients-in-ontario/">Getting more clients</a></li></ul></div></div>
<p class="fnote">Cheap Therapy is a directory. We do not provide therapy, are not a crisis service, and are not affiliated with any regulatory college. In an emergency call 911; for suicide crisis support call or text 9-8-8.<br>© {datetime.date.today().year} CheapTherapy.ca</p>
</div></footer><script>(function(){{var m=document.getElementById('menu'),n=document.getElementById('nav');m.onclick=function(){{m.setAttribute('aria-expanded',n.classList.toggle('open'))}};document.addEventListener('keydown',function(x){{if(x.key==='Escape'&&n.classList.contains('open')){{n.classList.remove('open');m.setAttribute('aria-expanded',false);m.focus()}}}})}})();</script>{scripts}</body></html>"""
    with open(os.path.join(d, "index.html"), "w") as f:
        f.write(doc)
