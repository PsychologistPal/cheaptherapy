#!/usr/bin/env python3
"""Cheap Therapy blog. Usage: python3 build_blog.py <repo>"""
import html, json, os, sys
sys.argv = [sys.argv[0], sys.argv[1]]
import build as b, glob, datetime
import theme

DATE = "2026-12-05"
DATE_H = "December 5, 2026"
SITE = "https://cheaptherapy.ca"

CTA = """<div class="card" style="margin:34px 0;padding:28px;background:#DCEBE3;display:flex;flex-wrap:wrap;gap:18px;align-items:center;justify-content:space-between">
<div style="max-width:520px"><h2 style="font-size:24px;margin-bottom:6px">Find affordable therapy in Ontario</h2><p class="muted" style="margin:0">Search registered therapists by concern and the most you can pay. Fees are on every profile, and it's free to use.</p></div>
<a class="btn" href="/therapists/">Find a therapist</a></div>"""
CTA_T = """<div class="card" style="margin:34px 0;padding:28px;background:#FFE9A8;display:flex;flex-wrap:wrap;gap:18px;align-items:center;justify-content:space-between">
<div style="max-width:520px"><h2 style="font-size:24px;margin-bottom:6px">List your practice on Cheap Therapy</h2><p class="muted" style="margin:0">Reach Ontarians who are actively looking for therapy and already know your fee. Flat monthly price, no commission.</p></div>
<a class="btn" href="/for-therapists/">Create my profile</a></div>"""

