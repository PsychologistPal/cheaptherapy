#!/usr/bin/env python3
"""Cheap Therapy v2 pages. Usage: LISTING_PRICE=39 python3 build_v2.py <repo>"""
import html, os, sys
sys.argv = [sys.argv[0], sys.argv[1]]
import build as b
from lists import *
import pages, theme

PRICE = os.environ.get("LISTING_PRICE", "39")
e = html.escape


def opts(items, first="Any"):
    return (f'<option value="">{first}</option>' if first else "") + "".join(f"<option>{e(i)}</option>" for i in items)


def checks(name, items):
    return '<div class="checks">' + "".join(
        f'<label><input type="checkbox" name="{name}" value="{e(i)}">{e(i)}</label>' for i in items) + "</div>"


def icon(path):
    return f'<div class="icon" aria-hidden="true"><svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="#1E6B57" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">{path}</svg></div>'


I_SEARCH = '<circle cx="11" cy="11" r="7"/><path d="m20 20-3.5-3.5"/>'
I_TAG = '<path d="M3 12V4h8l10 10-8 8z"/><circle cx="7.5" cy="7.5" r="1.5"/>'
I_CHAT = '<path d="M21 12a8 8 0 0 1-11.5 7.2L4 21l1.8-5.5A8 8 0 1 1 21 12z"/>'
I_SHIELD = '<path d="M12 3 4 6v6c0 5 3.5 8 8 9 4.5-1 8-4 8-9V6z"/><path d="m9 12 2 2 4-4"/>'
I_WAVE = '<path d="M2 12c2.5-3 5-3 7.5 0s5 3 7.5 0 3.5-2 5-1"/><path d="M2 17c2.5-3 5-3 7.5 0s5 3 7.5 0 3.5-2 5-1"/>'
I_HEART = '<path d="M12 20s-7-4.5-7-10a4 4 0 0 1 7-2.6A4 4 0 0 1 19 10c0 5.5-7 10-7 10z"/>'


def fee_pills():
    return "".join(f'<button type="button" class="pill" data-fee="{v}" aria-pressed="{"true" if v == 0 else "false"}">{l}</button>'
                   for v, l in [(40, "$40"), (60, "$60"), (80, "$80"), (100, "$100"), (0, "Any")])


def check(name, label):
    return f'<label class="opt"><input type="checkbox" name="{name}" value="1">{label}</label>'


def sel(name, label, items, first="Any"):
    return f'<label class="field" style="font-weight:500"><span class="tiny">{label}</span><select name="{name}">{opts(items, first)}</select></label>'


def search():
    body = f"""<section class="hero" style="padding:0;--hb:#FFCF4A"><div class="wrap" style="padding-top:44px;padding-bottom:40px">
<h1 id="count" style="font-size:48px">Find a therapist</h1><p class="muted" style="margin:8px 0 0">Registered Ontario therapists with low-cost and sliding-scale spots. Results are never ordered by payment.</p></div></section>
<div class="wrap"><div class="layout">
<aside class="filters card" aria-label="Filters"><form id="filters" style="display:flex;flex-direction:column;gap:16px">
<label class="field" style="font-weight:500"><span class="tiny">Keyword</span><input type="text" name="q" placeholder="Name, concern, approach…"></label>
<label class="field" style="font-weight:500"><span class="tiny">City</span><input type="text" name="city"></label>
<div><h2>Max per session</h2><div class="chips" id="fees">{fee_pills()}</div></div>
{sel("issue", "Concern", CONCERNS)}
{sel("approach", "Approach", APPROACHES)}
{sel("type", "Session type", SESSION_TYPES)}
<div><h2>Format</h2>{check("online", "Online")}{check("inperson", "In person")}</div>
<div><h2>Availability</h2>{check("open", "Low-cost spots open now")}{check("consult", "Free consultation")}{check("billing", "Direct billing to insurance")}</div>
{sel("age", "Age group", AGES)}
{sel("lang", "Language", LANGUAGES)}
{sel("gender", "Therapist gender", GENDERS)}
{sel("community", "Community", COMMUNITIES)}
{sel("faith", "Faith", FAITHS)}
{sel("designation", "Designation", DESIGNATIONS)}
{check("supervised", "Supervised (often lower fees)")}
<button type="reset" class="btn ghost" id="clear">Clear filters</button>
</form></aside>
<div class="results"><div class="card" style="display:flex;flex-wrap:wrap;gap:12px;justify-content:space-between;align-items:center;padding:14px 20px">
<p id="summary" class="small muted" style="margin:0">Loading…</p>
<label class="small muted" style="display:flex;gap:8px;align-items:center">Sort<select id="sort" style="width:auto"><option value="fee">Lowest fee</option><option value="open">Open spots first</option></select></label></div>
{pages.help988()}<div id="list" style="display:flex;flex-direction:column;gap:16px"></div></div></div></div>"""
    b.page("therapists", "Find an affordable therapist in Ontario | Cheap Therapy",
           "Search registered Ontario therapists by budget, concern, approach, language, age, city and online or in person.", body,
           scripts='<script src="/assets/directory.js?v=5"></script><script>CT.search();</script>')


def profile():
    body = '<section class="hero" style="padding:0"><div class="wrap" style="padding-top:22px;padding-bottom:22px"><a href="/therapists/">Back to all therapists</a></div></section><div class="wrap" style="padding-top:28px;padding-bottom:64px" id="profile"><p class="muted">Loading…</p></div>'
    b.page("therapist", "Therapist profile | Cheap Therapy", "A registered Ontario therapist offering reduced-fee sessions.", body,
           scripts='<script src="/assets/directory.js?v=5"></script><script>CT.profile();</script>')


def for_therapists():
    import json
    import build_blog as blog
    here = os.path.dirname(os.path.abspath(__file__))
    read = lambda n: open(os.path.join(here, n)).read()
    guides = "".join(f'<a class="card tile" href="/blog/{p["slug"]}/">{e(p["title"])}</a>' for p in blog.POSTS if p.get("therapists"))
    body = read("for-therapists.main.html").replace("{{VIDEO}}", theme.video("for-therapists")).replace("{{GUIDES}}", guides).replace("{{FAQ}}", theme.faq(json.loads(read("for-therapists.faq.json"))))
    b.page("for-therapists", "List your therapy practice in Ontario | Cheap Therapy",
           f"Get found by Ontario clients who search by price. First 50 therapists free for 6 months, then ${PRICE}/month. No commission, no referral fees.", body, scripts=read("for-therapists.script.html"))
