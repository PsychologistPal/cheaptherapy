#!/usr/bin/env python3
"""Generates the Cheap Therapy directory site into the repo folder given as argv[1]."""
import html, json, os, shutil, sys

OUT = sys.argv[1]
LISTING_PRICE = os.environ.get("LISTING_PRICE", "")  # e.g. "29" -> "$29 / month"; empty = "Pricing announced soon"

CSS = """
@import url("https://fonts.googleapis.com/css2?family=Fraunces:opsz,wght@9..144,500;9..144,600&display=swap");
:root{--ink:#123049;--muted:#3E5A72;--soft:#5A7287;--sea:#1B5FAD;--deep:#0F3D66;--foam:#FBF8F2;--sand:#F3E9D8;--seafoam:#BFE3E0;--line:#DCE6EE}
*{box-sizing:border-box}html{scroll-behavior:smooth}
body{margin:0;font:16px/1.65 Inter,system-ui,-apple-system,"Segoe UI",sans-serif;color:var(--ink);background:var(--foam)}
h1,h2,h3{font-family:Fraunces,Georgia,serif;font-weight:600;line-height:1.12;margin:0;letter-spacing:-.01em}
h3{font-family:Inter,system-ui,sans-serif;font-weight:650;letter-spacing:0}
a{color:var(--sea)}a:hover{color:var(--deep)}
a:focus-visible,button:focus-visible,input:focus-visible,select:focus-visible,textarea:focus-visible,summary:focus-visible{outline:3px solid #E08A1E;outline-offset:3px}
.wrap{max-width:1200px;margin:0 auto;padding:0 24px}
.crisis{background:#FFF1DE;color:#6B3A00;font-size:14px;text-align:center;padding:8px 16px}
header.site{position:sticky;top:0;z-index:20;background:rgba(251,248,242,.86);backdrop-filter:saturate(1.4) blur(10px);-webkit-backdrop-filter:saturate(1.4) blur(10px);border-bottom:1px solid rgba(18,48,73,.08)}
header.site .wrap{display:flex;flex-wrap:wrap;gap:16px;align-items:center;justify-content:space-between;padding-top:12px;padding-bottom:12px}
.logo{display:flex;align-items:center;gap:10px;text-decoration:none;color:var(--ink);font:600 22px Fraunces,Georgia,serif}
.logo span.mark{width:36px;height:36px;border-radius:50%;background:radial-gradient(circle at 30% 30%,#6FB7E6,#1B5FAD 70%);display:flex;align-items:center;justify-content:center;box-shadow:0 4px 14px rgba(27,95,173,.35)}
nav.main{display:flex;flex-wrap:wrap;gap:22px;align-items:center;font-size:15px}
nav.main a{text-decoration:none;color:var(--ink)}nav.main a:hover{color:var(--sea)}
.btn{display:inline-flex;align-items:center;justify-content:center;gap:8px;min-height:48px;padding:12px 24px;border-radius:999px;background:linear-gradient(135deg,#2A78C8,#1B5FAD);color:#fff!important;text-decoration:none;font-weight:600;border:0;font-size:16px;cursor:pointer;box-shadow:0 8px 20px rgba(27,95,173,.25);transition:transform .2s,box-shadow .2s}
.btn:hover{transform:translateY(-1px);box-shadow:0 12px 26px rgba(27,95,173,.32)}
.btn.ghost{background:rgba(255,255,255,.85);color:var(--ink)!important;border:1px solid #C9D7E3;box-shadow:none}
.btn.ghost:hover{background:#fff}
.btn[disabled]{opacity:.6;cursor:not-allowed;transform:none}
.pill{min-height:44px;padding:9px 16px;border-radius:999px;font-size:15px;font-weight:600;cursor:pointer;border:1px solid #C9D7E3;background:#fff;color:var(--ink)}
.pill[aria-pressed=true]{background:var(--sea);border-color:var(--sea);color:#fff}
.muted{color:var(--muted)}.small{font-size:14px}.tiny{font-size:13px;color:var(--soft)}
.card{background:#fff;border:1px solid var(--line);border-radius:22px;padding:24px;box-shadow:0 2px 0 rgba(18,48,73,.02),0 14px 34px -22px rgba(18,48,73,.25)}
.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(250px,1fr));gap:18px}
section.band{padding:72px 0;position:relative}
section.white{background:#fff;border-top:0;border-bottom:0;position:relative}
section.white:before{content:"";position:absolute;left:0;right:0;top:-28px;height:30px;background:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 1440 30' preserveAspectRatio='none'%3E%3Cpath d='M0 30 C 240 0 480 0 720 15 S 1200 30 1440 8 V30Z' fill='%23ffffff'/%3E%3C/svg%3E") center/100% 100% no-repeat}
.badge{display:inline-block;font-size:13px;font-weight:600;color:#0F4E8C;background:#E1EEFA;padding:5px 11px;border-radius:999px}
.badge.grey{color:var(--ink);background:#EEF2F5}.badge.sand{color:#6B4A12;background:#F6EBD5}
label.field{display:flex;flex-direction:column;gap:6px;font-size:14px;font-weight:600}
input[type=text],input[type=email],input[type=tel],input[type=url],input[type=number],select,textarea{font:inherit;padding:11px 13px;border:1px solid #C9D7E3;border-radius:12px;background:#fff;color:var(--ink);width:100%}
textarea{resize:vertical}
footer.site{position:relative;margin-top:40px;background:linear-gradient(180deg,#14507F,#0C2F4F);color:#CFE0EE;font-size:14px}
footer.site:before{content:"";position:absolute;left:0;right:0;top:-38px;height:40px;background:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 1440 40' preserveAspectRatio='none'%3E%3Cpath d='M0 40 C 200 10 420 0 720 18 S 1180 38 1440 12 V40Z' fill='%2314507F'/%3E%3C/svg%3E") center/100% 100% no-repeat}
footer.site a{color:#E4EEF6}footer.site .logo{color:#fff}
footer.site .wrap{padding-top:40px;padding-bottom:40px;display:flex;flex-direction:column;gap:14px}
.hero{position:relative;overflow:hidden;background:radial-gradient(900px 380px at 82% 8%,rgba(255,226,178,.75),rgba(255,226,178,0) 62%),linear-gradient(180deg,#EAF5FC 0%,#D8EDF6 52%,#C3E3EE 100%)}
.hero:after{content:"";position:absolute;left:0;right:0;bottom:0;height:150px;pointer-events:none;
background:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 1440 150' preserveAspectRatio='none'%3E%3Cpath d='M0 70 C 180 40 360 40 540 62 S 900 96 1080 72 S 1320 40 1440 70 V150 H0Z' fill='%23A9D6E5' fill-opacity='.55'/%3E%3Cpath d='M0 96 C 240 72 420 80 640 98 S 1040 120 1240 98 S 1380 86 1440 96 V150 H0Z' fill='%237FBFD6' fill-opacity='.45'/%3E%3Cpath d='M0 124 C 260 110 520 112 760 124 S 1200 140 1440 124 V150 H0Z' fill='%23FBF8F2'/%3E%3C/svg%3E") 0 100%/1440px 150px repeat-x;animation:drift 38s linear infinite}
.hero>*{position:relative;z-index:1}
@keyframes drift{from{background-position:0 100%}to{background-position:1440px 100%}}
.searchbox{background:rgba(255,255,255,.92);border:1px solid rgba(255,255,255,.9);border-radius:28px;padding:14px;display:flex;flex-wrap:wrap;gap:12px;box-shadow:0 24px 50px -24px rgba(15,61,102,.45);text-align:left}
.searchbox label{flex:1 1 220px}
.chips{display:flex;flex-wrap:wrap;gap:10px}
.chip{text-decoration:none;color:var(--ink);background:#fff;border:1px solid var(--line);border-radius:999px;padding:10px 17px;font-size:15px;transition:border-color .15s,background .15s}
.chip:hover{border-color:var(--sea);background:#F2F8FD}
.tile{text-decoration:none;color:var(--ink);font-weight:600;display:flex;justify-content:space-between;align-items:center;gap:12px;transition:transform .2s,border-color .2s}
.tile:after{content:"\\2192";color:var(--sea)}.tile:hover{border-color:var(--sea);transform:translateY(-2px)}
.trust{display:flex;flex-wrap:wrap;gap:10px;justify-content:center}
.trust span{display:inline-flex;align-items:center;gap:8px;background:rgba(255,255,255,.75);border:1px solid rgba(255,255,255,.9);border-radius:999px;padding:8px 14px;font-size:14px;font-weight:600;color:var(--deep)}
.trust span:before{content:"";width:8px;height:8px;border-radius:50%;background:#3FA79E}
.icon{width:46px;height:46px;border-radius:14px;background:linear-gradient(135deg,#E3F1FA,#CFE9E6);display:flex;align-items:center;justify-content:center;margin-bottom:12px}
.layout{display:flex;flex-wrap:wrap;gap:28px;align-items:flex-start;padding:32px 0 64px}
aside.filters{flex:1 1 270px;max-width:320px;display:flex;flex-direction:column;gap:18px;position:sticky;top:84px;max-height:calc(100vh - 100px);overflow:auto}
aside.filters h2{font:650 15px Inter,system-ui,sans-serif;margin-bottom:8px}
aside.filters .opt{display:flex;gap:10px;align-items:center;font-size:15px;margin:6px 0}
aside.filters input[type=checkbox]{width:18px;height:18px;accent-color:#1B5FAD}
.results{flex:999 1 560px;min-width:0;display:flex;flex-direction:column;gap:16px}
.tcard{display:flex;flex-wrap:wrap;gap:20px;opacity:0;transform:translateY(14px);animation:rise .5s ease forwards;transition:box-shadow .2s,border-color .2s}
.tcard:hover{border-color:#A9C7E2;box-shadow:0 18px 40px -22px rgba(18,48,73,.4)}
@keyframes rise{to{opacity:1;transform:none}}
.avatar{width:92px;height:92px;border-radius:50%;flex:0 0 auto;object-fit:cover;background:radial-gradient(circle at 35% 30%,#F6EBD5,#CFE6EF 60%,#A9D3E3);display:flex;align-items:center;justify-content:center;color:#1B5FAD}
.tcard .fee{flex:1 1 200px;display:flex;flex-direction:column;gap:6px;border-left:1px solid #E8EEF3;padding-left:20px}
.feebig{font:600 28px Fraunces,Georgia,serif}
.sample{background:repeating-linear-gradient(135deg,#FFF8EC,#FFF8EC 10px,#FDF2DF 10px,#FDF2DF 20px);border:1px dashed #E3C891;color:#6B4A12;border-radius:14px;padding:10px 14px;font-size:14px}
details{border-bottom:1px solid var(--line);padding:16px 0}summary{cursor:pointer;font-weight:600;font-size:17px}
.prose{max-width:760px}.prose p,.prose li{font-size:17px;line-height:1.7;color:var(--muted)}
.steps{display:flex;gap:8px;flex-wrap:wrap}.steps span{flex:1 1 120px;height:6px;border-radius:6px;background:#E3EAF0}.steps span.on{background:linear-gradient(90deg,#3FA79E,#1B5FAD)}
fieldset{border:0;padding:0;margin:0;display:grid;grid-template-columns:repeat(auto-fit,minmax(230px,1fr));gap:16px}
.checks{display:flex;flex-wrap:wrap;gap:8px}
.checks label{display:inline-flex;align-items:center;gap:8px;border:1px solid #C9D7E3;border-radius:999px;padding:8px 13px;font-size:14px;background:#fff;cursor:pointer}
.checks input{accent-color:#1B5FAD}
.checks label:has(input:checked){background:#E1EEFA;border-color:#1B5FAD}
.full{grid-column:1/-1}
.skip{position:absolute;left:-9999px;top:8px;z-index:50;background:#fff;padding:10px 14px;border-radius:10px}.skip:focus{left:12px}
.fcols{display:grid;grid-template-columns:repeat(auto-fit,minmax(200px,1fr));gap:28px}
footer.site h2{font:650 14px Inter,system-ui,sans-serif;letter-spacing:.06em;text-transform:uppercase;color:#fff;margin:0 0 10px}
footer.site ul{list-style:none;margin:0;padding:0;display:flex;flex-direction:column;gap:6px}
footer.site ul a{text-decoration:none}footer.site ul a:hover{text-decoration:underline}
.fnote{margin:26px 0 0;padding-top:18px;border-top:1px solid rgba(255,255,255,.15);font-size:13px;color:#B9CCDD}
.illus{width:100%;height:auto;display:block}
.plist{margin:0;padding-left:18px;color:var(--muted);columns:2 180px;column-gap:24px}.plist li{margin:2px 0;break-inside:avoid}
.prow{display:flex;justify-content:space-between;gap:12px;padding:8px 0;border-bottom:1px solid #EEF2F5}.prow:last-child{border-bottom:0}
@media(max-width:820px){nav.main{gap:14px;font-size:14px;overflow-x:auto;flex-wrap:nowrap;width:100%;padding-bottom:4px}nav.main .btn{min-height:40px;padding:8px 14px;white-space:nowrap}nav.main a{white-space:nowrap}}
@media(max-width:700px){h1{font-size:40px!important}.tcard .fee{border-left:0;padding-left:0}section.band{padding:48px 0}aside.filters{position:static;max-height:none;max-width:none}}
@media(prefers-reduced-motion:reduce){*,*:before,*:after{animation:none!important;transition:none!important}.tcard{opacity:1;transform:none}}
"""