POSTS = [
 dict(slug="how-much-does-therapy-cost-in-ontario", tag="Costs", title="How much does therapy cost in Ontario?",
  desc="What private therapy usually costs in Ontario, why fees vary, and practical ways to pay less without giving up quality.",
  body="""<p>If you've started looking for a therapist in Ontario, you've probably noticed that prices vary a lot. Private therapy across Canada commonly costs somewhere between about $120 and $250 or more per session, and the number you see depends on who the therapist is, where they work and how they run their practice.</p>
<h2>What affects the price</h2>
<ul><li><strong>Designation and training.</strong> Psychologists usually charge the most. Registered Psychotherapists and Registered Social Workers are often somewhat lower.</li>
<li><strong>Experience.</strong> Therapists early in their careers, or practising under clinical supervision, often charge less while they build their caseload.</li>
<li><strong>Location and overhead.</strong> An office downtown costs more to run than a home office or online-only practice.</li>
<li><strong>Session type.</strong> Couples and family sessions usually cost more than individual sessions.</li></ul>
<h2>Ways to pay less</h2>
<p><strong>Ask about sliding scale.</strong> Many therapists keep a few reduced-fee spots based on income. It's a normal question to ask, and many people never do.</p>
<p><strong>Consider a supervised therapist.</strong> RP (Qualifying) therapists and graduate students work under an experienced clinical supervisor and often offer lower fees.</p>
<p><strong>Use your benefits.</strong> Many workplace and school plans cover a set amount of psychotherapy each year. Check which designations your plan covers before you book.</p>
<p><strong>Choose online sessions.</strong> Online-only therapists have lower overhead, and you can see anyone in Ontario, not just near you.</p>
<h2>Is there tax on therapy?</h2>
<p>Since June 20, 2024, psychotherapy provided by regulated practitioners, including Registered Psychotherapists in Ontario, is exempt from GST/HST. Psychologists' services were already exempt. In most cases, the fee a therapist quotes is the full amount you pay.</p>"""),
 dict(slug="how-to-find-affordable-therapy-in-ontario", tag="Guides", title="How to find affordable therapy in Ontario: a step-by-step guide",
  desc="A practical, step-by-step guide to finding a registered therapist in Ontario that fits your budget.",
  body="""<p>Finding a therapist you can afford can feel like a second job. Here's a simple way to approach it, step by step.</p>
<h2>1. Decide what you can spend</h2>
<p>Work out a realistic amount per session and how often you'd like to go. Weekly sessions at first, then every two weeks, is a common pattern. Knowing your number makes every other step easier.</p>
<h2>2. Check your benefits</h2>
<p>Look up whether your workplace, school or a partner's plan covers psychotherapy, how much per year, and which designations it accepts (for example Registered Psychotherapist, psychologist or social worker).</p>
<h2>3. Search by budget, not just by location</h2>
<p>On Cheap Therapy you can set the most you can pay per session and see only therapists whose fees fit. Add filters for your concern, language, age group or online sessions.</p>
<h2>4. Shortlist two or three people</h2>
<p>Read their profiles. Look for experience with what you're going through and an approach that sounds right to you. Check whether they have reduced-fee spots open.</p>
<h2>5. Book free consultations</h2>
<p>Many therapists offer a free 15-minute call. Use it to ask about fees, availability and how they work. Feeling comfortable with the person matters a great deal.</p>
<h2>6. Confirm the practical details</h2>
<p>Before your first session, confirm the fee, session length, how to pay, and their cancellation policy. Cancellations and rescheduling are arranged directly with your therapist.</p>"""),
 dict(slug="sliding-scale-therapy-explained", tag="Costs", title="Sliding scale therapy, explained",
  desc="What a sliding scale is, who offers it, how to ask for it, and what to expect.",
  body="""<p>A sliding scale is a reduced fee that a therapist offers based on a client's income or situation. Instead of one fixed price, the fee "slides" within a range.</p>
<h2>Who offers it</h2>
<p>Many private-practice therapists keep a limited number of sliding-scale spots. Some community agencies also use income-based fees. Because spots are limited, they can fill up, and therapists may open new ones over time.</p>
<h2>How to ask</h2>
<p>It's completely normal to ask. You might say: "Do you have any reduced-fee or sliding-scale spots available? My budget is about $X per session." Most therapists appreciate a direct question.</p>
<h2>Will I get a lower-quality service?</h2>
<p>No. A sliding-scale client sees the same therapist and gets the same care. The difference is only in the fee.</p>
<h2>How Cheap Therapy helps</h2>
<p>Therapists on Cheap Therapy show their fee range and how many low-cost spots are open right now, so you don't have to ask around to find out.</p>"""),
 dict(slug="psychotherapist-psychologist-social-worker-ontario", tag="Guides", title="Psychotherapist, psychologist or social worker? Choosing in Ontario",
  desc="The differences between Registered Psychotherapists, psychologists and social workers in Ontario, and how to choose.",
  body="""<p>In Ontario, several regulated professions can provide talk therapy. The titles can be confusing, so here's a plain-language overview.</p>
<h2>Registered Psychotherapist (RP)</h2>
<p>Regulated by the College of Registered Psychotherapists of Ontario (CRPO). RPs focus on talk therapy. "RP (Qualifying)" means a therapist who is completing supervised practice hours, often at a lower fee.</p>
<h2>Psychologist</h2>
<p>Regulated by the College of Psychologists and Behaviour Analysts of Ontario. Psychologists provide therapy and can also do formal psychological assessments and communicate diagnoses. Their fees are usually the highest.</p>
<h2>Registered Social Worker (RSW)</h2>
<p>Regulated by the Ontario College of Social Workers and Social Service Workers. Many social workers provide psychotherapy and often bring a strong focus on relationships, family and practical life circumstances.</p>
<h2>How to choose</h2>
<ul><li>If you need a formal assessment or diagnosis, look for a psychologist.</li>
<li>For ongoing talk therapy, all three professions can be a good fit; experience with your concern matters more than the title.</li>
<li>Check which designations your benefits plan covers.</li>
<li>Always confirm registration on the college's public register. Cheap Therapy does this for every listed therapist.</li></ul>"""),
 dict(slug="is-therapy-covered-by-ohip", tag="Costs", title="Is therapy covered by OHIP?",
  desc="What OHIP does and doesn't cover for therapy in Ontario, and other ways to get help paying.",
  body="""<p>This is one of the most common questions we hear. The short answer: therapy with a private-practice psychotherapist, psychologist or social worker is generally not covered by OHIP.</p>
<h2>What OHIP can cover</h2>
<p>OHIP covers services from physicians, so psychotherapy provided by a family doctor or psychiatrist is generally covered. Ontario also funds some publicly delivered mental health programs, which may have eligibility criteria and waitlists. Your family doctor can help you explore these.</p>
<h2>Other ways to pay less</h2>
<ul><li><strong>Workplace or school benefits</strong> often cover psychotherapy up to an annual amount.</li>
<li><strong>Employee assistance programs (EAPs)</strong> may offer a few free sessions.</li>
<li><strong>Sliding-scale and supervised therapists</strong> offer lower private fees.</li>
<li><strong>Tax credits:</strong> therapy costs may count toward the medical expense tax credit. Check with the CRA or a tax professional.</li></ul>
<p>If you're paying privately, Cheap Therapy lets you filter by the most you can afford per session.</p>"""),
 dict(slug="questions-to-ask-in-a-free-therapy-consultation", tag="Guides", title="8 questions to ask in a free therapy consultation",
  desc="Make the most of a free 15-minute consultation with these practical questions.",
  body="""<p>Many therapists offer a short free consultation before you book. It's your chance to see whether you'd feel comfortable working together. These questions can help.</p>
<ol><li>What experience do you have with what I'm going through?</li>
<li>How would you describe your approach, and what would sessions look like?</li>
<li>What is your fee, and do you have any reduced-fee spots?</li>
<li>Are you fully registered or practising under supervision? Who is your supervisor?</li>
<li>Is my benefits plan likely to cover your services?</li>
<li>How often would we meet, and for how long?</li>
<li>Do you offer online, phone or in-person sessions?</li>
<li>What is your cancellation policy?</li></ol>
<p>Afterwards, notice how you felt during the call. Feeling heard and respected is a good sign. It's fine to speak with two or three therapists before choosing.</p>"""),
 dict(slug="how-to-get-more-therapy-clients-in-ontario", tag="For therapists", title="How to get more therapy clients in Ontario (without breaking advertising rules)",
  desc="Practical, compliant ways for Ontario therapists to fill their caseload.", therapists=True,
  body="""<p>Whether you're newly registered, in supervised practice, or have open spots, filling a caseload takes steady, visible effort. Here are approaches that work, while respecting your college's advertising standards.</p>
<h2>Be specific about who you help</h2>
<p>A profile that says "I help adults with anxiety and big life changes, in English and Farsi" connects better than a long generic list. Only list areas you have verifiable training in.</p>
<h2>Show your fees clearly</h2>
<p>Many people never reach out because they assume they can't afford therapy. Listing your fees, and any sliding-scale spots, removes that barrier and brings inquiries from people who can afford your rate.</p>
<h2>Make contacting you easy</h2>
<p>An online booking link or a free 15-minute consultation lowers the barrier to the first conversation.</p>
<h2>Stay within the advertising rules</h2>
<p>Ontario's regulated professions restrict testimonials and misleading claims in advertising. Stick to factual, verifiable information about your training, approach and services.</p>
<h2>List where clients are looking</h2>
<p>Directories remain one of the main ways clients find therapists. Cheap Therapy is built for people looking for affordable care in Ontario, and lets them filter by the most they can pay.</p>"""),
 dict(slug="what-to-expect-in-your-first-therapy-session", tag="Guides", title="What to expect in your first therapy session",
  desc="A calm, practical walkthrough of a first therapy session in Ontario, from consent to next steps.",
  body="""<p>Feeling nervous before a first session is completely normal. Knowing what usually happens can make it easier.</p>
<h2>Before the session</h2>
<p>Most therapists send an intake form and a consent form. These cover your contact details, what brings you to therapy, the therapist's fees and cancellation policy, and how your information is kept private.</p>
<h2>During the first session</h2>
<p>The first session is mostly about getting to know each other. Your therapist will ask what's been going on, what you'd like to be different, and a bit about your background. You decide how much to share. It's fine to say "I'm not ready to talk about that yet."</p>
<p>Your therapist should also explain confidentiality, including the limited situations where they may be required to share information, such as a serious risk of harm.</p>
<h2>Questions you can ask</h2>
<ul><li>How do you usually work with what I'm going through?</li><li>How will we know if therapy is helping?</li><li>How often should we meet, and for how long?</li></ul>
<h2>After the session</h2>
<p>Notice how you felt. Did you feel heard and respected? A good fit matters. If it doesn't feel right after a session or two, it's okay to try someone else.</p>"""),
 dict(slug="online-vs-in-person-therapy", tag="Guides", title="Online or in-person therapy: which is right for you?",
  desc="The pros and cons of online and in-person therapy in Ontario, and how to choose.",
  body="""<p>Since online therapy became common, many Ontarians choose video or phone sessions. Both formats can work well. Here's how to decide.</p>
<h2>Why people choose online therapy</h2>
<ul><li><strong>More choice:</strong> you can see a registered therapist anywhere in Ontario, not just nearby.</li>
<li><strong>Often lower fees:</strong> online-only therapists have lower overhead.</li>
<li><strong>No travel:</strong> easier to fit around work, school or caregiving.</li></ul>
<h2>Why people choose in-person therapy</h2>
<ul><li>A separate, private space away from home.</li><li>Some people find it easier to open up face to face.</li><li>Fewer technology distractions.</li></ul>
<h2>Tips for online sessions</h2>
<p>Find a private spot, use headphones, and test your connection beforehand. If privacy at home is hard, some people take sessions from a parked car or a booked room.</p>
<p>On Cheap Therapy you can filter for online or in-person therapists, and many offer both.</p>"""),
]


