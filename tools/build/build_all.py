#!/usr/bin/env python3
"""Builds the whole Cheap Therapy site. Usage: LISTING_PRICE=19 python3 build_all.py <repo>"""
import html, json, os, shutil, sys

OUT = os.path.abspath(sys.argv[1])
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.argv = [sys.argv[0], OUT]
import build as b
b.OUT = OUT
import build_v2 as v2
import build_blog as blog

e = html.escape

# Map each concern page to the directory's concern names / filters.
TOPIC_FILTER = {
    "anxiety-therapy": dict(issue="Anxiety"), "depression-therapy": dict(issue="Depression"),
    "stress-burnout-therapy": dict(issue="Burnout"), "trauma-therapy": dict(issue="Trauma"),
    "grief-counselling": dict(issue="Grief and loss"), "adhd-therapy": dict(issue="ADHD"), "ocd-therapy": dict(issue="OCD"),
    "couples-therapy": dict(type="Couples"), "family-therapy": dict(type="Family"), "child-teen-therapy": dict(type="Teens"),
    "individual-therapy": dict(type="Individual"), "cbt-therapy": dict(issue="CBT"), "dbt-therapy": dict(issue="DBT"),
    "emdr-therapy": dict(issue="EMDR"), "affordable-online-therapy": dict(online=True), "therapy-without-insurance": dict(),
}

CITY_NOTES = {
    "Toronto": "Toronto has one of the largest and most diverse pools of therapists in Ontario, including many who work in languages other than English.",
    "Ottawa": "In Ottawa, many therapists offer sessions in both English and French, in person or online.",
    "Mississauga": "Mississauga clients often combine in-person options close to home with online sessions across the GTA.",
    "Brampton": "Brampton is home to many therapists who work with newcomer families and in South Asian languages.",
    "Hamilton": "Hamilton and the surrounding area have a growing number of therapists offering reduced-fee and supervised sessions.",
    "London": "In London, students and young adults often look for supervised therapists with lower fees.",
    "Kitchener-Waterloo": "Kitchener-Waterloo's student population means many people look for affordable, flexible and online options.",
    "Windsor": "In Windsor, online sessions widen your choice to therapists anywhere in Ontario.",
    "Barrie": "Barrie and Simcoe County clients can combine local in-person therapists with online sessions.",
    "Kingston": "In Kingston, online therapy can be a practical way to find a specialist with an opening.",
}


def topic(t):
    slug, title, concern, what = t[0], t[1], t[2], t[3]
    f = TOPIC_FILTER.get(slug, {})
    q = []
    if f.get("issue") and f["issue"] in v2.CONCERNS:
        q.append("issue=" + f["issue"].replace(" ", "+"))
    elif f.get("issue"):
        q.append("q=" + f["issue"])
    if f.get("type"):
        q.append("type=" + f["type"])
    if f.get("online"):
        q.append("online=1")
    more = "/therapists/" + ("?" + "&".join(q) if q else "")
    opts = dict(target="matches", more=more, limit=5, **f)
    body = f"""<section class="hero"><div class="wrap" style="padding-top:60px;padding-bottom:160px;display:flex;flex-wrap:wrap;gap:40px;align-items:center">
<div style="flex:999 1 520px;display:flex;flex-direction:column;gap:18px">
<p style="margin:0"><a href="/therapists/">Find a therapist</a> › {e(title.replace(' in Ontario', ''))}</p>
<h1 style="font-size:50px;max-width:860px">{e(title)}</h1>
<p class="muted" style="font-size:19px;margin:0;max-width:700px">Registered therapists offering low-cost or sliding-scale sessions for {e(what)}. Fees are shown on every profile, and you contact the therapist directly.</p>
<div class="chips"><a class="btn" href="{more}">See all therapists</a><a class="btn ghost" href="/#fees">How fees work</a></div></div>
<img class="illus" src="/assets/img/calm-sea.svg" alt="" style="flex:1 1 300px;max-width:400px"></div></section>
<section class="wrap" style="margin-top:-90px;position:relative;z-index:2"><h2 style="font-size:28px;margin-bottom:14px">Therapists who can help</h2>
<div id="matches" style="display:flex;flex-direction:column;gap:16px"><p class="muted">Loading…</p></div></section>
<section class="band"><div class="wrap prose">
<h2 style="font-size:30px;margin-bottom:12px">Finding affordable help</h2>
<p>Therapy fees in Ontario vary a lot. Many registered therapists keep a few reduced-fee spots, and therapists in supervised practice often charge less. Workplace and school benefit plans may also cover part of the cost, depending on the therapist's designation.</p>
<p>On Cheap Therapy every profile shows the fee range upfront, whether low-cost spots are open, and whether the therapist offers a free consultation, so you can compare before you reach out.</p>
<h2 style="font-size:30px;margin:28px 0 12px">Questions to ask in a first call</h2>
<ul><li>What is your experience working with {e(what)}?</li><li>What would sessions with you look like?</li><li>What is your fee, and do you have reduced-fee spots open?</li><li>Are you registered, or practising under supervision?</li></ul>
<p>More tips: <a href="/blog/questions-to-ask-in-a-free-therapy-consultation/">8 questions to ask in a free consultation</a>.</p>
<p class="tiny">This page is general information, not medical advice. If you are in crisis, call or text 9-8-8, or call 911 in an emergency.</p>
</div></section>"""
    js = f'<script src="/assets/directory.js?v=3"></script><script>CT.embed({json.dumps(opts)});</script>'
    b.page(slug, f"{title} | Cheap Therapy", f"Find registered Ontario therapists offering low-cost and sliding-scale sessions for {what}. Fees shown on every profile.", body, scripts=js)