FONTS = '<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600&family=Space+Grotesk:wght@500;600;700&display=swap" rel="stylesheet">'
HEART = '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="2.2" stroke-linecap="round" aria-hidden="true"><path d="M12 21s-7-4.5-7-10a4 4 0 0 1 7-2.6A4 4 0 0 1 19 11c0 5.5-7 10-7 10z"/></svg>'

TOPICS = [
    # slug, page title, concern key, short description
    ("anxiety-therapy", "Affordable anxiety therapy in Ontario", "Anxiety", "worry, panic, social anxiety and health anxiety"),
    ("depression-therapy", "Affordable depression therapy in Ontario", "Depression", "low mood, loss of interest and feeling stuck"),
    ("stress-burnout-therapy", "Affordable stress and burnout counselling in Ontario", "Stress & burnout", "work stress, exhaustion and burnout"),
    ("trauma-therapy", "Affordable trauma and PTSD therapy in Ontario", "Trauma", "the effects of difficult or traumatic experiences"),
    ("grief-counselling", "Affordable grief counselling in Ontario", "Grief", "loss, bereavement and big endings"),
    ("adhd-therapy", "Affordable adult ADHD counselling in Ontario", "ADHD", "focus, organisation and day-to-day challenges linked to ADHD"),
    ("ocd-therapy", "Affordable OCD therapy in Ontario", "OCD", "intrusive thoughts and compulsions"),
    ("couples-therapy", "Affordable couples therapy in Ontario", "Relationships", "communication, conflict and connection", "Couples"),
    ("family-therapy", "Affordable family counselling in Ontario", "Family", "family conflict and changes", "Family"),
    ("child-teen-therapy", "Affordable child and teen therapy in Ontario", "Children & teens", "support for young people and their parents", "Teens"),
    ("individual-therapy", "Affordable individual therapy in Ontario", "", "one-on-one support for adults", "Individual"),
    ("cbt-therapy", "Affordable CBT in Ontario", "CBT", "cognitive behavioural therapy, a structured, skills-based approach"),
    ("dbt-therapy", "Affordable DBT-informed therapy in Ontario", "DBT", "DBT-informed skills for emotions and relationships"),
    ("emdr-therapy", "Affordable EMDR therapy in Ontario", "EMDR", "EMDR, an approach often used with trauma"),
    ("affordable-online-therapy", "Affordable online therapy in Ontario", "", "video or phone sessions from anywhere in Ontario", "", True),
    ("therapy-without-insurance", "Therapy without insurance in Ontario", "", "paying privately, with fees you can see before you reach out"),
]
APPROACH_KEYS = {"CBT", "DBT", "EMDR"}
CITIES = ["Toronto", "Ottawa", "Mississauga", "Brampton", "Hamilton", "London", "Kitchener-Waterloo", "Windsor", "Barrie", "Kingston"]