# Extra posts live as JSON files in posts/ (one per article) so new ones can be added without editing this file.
# Fields: slug, tag, title, desc, body (HTML), date (YYYY-MM-DD), therapists (bool, optional).
_extra = []
for _f in glob.glob(os.path.join(os.path.dirname(os.path.abspath(__file__)), "posts", "*.json")):
    _extra.append(json.load(open(_f, encoding="utf-8")))
_extra.sort(key=lambda p: p.get("date", DATE), reverse=True)
POSTS = _extra + POSTS


def _human(d):
    return datetime.date.fromisoformat(d).strftime("%B %-d, %Y")


def article(p):
    cta = CTA_T if p.get("therapists") else CTA
    url = f"{SITE}/blog/{p['slug']}/"
    ld = json.dumps({"@context": "https://schema.org", "@type": "Article", "headline": p["title"], "description": p["desc"],
                     "datePublished": p.get("date", DATE), "author": {"@type": "Organization", "name": "Cheap Therapy"},
                     "publisher": {"@type": "Organization", "name": "Cheap Therapy"}, "mainEntityOfPage": url, "image": SITE + "/assets/og.png", "dateModified": p.get("date", DATE), "inLanguage": "en-CA"})
    same = [o for o in POSTS if o["slug"] != p["slug"] and bool(o.get("therapists")) == bool(p.get("therapists"))]
    others = (same + [o for o in POSTS if o["slug"] != p["slug"] and o not in same])[:3]
    rel = "".join(f'<a class="card tile" href="/blog/{o["slug"]}/">{html.escape(o["title"])}</a>' for o in others)
    body = f"""<section class="hero" style="--hb:{["#CFE8F7", "#FFD9CC", "#E2D8FB", "#CDECDD", "#FFE9A8", "#FBD5E3"][POSTS.index(p) % 6]}"><div class="wrap" style="max-width:860px;padding-top:44px;padding-bottom:52px">
{theme.crumbs([("Home", "/"), ("Guides", "/blog/"), (p["title"], f"/blog/{p['slug']}/")])}
<h1 style="font-size:50px;margin-top:18px">{html.escape(p['title'])}</h1>
<p class="muted" style="margin:14px 0 0;font-size:18px">{html.escape(p['desc'])}</p>
<p class="tiny" style="margin:12px 0 0">Cheap Therapy team · {_human(p.get("date", DATE))}</p></div></section>
<article class="wrap prose" style="max-width:808px;padding-top:48px">{p['body']}{cta}
<p class="tiny">This article is general information, not medical, legal or tax advice. If you are in crisis, call or text 9-8-8, or call 911 in an emergency.</p></article>
<section class="band"><div class="wrap" style="max-width:860px"><h2 style="font-size:26px;margin-bottom:14px">Keep reading</h2><div class="grid">{rel}</div></div></section>"""
    b.page(f"blog/{p['slug']}", f"{p['title']} | Cheap Therapy", p["desc"], body,
           extra_head=f'<link rel="canonical" href="{url}"><script type="application/ld+json">{ld}</script>')