def city(c):
    slug = b.city_slug(c)
    opts = dict(target="matches", city=c, more=f"/therapists/?city={c}", limit=6)
    others = "".join(f'<a class="chip" href="/therapists/ontario/{b.city_slug(o)}/">{o}</a>' for o in b.CITIES if o != c)
    topics = "".join(f'<a class="chip" href="/{t[0]}/">{e((lambda x: x[0].upper()+x[1:])(t[1].replace("Affordable ", "").replace(" in Ontario", "")))}</a>' for t in b.TOPICS[:10])
    body = f"""<section class="hero"><div class="wrap" style="padding-top:60px;padding-bottom:160px;display:flex;flex-wrap:wrap;gap:40px;align-items:center">
<div style="flex:999 1 520px;display:flex;flex-direction:column;gap:18px">
<p style="margin:0"><a href="/therapists/">Find a therapist</a> › Ontario › {c}</p>
<h1 style="font-size:50px">Affordable therapists in {c}, ON</h1>
<p class="muted" style="font-size:19px;margin:0;max-width:680px">Registered therapists in and around {c} with low-cost and sliding-scale sessions, plus online therapists who can see you from anywhere in Ontario. {e(CITY_NOTES.get(c, ''))}</p>
<div class="chips"><a class="btn" href="/therapists/?city={c}">Search {c}</a><a class="btn ghost" href="/therapists/?online=1">Online across Ontario</a></div></div>
<img class="illus" src="/assets/img/lighthouse.svg" alt="" style="flex:1 1 300px;max-width:400px"></div></section>
<section class="wrap" style="margin-top:-90px;position:relative;z-index:2"><h2 style="font-size:28px;margin-bottom:14px">Therapists in {c} and online</h2>
<div id="matches" style="display:flex;flex-direction:column;gap:16px"><p class="muted">Loading…</p></div></section>
<section class="band"><div class="wrap" style="display:flex;flex-direction:column;gap:16px">
<h2 style="font-size:28px">Popular concerns in {c}</h2><div class="chips">{topics}</div>
<h2 style="font-size:28px;margin-top:20px">Other cities</h2><div class="chips">{others}</div>
<div class="prose" style="margin-top:20px"><h2 style="font-size:28px;margin-bottom:10px">Paying less for therapy in {c}</h2>
<p>Ask therapists about sliding-scale spots, consider a supervised therapist, check your workplace or school benefits, and remember that online sessions let you see any Ontario therapist. Psychotherapy from regulated professionals in Ontario is HST-exempt.</p>
<p>Read more: <a href="/blog/how-to-find-affordable-therapy-in-ontario/">how to find affordable therapy in Ontario</a>.</p></div></div></section>"""
    js = f'<script src="/assets/directory.js?v=3"></script><script>CT.embed({json.dumps(opts)});</script>'
    b.page(f"therapists/ontario/{slug}", f"Affordable therapists in {c}, ON | Cheap Therapy",
           f"Find registered therapists in {c}, Ontario with low-cost and sliding-scale sessions. Fees shown upfront, free to search.", body, scripts=js)


def ontario_index():
    cards = "".join(f'<a class="card tile" href="/therapists/ontario/{b.city_slug(c)}/">Therapists in {c}</a>' for c in b.CITIES)
    body = f"""<section class="hero"><div class="wrap" style="padding-top:60px;padding-bottom:150px"><h1 style="font-size:48px">Affordable therapists across Ontario</h1>
<p class="muted" style="font-size:19px;max-width:680px;margin:14px 0 0">Choose a city, or see therapists who offer online sessions anywhere in the province.</p></div></section>
<section class="wrap" style="margin-top:-80px;position:relative;z-index:2;padding-bottom:64px"><div class="grid">{cards}<a class="card tile" href="/therapists/?online=1">Online, anywhere in Ontario</a></div></section>"""
    b.page("therapists/ontario", "Affordable therapists in Ontario by city | Cheap Therapy", "Browse affordable, registered therapists by Ontario city, or find online therapy anywhere in Ontario.", body)