SITE = "https://cheaptherapy.ca"


def city_slug(c):
    return c.lower().replace(" ", "-")


def page(path, title, desc, body, extra_head="", scripts="", og_type="website"):
    d = os.path.join(OUT, path)
    os.makedirs(d, exist_ok=True)
    url = SITE + "/" + (path.strip("/") + "/" if path.strip("/") else "")
    canon = "" if 'rel="canonical"' in extra_head else f'<link rel="canonical" href="{url}">'
    cities = "".join(f'<li><a href="/therapists/ontario/{city_slug(c)}/">{c}</a></li>' for c in CITIES)
    topics = "".join(f'<li><a href="/{t[0]}/">{html.escape((lambda x: x[0].upper()+x[1:])(t[1].replace("Affordable ", "").replace(" in Ontario", "")))}</a></li>' for t in TOPICS[:12])
    doc = f"""<!doctype html><html lang="en-CA"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{html.escape(title)}</title><meta name="description" content="{html.escape(desc)}"><meta name="robots" content="index,follow">{canon}
<meta property="og:type" content="{og_type}"><meta property="og:site_name" content="Cheap Therapy"><meta property="og:title" content="{html.escape(title)}"><meta property="og:description" content="{html.escape(desc)}"><meta property="og:url" content="{url}"><meta property="og:image" content="{SITE}/assets/og.png"><meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="/assets/favicon.svg" type="image/svg+xml"><link rel="apple-touch-icon" href="/assets/icon-180.png"><meta name="theme-color" content="#1B5FAD">
{FONTS}<link rel="stylesheet" href="/theme.css?v=3">{extra_head}</head><body>
<a class="skip" href="#main">Skip to content</a>
<div class="crisis">In crisis or thinking about suicide? Call or text <strong>9-8-8</strong> any time, or call 911 in an emergency.</div>
<header class="site"><div class="wrap"><a class="logo" href="/"><span class="mark">{HEART}</span>Cheap Therapy</a>
<nav class="main" aria-label="Main"><a href="/find-help/">Free help</a><a href="/therapists/">Find a therapist</a><a href="/therapists/?online=1">Online therapy</a><a href="/blog/">Guides</a><a href="/#fees">How fees work</a><a class="btn ghost" href="/for-therapists/">For therapists</a></nav></div></header>
<main id="main">{body}</main>
<footer class="site"><div class="wrap">
<div class="fcols">
<div><div class="logo" style="color:#fff;margin-bottom:12px"><span class="mark">{HEART}</span>Cheap Therapy</div>
<p style="margin:0 0 14px">A directory of registered therapists in Ontario with prices shown upfront. Free for clients.</p>
<a class="btn ghost" href="/therapists/" style="min-height:42px;padding:9px 18px">Find a therapist</a></div>
<div><h2>Therapists by city</h2><ul>{cities}<li><a href="/therapists/?online=1">Online, all Ontario</a></li></ul></div>
<div><h2>By concern</h2><ul>{topics}</ul></div>
<div><h2>Resources</h2><ul><li><a href="/find-help/">Free help plan</a></li><li><a href="/blog/">Guides and articles</a></li><li><a href="/blog/how-much-does-therapy-cost-in-ontario/">Therapy costs in Ontario</a></li><li><a href="/blog/is-therapy-covered-by-ohip/">Is therapy covered by OHIP?</a></li><li><a href="/about/">About us</a></li><li><a href="/contact/">Contact</a></li><li><a href="/privacy/">Privacy</a></li><li><a href="/terms/">Terms</a></li></ul>
<h2 style="margin-top:18px">For therapists</h2><ul><li><a href="/for-therapists/">List your practice</a></li><li><a href="/for-therapists/#pricing">Pricing</a></li><li><a href="/blog/how-to-get-more-therapy-clients-in-ontario/">Getting more clients</a></li></ul></div>
</div>
<p class="fnote">Cheap Therapy is a directory. We do not provide therapy, are not a crisis service, and are not affiliated with any regulatory college. In an emergency call 911; for suicide crisis support call or text 9-8-8.<br>© 2026 CheapTherapy.ca</p>
</div></footer>{scripts}</body></html>"""
    with open(os.path.join(d, "index.html"), "w") as f:
        f.write(doc)