def index():
    def cards(ps):
        return '<div class="grid">' + "".join(f"""<a class="card tile" href="/blog/{p['slug']}/" style="display:flex;flex-direction:column;gap:10px"><h3 style="font-size:22px">{html.escape(p['title'])}</h3><span class="muted" style="font:400 17px/1.5 var(--body)">{html.escape(p['desc'])}</span></a>""" for p in ps) + "</div>"
    body = f"""<section class="hero art" style="--hb:#FFD9CC;--art:url(/assets/img/life.svg)"><div class="wrap" style="padding-top:84px;padding-bottom:84px"><h1 style="font-size:54px">Plain guides to paying for therapy in Ontario</h1>
<p style="font-size:20px;max-width:640px;margin:16px 0 0">What it costs, what’s free, and what to ask before you book.</p></div></section>
<section class="band"><div class="wrap"><h2 style="font-size:34px;margin-bottom:20px">Finding and paying for therapy</h2>{cards([p for p in POSTS if not p.get("therapists")])}</div></section>
<section class="band white"><div class="wrap"><h2 style="font-size:34px;margin-bottom:20px">For therapists</h2>{cards([p for p in POSTS if p.get("therapists")])}</div></section>"""
    b.page("blog", "Guides to affordable therapy in Ontario | Cheap Therapy", "Guides to finding and paying for therapy in Ontario: costs, sliding scale, OHIP, benefits and choosing a therapist.", body)