def not_found():
    body = """<section class="hero"><div class="wrap" style="padding-top:80px;padding-bottom:180px;text-align:center;display:flex;flex-direction:column;gap:18px;align-items:center">
<img class="illus" src="/assets/img/calm-sea.svg" alt="" style="max-width:320px">
<h1 style="font-size:46px">This page drifted out to sea</h1><p class="muted" style="font-size:18px;margin:0">The page you're looking for doesn't exist or has moved.</p>
<div class="chips" style="justify-content:center"><a class="btn" href="/therapists/">Find a therapist</a><a class="btn ghost" href="/">Go home</a></div></div></section>"""
    b.page("_404tmp", "Page not found | Cheap Therapy", "Page not found.", body)
    shutil.move(os.path.join(OUT, "_404tmp", "index.html"), os.path.join(OUT, "404.html"))
    os.rmdir(os.path.join(OUT, "_404tmp"))
    s = open(os.path.join(OUT, "404.html")).read().replace('content="index,follow"', 'content="noindex,follow"')
    open(os.path.join(OUT, "404.html"), "w").write(s)


def profiles():
    """A static page per therapist at /therapist/<id>/ with its own title and description."""
    data = json.load(open(os.path.join(OUT, "data", "therapists.json")))
    for t in data:
        if t.get("active") is False:
            continue
        name = t.get("name", "Therapist")
        where = t.get("city") or "Online across Ontario"
        title = f"{name}, {t.get('designation', '')} in {where} | Cheap Therapy"
        desc = f"{t.get('summary', '')} Fees from ${t.get('feeLow')} per session. {t.get('designation', '')}, {where}."
        body = '<section class="hero" style="padding:0"><div class="wrap" style="padding-top:28px;padding-bottom:120px"><a href="/therapists/">← Back to results</a></div></section><div class="wrap" style="margin-top:-90px;position:relative;z-index:2;padding-bottom:64px" id="profile"><p class="muted">Loading…</p></div>'
        path = f"therapist/{t['id']}"
        b.page(path, title, desc, body, og_type="profile", scripts='<script src="/assets/directory.js?v=3"></script><script>CT.profile();</script>')
        if t.get("sample"):
            fp = os.path.join(OUT, path, "index.html")
            h = open(fp).read().replace('content="index,follow"', 'content="noindex,follow"', 1)
            open(fp, "w").write(h)


if __name__ == "__main__":
    os.makedirs(os.path.join(OUT, "data"), exist_ok=True)
    # Refresh sample profiles only while the directory has no real therapists.
    dp = os.path.join(OUT, "data", "therapists.json")
    try:
        cur = json.load(open(dp))
    except Exception:
        cur = []
    if all(t.get("sample") for t in cur):
        shutil.copy(os.path.join(HERE, "therapists.sample.json"), dp)
    for t in b.TOPICS:
        topic(t)
    b.build_simple()
    v2.home(); v2.search(); v2.profile(); v2.for_therapists()
    blog.index()
    for p in blog.POSTS:
        blog.article(p)
    for c in b.CITIES:
        city(c)
    ontario_index()
    not_found()
    profiles()
    blog.sitemap(OUT)
    # real (non-sample) therapist pages go in the sitemap
    _real = [t for t in json.load(open(os.path.join(OUT, 'data', 'therapists.json'))) if not t.get('sample') and t.get('active') is not False]
    # sitemap: add city pages
    sm = open(os.path.join(OUT, "sitemap.xml")).read()
    extra = "".join(f"  <url><loc>{b.SITE}/therapists/ontario/{b.city_slug(c)}/</loc><lastmod>{blog.DATE}</lastmod></url>\n" for c in b.CITIES)
    extra += f"  <url><loc>{b.SITE}/therapists/ontario/</loc><lastmod>{blog.DATE}</lastmod></url>\n"
    extra += "".join(f"  <url><loc>{b.SITE}/therapist/{t['id']}/</loc></url>\n" for t in _real)
    open(os.path.join(OUT, "sitemap.xml"), "w").write(sm.replace("</urlset>", extra + "</urlset>"))
    with open(os.path.join(OUT, "theme.css"), "w") as fh:
        fh.write(b.CSS.strip() + "\n")
    os.makedirs(os.path.join(OUT, "assets", "img"), exist_ok=True)
    shutil.copy(os.path.join(HERE, "directory.js"), os.path.join(OUT, "assets", "directory.js"))
    shutil.copy(os.path.join(HERE, "therapist-signup.js"), os.path.join(OUT, "functions", "api", "therapist-signup.js"))
    shutil.copy(os.path.join(HERE, "_middleware.js"), os.path.join(OUT, "functions", "_middleware.js"))
    print("built")