def fee_pills(name="max"):
    out = []
    for v, lab in [(40, "$40"), (60, "$60"), (80, "$80"), (100, "$100"), (0, "Any")]:
        out.append(f'<button type="button" class="pill" data-fee="{v}" aria-pressed="{"true" if v == 0 else "false"}">{lab}</button>')
    return "".join(out)


def build_home():
    cities = "".join(f'<a class="chip" href="/therapists/?city={c}">{c}</a>' for c in CITIES)
    cities += '<a class="chip" href="/therapists/?online=1">Online, anywhere in Ontario</a>'
    popular = [("Online therapy under $60", "/therapists/?online=1&max=60"), ("Couples therapy under $100", "/therapists/?type=Couples&max=100"),
               ("Supervised therapists (lower fees)", "/therapists/?supervised=1"), ("Low-cost spots open now", "/therapists/?open=1"),
               ("Free consultation", "/therapists/?consult=1"), ("Therapy in Farsi, Arabic or Punjabi", "/therapists/")]
    pop = "".join(f'<a class="card tile" href="{h}">{t}</a>' for t, h in popular)
    concerns = "".join(f'<a class="chip" href="/{t[0]}/">{t[2] or t[1].replace("Affordable ","").replace(" in Ontario","")}</a>' for t in TOPICS if t[2])
    body = f"""
<section class="hero"><div class="wrap" style="max-width:1000px;padding-top:76px;padding-bottom:68px;display:flex;flex-direction:column;gap:22px;align-items:center;text-align:center">
<h1 style="font-size:58px">Affordable therapy in Ontario, with the price shown upfront.</h1>
<p class="muted" style="font-size:19px;max-width:680px;margin:0">Find registered therapists who offer low-cost and sliding-scale sessions. Filter by what you can actually pay.</p>
<form class="searchbox" action="/therapists/" method="get" style="width:100%">
<label class="field">What would you like help with?<input type="text" name="q" placeholder="Anxiety, grief, couples…"></label>
<label class="field">City<input type="text" name="city" placeholder="Toronto, or leave blank for online"></label>
<input type="hidden" name="max" id="maxfield" value="0">
<button class="btn" type="submit" style="align-self:flex-end">Search</button></form>
<div class="chips" style="justify-content:center;align-items:center" id="homefees"><span class="small" style="font-weight:600">Max per session:</span>{fee_pills()}</div>
</div></section>
<section class="band"><div class="wrap" style="display:flex;flex-direction:column;gap:22px"><h2 style="font-size:32px">Popular searches</h2><div class="grid">{pop}</div></div></section>
<section style="padding-bottom:64px"><div class="wrap" style="display:flex;flex-direction:column;gap:18px"><h2 style="font-size:32px">Browse by city</h2><div class="chips">{cities}</div>
<h2 style="font-size:32px;margin-top:24px">Browse by concern or approach</h2><div class="chips">{concerns}</div></div></section>
<section class="band white" id="fees"><div class="wrap" style="display:flex;flex-direction:column;gap:30px"><h2 style="font-size:36px">Three ways therapy gets cheaper</h2><div class="grid">
<div><h3 style="font-size:21px;margin-bottom:8px">Sliding scale</h3><p class="muted" style="margin:0">Many registered therapists keep some spots at a reduced rate based on income. Every profile here shows the range.</p></div>
<div><h3 style="font-size:21px;margin-bottom:8px">Supervised therapists</h3><p class="muted" style="margin:0">Newer therapists working under a clinical supervisor often charge less. Profiles say clearly who is supervised.</p></div>
<div><h3 style="font-size:21px;margin-bottom:8px">Your benefits</h3><p class="muted" style="margin:0">Workplace and school plans often cover psychotherapy. Check your plan, then filter by designation.</p></div></div></div></section>
<section class="band"><div class="wrap" style="display:flex;flex-direction:column;gap:24px"><h2 style="font-size:36px">Why search here</h2><div class="grid">
<div class="card"><h3 style="font-size:18px;margin-bottom:6px">Prices on every profile</h3><p class="muted" style="margin:0">No calling around to ask what it costs.</p></div>
<div class="card"><h3 style="font-size:18px;margin-bottom:6px">Filter by real budget</h3><p class="muted" style="margin:0">Set the most you can pay per session.</p></div>
<div class="card"><h3 style="font-size:18px;margin-bottom:6px">Open spots shown</h3><p class="muted" style="margin:0">See who is taking new clients at a reduced fee.</p></div>
<div class="card"><h3 style="font-size:18px;margin-bottom:6px">Registration verified</h3><p class="muted" style="margin:0">Every therapist is checked against their college's public register.</p></div></div></div></section>
<section style="background:#142B47;color:#fff"><div class="wrap" style="padding-top:52px;padding-bottom:52px;display:flex;flex-wrap:wrap;gap:24px;align-items:center;justify-content:space-between">
<div><h2 style="font-size:30px;margin-bottom:8px">Are you a therapist with reduced-fee spots?</h2><p style="margin:0;color:#C8D6EA;font-size:17px">List your practice where people look for affordable care.</p></div>
<a class="btn ghost" href="/for-therapists/">List your practice</a></div></section>"""
    js = """<script>
document.querySelectorAll('#homefees .pill').forEach(function(b){b.addEventListener('click',function(){
document.querySelectorAll('#homefees .pill').forEach(function(x){x.setAttribute('aria-pressed','false')});
b.setAttribute('aria-pressed','true');document.getElementById('maxfield').value=b.dataset.fee;});});
</script>"""
    page("", "Cheap Therapy | Affordable therapy in Ontario, with prices shown upfront",
         "Find registered therapists in Ontario who offer low-cost and sliding-scale sessions. Filter by city, concern, language and the most you can pay.", body, scripts=js)