LASTMOD = {f"/blog/{p['slug']}/": p.get("date", DATE) for p in POSTS}


def sitemap(out):
    urls = ["/", "/therapists/", "/for-therapists/", "/about/", "/contact/", "/privacy/", "/terms/", "/blog/"] + [f"/{t[0]}/" for t in b.TOPICS] + [f"/blog/{p['slug']}/" for p in POSTS]
    urls += ["/find-help/", "/therapists/ontario/"] + [f"/therapists/ontario/{b.city_slug(c)}/" for c in b.CITIES]
    for u in urls:
        if not u.startswith("/blog/") and u not in ("/privacy/", "/terms/", "/contact/"):
            LASTMOD[u] = "2027-01-01"
    LASTMOD["/blog/"] = "2027-01-01"
    xml = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + \
          "".join(f"  <url><loc>{SITE}{u}</loc><lastmod>{LASTMOD.get(u, DATE)}</lastmod></url>\n" for u in urls) + "</urlset>\n"
    open(os.path.join(out, "sitemap.xml"), "w").write(xml)
    open(os.path.join(out, "robots.txt"), "w").write(f"User-agent: *\nAllow: /\nDisallow: /api/\n\nSitemap: {SITE}/sitemap.xml\n")


if __name__ == "__main__":
    b.OUT = sys.argv[1]
    index()
    for p in POSTS:
        article(p)
    sitemap(b.OUT)