def check(name, label, checked=False):
    return f'<label class="opt"><input type="checkbox" name="{name}" value="1"{" checked" if checked else ""}>{label}</label>'


def build_search():
    langs = "".join(f"<option>{l}</option>" for l in ["English", "French", "Farsi", "Arabic", "Punjabi", "Mandarin", "Cantonese", "Urdu", "Spanish", "Tamil"])
    body = f"""<div class="wrap"><div class="layout">
<aside class="filters card" aria-label="Filters"><form id="filters" style="display:flex;flex-direction:column;gap:20px">
<div><h2>Search</h2><label class="field" style="font-weight:500"><span class="tiny">Concern or approach</span><input type="text" name="q"></label>
<label class="field" style="font-weight:500;margin-top:10px"><span class="tiny">City</span><input type="text" name="city"></label></div>
<div><h2>Max per session</h2><div class="chips" id="fees">{fee_pills()}</div></div>
<div><h2>Format</h2>{check("online","Online")}{check("inperson","In person")}</div>
<div><h2>Availability</h2>{check("open","Low-cost spots open now")}{check("consult","Free consultation")}</div>
<div><h2>Session type</h2><select name="type" aria-label="Session type"><option value="">Any</option><option>Individual</option><option>Couples</option><option>Family</option><option>Teens</option></select></div>
<div><h2>Therapist</h2>{check("supervised","Supervised (often lower fees)")}
<select name="designation" aria-label="Designation" style="margin-top:8px;width:100%"><option value="">Any designation</option><option>Registered Psychotherapist</option><option>Registered Psychotherapist (Qualifying)</option><option>Psychologist</option><option>Psychological Associate</option><option>Registered Social Worker</option></select>
<select name="lang" aria-label="Language" style="margin-top:8px;width:100%"><option value="">Any language</option>{langs}</select></div>
</form></aside>
<div class="results"><div style="display:flex;flex-wrap:wrap;gap:12px;justify-content:space-between;align-items:baseline">
<h1 id="count" style="font-size:28px">Find a therapist</h1>
<label class="small muted" style="display:flex;gap:8px;align-items:center">Sort<select id="sort"><option value="fee">Lowest fee</option><option value="open">Open spots first</option></select></label></div>
<p class="tiny" style="margin:0">Results are never ordered by payment. Every listed therapist's registration is verified.</p>
<div id="list" style="display:flex;flex-direction:column;gap:16px"></div></div></div></div>"""
    page("therapists", "Find an affordable therapist in Ontario | Cheap Therapy",
         "Search registered Ontario therapists by budget, city, concern, language and online or in person.", body,
         scripts='<script src="/assets/directory.js"></script><script>CT.search();</script>')


def build_profile():
    body = '<div class="wrap" style="padding:32px 24px 64px" id="profile"><p class="muted">Loading…</p></div>'
    page("therapist", "Therapist profile | Cheap Therapy", "A registered Ontario therapist offering reduced-fee sessions.", body,
         scripts='<script src="/assets/directory.js"></script><script>CT.profile();</script>')


def build_for_therapists():
    price = f'${LISTING_PRICE} <span class="muted" style="font-size:17px;font-weight:500">/ month</span>' if LISTING_PRICE else 'Pricing announced soon'
    body = f"""
<section class="wrap" style="padding-top:68px;padding-bottom:60px;display:flex;flex-wrap:wrap;gap:44px;align-items:center">
<div style="flex:999 1 520px;display:flex;flex-direction:column;gap:20px">
<p style="margin:0;font-size:14px;font-weight:600;letter-spacing:.06em;text-transform:uppercase;color:#1B5FAD">For Ontario therapists with reduced-fee spots</p>
<h1 style="font-size:54px">Get listed where Ontarians look for affordable therapy.</h1>
<p class="muted" style="font-size:19px;margin:0;max-width:560px">People come to Cheap Therapy to find a therapist they can afford. List your practice, show your fees, and let them contact you directly.</p>
<div class="chips"><a class="btn" href="#join">List your practice</a><a class="btn ghost" href="#how">How it works</a></div>
<p class="tiny" style="margin:0">One flat monthly fee. No referral fees, no commission. Cancel anytime.</p></div>
<div class="card" style="flex:1 1 340px;display:flex;flex-direction:column;gap:12px;padding:28px">
<h2 style="font-size:20px">What clients see on your profile</h2>
<p class="muted" style="margin:0">Your fees and sliding-scale range · open low-cost spots · areas of practice · approaches · languages · online or in person · verified registration · free consultation</p>
<p class="muted" style="margin:0;border-top:1px solid #E6ECF3;padding-top:12px">What they filter by: <strong>the most they can pay per session</strong>, city, concern, language, session type, and supervised or fully registered.</p></div></section>
<section class="band white" id="how"><div class="wrap" style="display:flex;flex-direction:column;gap:30px"><h2 style="font-size:38px">How it works</h2><div class="grid">
<div><p style="margin:0 0 6px;font-weight:700;color:#1B5FAD">STEP 1</p><h3 style="font-size:21px;margin-bottom:8px">Send your details</h3><p class="muted" style="margin:0">Tell us your registration, location, fees and areas of practice you're trained in.</p></div>
<div><p style="margin:0 0 6px;font-weight:700;color:#1B5FAD">STEP 2</p><h3 style="font-size:21px;margin-bottom:8px">We verify and build your profile</h3><p class="muted" style="margin:0">We check your number on your college's public register and send your profile for your approval.</p></div>
<div><p style="margin:0 0 6px;font-weight:700;color:#1B5FAD">STEP 3</p><h3 style="font-size:21px;margin-bottom:8px">Clients contact you directly</h3><p class="muted" style="margin:0">People reach you by your own email, phone or booking link. You do your own intake and decide who's a fit.</p></div></div></div></section>
<section class="band"><div class="wrap" style="display:flex;flex-wrap:wrap;gap:40px">
<div style="flex:1 1 340px"><h2 style="font-size:38px;margin-bottom:12px">Built around Ontario's advertising rules</h2><p class="muted" style="margin:0;font-size:17px">Your listing is advertising, and you're responsible for it. The directory is set up to keep you on the right side of your college.</p></div>
<ul style="flex:999 1 480px;margin:0;padding:0;list-style:none;display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:18px;font-size:16px">
<li style="border-top:1px solid #C7D3E2;padding-top:12px"><strong>No testimonials or ratings.</strong> Profiles show facts, not reviews.</li>
<li style="border-top:1px solid #C7D3E2;padding-top:12px"><strong>No referral fees.</strong> One flat price, never a fee per client.</li>
<li style="border-top:1px solid #C7D3E2;padding-top:12px"><strong>Registered professionals only.</strong> Every listing is verified.</li>
<li style="border-top:1px solid #C7D3E2;padding-top:12px"><strong>Your intake, your call.</strong> We show options; we don't assign clients.</li></ul></div></section>
<section id="pricing" style="background:#142B47;color:#fff"><div class="wrap" style="padding-top:64px;padding-bottom:64px;display:flex;flex-wrap:wrap;gap:40px;align-items:center">
<div style="flex:1 1 340px"><h2 style="font-size:38px;margin-bottom:12px">One simple price</h2><p style="margin:0;color:#C8D6EA;font-size:17px">No contracts, no commission on your sessions. Clients pay you directly.</p></div>
<div class="card" style="flex:999 1 420px;color:#142B47;padding:30px;display:flex;flex-direction:column;gap:12px">
<h3 style="font-size:24px">Directory listing</h3><p style="margin:0;font:700 44px 'Space Grotesk',sans-serif">{price}</p>
<ul class="muted" style="margin:0;padding-left:20px;line-height:1.9"><li>Your profile in the Cheap Therapy directory</li><li>Shown in searches by city, concern, language and fee</li><li>Clients contact you directly</li><li>Update your fees and open spots anytime</li></ul>
<a class="btn" href="#join">List your practice</a></div></div></section>
<section class="wrap" style="max-width:860px;padding-top:64px;padding-bottom:40px"><h2 style="font-size:38px;margin-bottom:10px">Questions</h2>
<details><summary>Who can list?</summary><p class="muted">Registered professionals practising in Ontario, including those in supervised practice: Registered Psychotherapists, RP (Qualifying), psychologists, psychological associates and registered social workers.</p></details>
<details><summary>Do I have to offer low-cost sessions?</summary><p class="muted">Yes, at least some. You choose how many reduced-fee spots you offer and at what rate.</p></details>
<details><summary>Can you guarantee clients?</summary><p class="muted">No directory honestly can. You pay for the listing; people looking for affordable therapy can find and contact you.</p></details>
<details><summary>Do you handle client information?</summary><p class="muted">No. Clients contact you through your own channels, so their messages never pass through us.</p></details>
<details><summary>Can I cancel?</summary><p class="muted">Anytime. Your profile comes down at the end of the billing month.</p></details></section>
<section id="join" class="white" style="border-bottom:0"><div class="wrap" style="padding-top:64px;padding-bottom:80px;display:flex;flex-wrap:wrap;gap:40px;align-items:flex-start">
<div style="flex:1 1 340px"><h2 style="font-size:38px;margin-bottom:12px">List your practice</h2><p class="muted" style="margin:0;font-size:17px">Send your details. We'll verify your registration and get back to you with your profile and next steps.</p></div>
<form id="signup" class="card" style="flex:999 1 480px;background:#F5F7FA;display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:16px">
<label class="field">Full name<input type="text" name="name" required autocomplete="name"></label>
<label class="field">Email<input type="email" name="email" required autocomplete="email"></label>
<label class="field">College<select name="college" required><option value="">Choose…</option><option>CRPO</option><option>CPBAO (Psychologists and Behaviour Analysts)</option><option>OCSWSSW (Social Workers)</option><option>Other Ontario college</option></select></label>
<label class="field">Registration number<input type="text" name="registration" required></label>
<label class="field">City<input type="text" name="city" required></label>
<label class="field">Lowest fee you offer (per session)<input type="text" name="fee" placeholder="$" inputmode="decimal"></label>
<input type="text" name="website" tabindex="-1" autocomplete="off" aria-hidden="true" style="position:absolute;left:-9999px">
<button class="btn" type="submit" style="grid-column:1/-1">Send my details</button>
<p id="signupmsg" role="status" class="small" style="grid-column:1/-1;margin:0"></p></form></div></section>"""
    js = """<script>
document.getElementById('signup').addEventListener('submit',function(e){e.preventDefault();var f=e.target,m=document.getElementById('signupmsg'),b=f.querySelector('button');
b.disabled=true;m.textContent='Sending…';fetch('/api/therapist-signup',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify(Object.fromEntries(new FormData(f)))})
.then(function(r){if(!r.ok)throw 0;f.reset();m.style.color='#14477F';m.innerHTML='Thanks! We received your details. <strong>Last step:</strong> <a href="https://buy.stripe.com/7sYfZiebz2Cf8ty9Ds2B201">start your $39/month listing subscription</a>. Your profile goes live once we verify your registration.';})
.catch(function(){m.style.color='#9A2B1D';m.textContent='Sorry, something went wrong. Please try again later.';}).finally(function(){b.disabled=false;});});
</script>"""
    page("for-therapists", "List your practice | Cheap Therapy for Ontario therapists",
         "A directory listing for Ontario therapists who offer low-cost and sliding-scale sessions. Flat monthly fee, no referral fees.", body, scripts=js)


def build_topic(t):
    slug, title, concern, what = t[0], t[1], t[2], t[3]
    stype = t[4] if len(t) > 4 else ""
    online = len(t) > 5 and t[5]
    q = []
    if concern and concern not in ("Children & teens",):
        q.append("q=" + concern.replace("&", "%26").replace(" ", "+"))
    if stype:
        q.append("type=" + stype)
    if online:
        q.append("online=1")
    link = "/therapists/" + ("?" + "&".join(q) if q else "")
    body = f"""<section class="hero"><div class="wrap" style="padding-top:64px;padding-bottom:56px;display:flex;flex-direction:column;gap:18px">
<h1 style="font-size:50px;max-width:860px">{html.escape(title)}</h1>
<p class="muted" style="font-size:19px;margin:0;max-width:700px">Find registered therapists who offer low-cost or sliding-scale sessions for {html.escape(what)}, with fees shown on every profile.</p>
<div class="chips"><a class="btn" href="{link}">See therapists</a><a class="btn ghost" href="/#fees">How fees work</a></div></div></section>
<section class="band"><div class="wrap prose">
<h2 style="font-size:30px;margin-bottom:12px">Finding affordable help</h2>
<p>Therapy fees in Ontario vary a lot. Many registered therapists keep a few reduced-fee spots, and therapists in supervised practice often charge less. Workplace and school benefit plans may also cover part of the cost, depending on the therapist's designation.</p>
<p>On Cheap Therapy every profile shows the fee range upfront, whether low-cost spots are open, and whether the therapist offers a free consultation, so you can compare before you reach out.</p>
<h2 style="font-size:30px;margin:28px 0 12px">Questions to ask in a first call</h2>
<ul><li>What is your experience working with {html.escape(what)}?</li><li>What would sessions with you look like?</li><li>What is your fee, and do you have reduced-fee spots open?</li><li>Are you registered, or practising under supervision?</li></ul>
<p class="tiny">This page is general information, not medical advice. If you are in crisis, call or text 9-8-8, or call 911 in an emergency.</p>
</div></section>"""
    page(slug, f"{title} | Cheap Therapy", f"Find registered Ontario therapists offering low-cost and sliding-scale sessions for {what}. Fees shown on every profile.", body)


def build_simple():
    page("about", "About | Cheap Therapy", "Cheap Therapy is a directory of affordable therapy options in Ontario.",
         """<section class="band"><div class="wrap prose"><h1 style="font-size:46px;margin-bottom:18px">About Cheap Therapy</h1>
<p>Cheap Therapy is a directory that helps people in Ontario find registered therapists who offer low-cost and sliding-scale sessions.</p>
<p>We list therapists, show their fees upfront and verify their registration. We do not provide therapy ourselves, and therapists cannot pay to rank higher in search results.</p>
<p>Therapists pay a flat monthly fee to be listed. We never charge referral fees or take a share of session fees.</p>
<p><a class="btn" href="/therapists/">Find a therapist</a></p></div></section>""")
    page("contact", "Contact | Cheap Therapy", "Contact Cheap Therapy.",
         """<section class="band"><div class="wrap prose"><h1 style="font-size:46px;margin-bottom:18px">Contact</h1>
<p>To reach a therapist, use the contact details on their profile. We don't pass messages on to therapists.</p>
<p>For questions about the directory, email <a href="mailto:hello@cheaptherapy.ca">hello@cheaptherapy.ca</a>.</p>
<p>Therapists who want to be listed can send their details through the <a href="/for-therapists/#join">listing form</a>.</p>
<p>Please don't send us personal health information. We are not a crisis service: in an emergency call 911, and for suicide crisis support call or text 9-8-8.</p></div></section>""")
    page("privacy", "Privacy | Cheap Therapy", "How Cheap Therapy handles information.",
         """<section class="band"><div class="wrap prose"><h1 style="font-size:46px;margin-bottom:18px">Privacy</h1>
<p><strong>People searching for therapy.</strong> You don't need an account to search. We don't ask for health information, and when you contact a therapist you do so through their own email, phone or booking link, so your message doesn't pass through us.</p>
<p><strong>Therapists.</strong> When you send the listing form we keep the details you provide (name, email, college, registration number, city and fee) to verify your registration, build your profile and contact you about your listing. Your public profile shows only what you approve.</p>
<p><strong>Basic site data.</strong> Our hosting provider may process technical data such as IP addresses to deliver and protect the site.</p>
<p>To ask about or remove your information, email <a href="mailto:hello@cheaptherapy.ca">hello@cheaptherapy.ca</a>.</p></div></section>""")


def main():
    for t in TOPICS:
        build_topic(t)
    build_home(); build_search(); build_profile(); build_for_therapists(); build_simple()
    with open(os.path.join(OUT, "theme.css"), "w") as f:
        f.write(CSS.strip() + "\n")


if __name__ == "__main__":
    main()
