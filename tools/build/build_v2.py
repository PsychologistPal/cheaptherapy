#!/usr/bin/env python3
"""Cheap Therapy v2 pages. Usage: LISTING_PRICE=39 python3 build_v2.py <repo>"""
import html, os, sys
sys.argv = [sys.argv[0], sys.argv[1]]
import build as b
from lists import *

STRIPE = "https://buy.stripe.com/7sYfZiebz2Cf8ty9Ds2B201"
PRICE = os.environ.get("LISTING_PRICE", "39")
e = html.escape


def opts(items, first="Any"):
    return (f'<option value="">{first}</option>' if first else "") + "".join(f"<option>{e(i)}</option>" for i in items)


def checks(name, items):
    return '<div class="checks">' + "".join(
        f'<label><input type="checkbox" name="{name}" value="{e(i)}">{e(i)}</label>' for i in items) + "</div>"


def icon(path):
    return f'<div class="icon" aria-hidden="true"><svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="#1B5FAD" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">{path}</svg></div>'


I_SEARCH = '<circle cx="11" cy="11" r="7"/><path d="m20 20-3.5-3.5"/>'
I_TAG = '<path d="M3 12V4h8l10 10-8 8z"/><circle cx="7.5" cy="7.5" r="1.5"/>'
I_CHAT = '<path d="M21 12a8 8 0 0 1-11.5 7.2L4 21l1.8-5.5A8 8 0 1 1 21 12z"/>'
I_SHIELD = '<path d="M12 3 4 6v6c0 5 3.5 8 8 9 4.5-1 8-4 8-9V6z"/><path d="m9 12 2 2 4-4"/>'
I_WAVE = '<path d="M2 12c2.5-3 5-3 7.5 0s5 3 7.5 0 3.5-2 5-1"/><path d="M2 17c2.5-3 5-3 7.5 0s5 3 7.5 0 3.5-2 5-1"/>'
I_HEART = '<path d="M12 20s-7-4.5-7-10a4 4 0 0 1 7-2.6A4 4 0 0 1 19 10c0 5.5-7 10-7 10z"/>'


def fee_pills():
    return "".join(f'<button type="button" class="pill" data-fee="{v}" aria-pressed="{"true" if v == 0 else "false"}">{l}</button>'
                   for v, l in [(40, "$40"), (60, "$60"), (80, "$80"), (100, "$100"), (0, "Any")])


def home():
    concerns = "".join(f'<a class="chip" href="/therapists/?issue={e(c)}">{e(c)}</a>' for c in CONCERNS)
    cities = "".join(f'<a class="chip" href="/therapists/?city={c}">{c}</a>' for c in b.CITIES) + '<a class="chip" href="/therapists/?online=1">Online, anywhere in Ontario</a>'
    body = f"""
<section class="hero"><div class="wrap" style="max-width:1040px;padding-top:80px;padding-bottom:170px;display:flex;flex-direction:column;gap:22px;align-items:center;text-align:center">
<p style="margin:0;font-size:14px;font-weight:700;letter-spacing:.08em;text-transform:uppercase;color:#0F4E8C">Free for you · Fees shown upfront · Ontario</p>
<h1 style="font-size:62px;max-width:900px">Calm, affordable therapy, a few clicks away.</h1>
<p class="muted" style="font-size:19px;max-width:720px;margin:0">Find registered therapists with low-cost and sliding-scale spots for whatever you're going through: anxiety, depression, relationships, trauma, grief and much more. Every fee is on the profile, and you book directly with the therapist.</p>
<form class="searchbox" action="/therapists/" method="get" style="width:100%;margin-top:6px">
<label class="field">What would you like help with?<select name="issue">{opts(CONCERNS, "Anything / not sure")}</select></label>
<label class="field">City<input type="text" name="city" placeholder="Toronto, or blank for online"></label>
<input type="hidden" name="max" id="maxfield" value="0">
<button class="btn" type="submit" style="align-self:flex-end">Find a therapist</button></form>
<div class="chips" style="justify-content:center;align-items:center" id="homefees"><span class="small" style="font-weight:600;color:#0F3D66">Max per session:</span>{fee_pills()}</div>
<p style="margin:4px 0 0;font-size:18px">Can’t pay right now? <a href="/find-help/" style="font-weight:600">Get a free help plan in two minutes</a></p>
<div class="trust"><span>Free for clients</span><span>Prices shown upfront</span><span>No HST on psychotherapy</span><span>Book directly, no account</span></div>
</div></section>

<section class="band"><div class="wrap" style="display:flex;flex-wrap:wrap;gap:44px;align-items:center">
<img class="illus" src="/assets/img/beach-chairs.svg" alt="" style="flex:1 1 320px;max-width:460px;border-radius:36px;box-shadow:0 24px 50px -30px rgba(15,61,102,.5)">
<div style="flex:999 1 420px;display:flex;flex-direction:column;gap:16px">
<h2 style="font-size:40px">Support that fits your life and your budget</h2>
<p class="muted" style="margin:0;font-size:18px">Therapy shouldn't depend on how much you earn. Cheap Therapy brings together registered Ontario therapists who keep spots at lower fees, so you can find someone qualified, kind and affordable without calling around.</p>
<div class="grid" style="gap:12px"><div class="card" style="padding:16px"><strong style="font:600 30px Fraunces,Georgia,serif;color:#0F4E8C">$0</strong><p class="tiny" style="margin:4px 0 0">to search and contact therapists</p></div>
<div class="card" style="padding:16px"><strong style="font:600 30px Fraunces,Georgia,serif;color:#0F4E8C">50+</strong><p class="tiny" style="margin:4px 0 0">concerns you can search by</p></div>
<div class="card" style="padding:16px"><strong style="font:600 30px Fraunces,Georgia,serif;color:#0F4E8C">0%</strong><p class="tiny" style="margin:4px 0 0">HST on psychotherapy</p></div></div></div></div></section>

<section class="band"><div class="wrap" style="display:flex;flex-direction:column;gap:28px">
<h2 style="font-size:40px;text-align:center">Getting started is simple</h2>
<div class="grid">
<div class="card">{icon(I_SEARCH)}<h3 style="font-size:19px;margin-bottom:6px">1. Search your way</h3><p class="muted" style="margin:0">Filter by concern, budget, language, age, approach, and online or in person.</p></div>
<div class="card">{icon(I_TAG)}<h3 style="font-size:19px;margin-bottom:6px">2. Compare honestly</h3><p class="muted" style="margin:0">Each profile shows the therapist's fees, open low-cost spots and verified registration.</p></div>
<div class="card">{icon(I_CHAT)}<h3 style="font-size:19px;margin-bottom:6px">3. Reach out directly</h3><p class="muted" style="margin:0">Email, call or book through the therapist's own link. No sign-up, no middleman, no fee to us.</p></div>
</div></div></section>

<section class="band white"><div class="wrap" style="display:flex;flex-direction:column;gap:18px">
<h2 style="font-size:36px">Whatever you're facing, there's help for it</h2>
<p class="muted" style="margin:0 0 6px;max-width:720px">Browse by concern. Therapists choose the areas they're trained in, so you find someone who knows your situation.</p>
<div class="chips">{concerns}</div>
<h2 style="font-size:30px;margin-top:30px">Browse by city</h2><div class="chips">{cities}</div>
</div></section>

<section class="band" id="fees"><div class="wrap" style="display:flex;flex-direction:column;gap:28px"><h2 style="font-size:38px;text-align:center">Why therapy here costs less</h2><div class="grid">
<div class="card">{icon(I_WAVE)}<h3 style="font-size:19px;margin-bottom:6px">Sliding scale spots</h3><p class="muted" style="margin:0">Registered therapists keep reduced-fee spots based on income, and list the range openly.</p></div>
<div class="card">{icon(I_HEART)}<h3 style="font-size:19px;margin-bottom:6px">Supervised therapists</h3><p class="muted" style="margin:0">Newer therapists working under a clinical supervisor often charge less. Profiles say who is supervised.</p></div>
<div class="card">{icon(I_TAG)}<h3 style="font-size:19px;margin-bottom:6px">No HST, no booking fee</h3><p class="muted" style="margin:0">Psychotherapy from regulated professionals in Ontario is HST-exempt, and we never charge clients anything.</p></div>
<div class="card">{icon(I_SHIELD)}<h3 style="font-size:19px;margin-bottom:6px">Use your benefits</h3><p class="muted" style="margin:0">Many workplace and school plans cover psychotherapy. Some therapists bill your insurer directly.</p></div>
</div></div></section>

<section class="band white"><div class="wrap" style="max-width:860px">
<h2 style="font-size:36px;margin-bottom:10px">Questions</h2>
<details><summary>Is Cheap Therapy free to use?</summary><p class="muted">Yes. Searching and contacting therapists is always free for clients. Therapists pay a small monthly fee to be listed.</p></details>
<details><summary>How do I book?</summary><p class="muted">Open a profile and contact the therapist by email, phone or their booking link. You arrange your first session directly with them.</p></details>
<details><summary>Do the prices include tax?</summary><p class="muted">Psychotherapy provided by regulated professionals in Ontario is exempt from HST, so in most cases the fee on the profile is what you pay. Confirm with the therapist when you book.</p></details>
<details><summary>How do I cancel or reschedule?</summary><p class="muted">With your therapist directly. Each therapist sets their own cancellation policy, so ask about it in your first conversation.</p></details>
<details><summary>Are the therapists real professionals?</summary><p class="muted">Every therapist is checked against their regulatory college's public register before their profile goes live.</p></details>
<details><summary>What if I need help right now?</summary><p class="muted">Therapists can't respond to emergencies. Call or text 9-8-8 any time, or call 911 if you are in danger.</p></details>
</div></section>

<section class="band"><div class="wrap" style="display:flex;flex-direction:column;gap:22px">
<div style="display:flex;flex-wrap:wrap;justify-content:space-between;align-items:baseline;gap:12px"><h2 style="font-size:34px">Guides from our blog</h2><a href="/blog/">All articles →</a></div>
<div class="grid"><a class="card tile" href="/blog/how-much-does-therapy-cost-in-ontario/">How much does therapy cost in Ontario?</a>
<a class="card tile" href="/blog/is-therapy-covered-by-ohip/">Is therapy covered by OHIP?</a>
<a class="card tile" href="/blog/sliding-scale-therapy-explained/">Sliding scale therapy, explained</a></div></div></section>
<section style="background:linear-gradient(135deg,#E8F4F2,#E4EEF8)"><div class="wrap" style="padding-top:60px;padding-bottom:60px;display:flex;flex-wrap:wrap;gap:24px;align-items:center;justify-content:space-between">
<div style="max-width:640px"><h2 style="font-size:34px;margin-bottom:8px">Are you a therapist with reduced-fee spots?</h2><p class="muted" style="margin:0;font-size:17px">Get listed for ${PRICE}/month. Refer a colleague and your next month is free.</p></div>
<a class="btn" href="/for-therapists/">List your practice</a></div></section>"""
    js = """<script>
document.querySelectorAll('#homefees .pill').forEach(function(b){b.addEventListener('click',function(){
document.querySelectorAll('#homefees .pill').forEach(function(x){x.setAttribute('aria-pressed','false')});
b.setAttribute('aria-pressed','true');document.getElementById('maxfield').value=b.dataset.fee;});});
</script>"""
    b.page("", "Cheap Therapy | Affordable therapy in Ontario, free to search",
           "Find registered Ontario therapists with low-cost and sliding-scale sessions for anxiety, depression, relationships, trauma and more. Fees shown upfront; book directly.", body, scripts=js)


def check(name, label):
    return f'<label class="opt"><input type="checkbox" name="{name}" value="1">{label}</label>'


def sel(name, label, items, first="Any"):
    return f'<label class="field" style="font-weight:500"><span class="tiny">{label}</span><select name="{name}">{opts(items, first)}</select></label>'


def search():
    body = f"""<section class="hero" style="padding:0"><div class="wrap" style="padding-top:40px;padding-bottom:120px">
<h1 id="count" style="font-size:42px">Find a therapist</h1><p class="muted" style="margin:8px 0 0">Registered Ontario therapists with low-cost and sliding-scale spots. Results are never ordered by payment.</p></div></section>
<div class="wrap" style="margin-top:-80px;position:relative;z-index:2"><div class="layout" style="padding-top:0">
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
<div id="list" style="display:flex;flex-direction:column;gap:16px"></div></div></div></div>"""
    b.page("therapists", "Find an affordable therapist in Ontario | Cheap Therapy",
           "Search registered Ontario therapists by budget, concern, approach, language, age, city and online or in person.", body,
           scripts='<script src="/assets/directory.js?v=3"></script><script>CT.search();</script>')


def profile():
    body = '<section class="hero" style="padding:0"><div class="wrap" style="padding-top:28px;padding-bottom:120px"><a href="/therapists/">← Back to results</a></div></section><div class="wrap" style="margin-top:-90px;position:relative;z-index:2;padding-bottom:64px" id="profile"><p class="muted">Loading…</p></div>'
    b.page("therapist", "Therapist profile | Cheap Therapy", "A registered Ontario therapist offering reduced-fee sessions.", body,
           scripts='<script src="/assets/directory.js?v=3"></script><script>CT.profile();</script>')


def therapist_guides():
    import build_blog as blog
    ps = [p for p in blog.POSTS if p.get("therapists")][:6]
    if not ps:
        return ""
    import html as _h
    tiles = "".join(f'<a class="card tile" href="/blog/{p["slug"]}/">{_h.escape(p["title"])}</a>' for p in ps)
    return f'<section class="band"><div class="wrap" style="max-width:1000px"><h2 style="font-size:32px;margin-bottom:14px">Guides for Ontario therapists</h2><div class="grid">{tiles}</div></div></section>'


def for_therapists():
    step_btns = lambda back, nxt: (('<button type="button" class="btn ghost" data-back>Back</button>' if back else '<span></span>') +
                                   (f'<button type="button" class="btn" data-next>{nxt}</button>' if nxt else '<button type="submit" class="btn">Submit my profile</button>'))
    body = f"""
<section class="hero"><div class="wrap" style="padding-top:72px;padding-bottom:170px;display:flex;flex-wrap:wrap;gap:44px;align-items:center">
<div style="flex:999 1 520px;display:flex;flex-direction:column;gap:20px">
<p style="margin:0;font-size:14px;font-weight:700;letter-spacing:.08em;text-transform:uppercase;color:#0F4E8C">For Ontario therapists</p>
<h1 style="font-size:56px">More clients, at half the price of the big directories.</h1>
<p class="muted" style="font-size:19px;margin:0;max-width:580px">New in practice, building a caseload, or just have open spots? Cheap Therapy sends you people who are actively looking and already know your fee. Keep 100% of what you charge, keep your own booking tools.</p>
<div class="chips"><a class="btn" href="#join">Create my profile</a><a class="btn ghost" href="#pricing">${PRICE}/month · see details</a></div></div>
<div class="card" style="flex:1 1 330px;display:flex;flex-direction:column;gap:12px;padding:28px">
<h2 style="font-size:22px">What you get</h2>
<p class="muted" style="margin:0">A full profile like the big directories: photo, personal statement, specialties, concerns, approaches, ages, languages, fees, sliding scale, formats, benefits and your contact links.</p>
<p class="muted" style="margin:0;border-top:1px solid #E8EEF3;padding-top:12px">Clients filter by <strong>the most they can pay</strong>, concern, language, age, approach, city and more.</p></div></div></section>

<section class="band"><div class="wrap" style="display:flex;flex-direction:column;gap:28px">
<h2 style="font-size:38px;text-align:center">Why therapists choose Cheap Therapy</h2><div class="grid">
<div class="card">{icon(I_TAG)}<h3 style="font-size:19px;margin-bottom:6px">Inquiries that fit your fee</h3><p class="muted" style="margin:0">Clients filter by the most they can pay before they contact you, so fewer consults end with "I can't afford that."</p></div>
<div class="card">{icon(I_HEART)}<h3 style="font-size:19px;margin-bottom:6px">Keep 100% of your fees</h3><p class="muted" style="margin:0">No commission and no per-session cut. Clients pay you directly at your own rates.</p></div>
<div class="card">{icon(I_WAVE)}<h3 style="font-size:19px;margin-bottom:6px">Half the cost of the big directories</h3><p class="muted" style="margin:0">${PRICE}/month. No contract, cancel anytime.</p></div>
<div class="card">{icon(I_SEARCH)}<h3 style="font-size:19px;margin-bottom:6px">Made for building a caseload</h3><p class="muted" style="margin:0">RP (Qualifying), new grads and supervised therapists are shown clearly, not buried behind senior clinicians.</p></div>
<div class="card">{icon(I_CHAT)}<h3 style="font-size:19px;margin-bottom:6px">We promote the directory</h3><p class="muted" style="margin:0">Ongoing articles, city and concern pages and ads aimed at people searching for affordable therapy in Ontario.</p></div>
<div class="card">{icon(I_SHIELD)}<h3 style="font-size:19px;margin-bottom:6px">Compliant by design</h3><p class="muted" style="margin:0">No testimonials, no ratings, no fee per client: built around Ontario colleges' advertising rules.</p></div>
</div>
<div class="card" style="padding:0;overflow-x:auto"><table style="width:100%;border-collapse:collapse;font-size:15px;min-width:620px">
<thead><tr style="background:#F2F7FB;text-align:left"><th style="padding:14px 18px"></th><th style="padding:14px 18px;color:#0F4E8C">Cheap Therapy</th><th style="padding:14px 18px">Typical large directory</th><th style="padding:14px 18px">Therapy apps</th></tr></thead>
<tbody>
<tr style="border-top:1px solid #E8EEF3"><td style="padding:12px 18px">Monthly cost</td><td style="padding:12px 18px;font-weight:600">${PRICE}</td><td style="padding:12px 18px">About double</td><td style="padding:12px 18px">Free to join</td></tr>
<tr style="border-top:1px solid #E8EEF3"><td style="padding:12px 18px">Your fee and your rates</td><td style="padding:12px 18px;font-weight:600">100% yours, you set them</td><td style="padding:12px 18px">100% yours</td><td style="padding:12px 18px">Platform sets pay</td></tr>
<tr style="border-top:1px solid #E8EEF3"><td style="padding:12px 18px">Clients filter by budget</td><td style="padding:12px 18px;font-weight:600">Yes, by max price</td><td style="padding:12px 18px">Limited</td><td style="padding:12px 18px">No</td></tr>
<tr style="border-top:1px solid #E8EEF3"><td style="padding:12px 18px">Clients are your own</td><td style="padding:12px 18px;font-weight:600">Yes</td><td style="padding:12px 18px">Yes</td><td style="padding:12px 18px">Belong to the platform</td></tr>
<tr style="border-top:1px solid #E8EEF3"><td style="padding:12px 18px">Free month for referrals</td><td style="padding:12px 18px;font-weight:600">Yes, unlimited</td><td style="padding:12px 18px">Varies</td><td style="padding:12px 18px">No</td></tr>
</tbody></table></div></div></section>

<section class="band white"><div class="wrap" style="display:flex;flex-direction:column;gap:28px"><h2 style="font-size:38px;text-align:center">How it works</h2><div class="grid">
<div class="card">{icon(I_HEART)}<h3 style="font-size:19px;margin-bottom:6px">1. Create your profile</h3><p class="muted" style="margin:0">One simple form, about 10 minutes. Everything clients need to choose you.</p></div>
<div class="card">{icon(I_SHIELD)}<h3 style="font-size:19px;margin-bottom:6px">2. We verify and publish</h3><p class="muted" style="margin:0">We check your registration on your college's public register, then your profile goes live.</p></div>
<div class="card">{icon(I_CHAT)}<h3 style="font-size:19px;margin-bottom:6px">3. Clients contact you</h3><p class="muted" style="margin:0">Messages go straight to your email, phone or booking link. Intake, booking and cancellations stay with you.</p></div>
</div></div></section>

<section class="band white" id="pricing"><div class="wrap" style="display:flex;flex-wrap:wrap;gap:40px;align-items:center">
<div style="flex:1 1 360px;display:flex;flex-direction:column;gap:14px"><h2 style="font-size:40px">One simple price</h2>
<p class="muted" style="margin:0;font-size:17px">A flat monthly membership. No contract, no commission, no fee per client. Clients pay you directly.</p>
<p class="muted" style="margin:0;font-size:17px"><strong>Billing:</strong> after you submit your profile you start your membership through Stripe's secure checkout. It renews monthly and you can cancel anytime; your profile stays up until the end of the paid month.</p></div>
<div class="card" style="flex:999 1 420px;padding:32px;display:flex;flex-direction:column;gap:14px;border:2px solid #1B5FAD">
<h3 style="font-size:20px">Cheap Therapy membership</h3><p style="margin:0;font:600 52px Fraunces,Georgia,serif">${PRICE}<span class="muted" style="font:500 18px Inter,sans-serif"> CAD / month</span></p>
<ul class="muted" style="margin:0;padding-left:20px;line-height:1.9"><li>Full profile in the directory</li><li>Shown in searches by concern, fee, language, age and more</li><li>Direct contact from clients</li><li>Update your fees and open spots anytime</li></ul>
<a class="btn" href="#join">Create my profile</a></div></div></section>

<section class="band"><div class="wrap"><div class="card" style="padding:36px;display:flex;flex-wrap:wrap;gap:28px;align-items:center;background:linear-gradient(135deg,#FFF8EC,#EAF5F3)">
<div style="flex:1 1 420px"><span class="badge sand">Referral program</span><h2 style="font-size:34px;margin:12px 0 10px">Refer a colleague, get a month free</h2>
<p class="muted" style="margin:0;font-size:17px">When a therapist you refer joins and starts their membership, your next month is on us. There's no limit: refer five colleagues, get five free months. Just ask them to enter your name or email in the "Referred by" field.</p></div>
<div style="flex:0 1 260px;text-align:center"><p style="margin:0;font:600 56px Fraunces,Georgia,serif;color:#0F4E8C">1 month</p><p class="muted" style="margin:0">free for every therapist who joins</p></div></div></div></section>

<section class="band white"><div class="wrap" style="display:flex;flex-wrap:wrap;gap:40px">
<div style="flex:1 1 340px"><h2 style="font-size:36px;margin-bottom:12px">Built around Ontario's advertising rules</h2><p class="muted" style="margin:0;font-size:17px">Your listing is advertising, and you're responsible for it. The directory keeps you on the right side of your college.</p></div>
<ul style="flex:999 1 480px;margin:0;padding:0;list-style:none;display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:18px;font-size:16px">
<li style="border-top:1px solid #C9D7E3;padding-top:12px"><strong>No testimonials or ratings.</strong> Profiles show facts, not reviews.</li>
<li style="border-top:1px solid #C9D7E3;padding-top:12px"><strong>No referral fees for clients.</strong> One flat membership, never a fee per client.</li>
<li style="border-top:1px solid #C9D7E3;padding-top:12px"><strong>Registered professionals only.</strong> Every listing is verified.</li>
<li style="border-top:1px solid #C9D7E3;padding-top:12px"><strong>Your intake, your call.</strong> We show options; we don't assign clients.</li></ul></div></section>

<section class="band" id="join"><div class="wrap" style="max-width:980px">
<h2 style="font-size:40px;text-align:center;margin-bottom:8px">Create your profile</h2>
<p class="muted" style="text-align:center;margin:0 0 24px">Four short steps. You can update anything later.</p>
<form id="signup" class="card" style="padding:32px;display:flex;flex-direction:column;gap:22px" novalidate>
<div class="steps" aria-hidden="true"><span class="on"></span><span></span><span></span><span></span></div>
<p id="steplabel" class="small" style="margin:0;font-weight:600;color:#0F4E8C">Step 1 of 4 · About you</p>

<div class="step" data-title="About you"><fieldset>
<label class="field">Full name (as on your college register)<input type="text" name="name" required autocomplete="name"></label>
<label class="field">Pronouns (optional)<input type="text" name="pronouns" placeholder="she/her, he/him, they/them"></label>
<label class="field">Designation<select name="designation" required>{opts(DESIGNATIONS, "Choose…")}</select></label>
<label class="field">Regulatory college<select name="college" required><option value="">Choose…</option><option>CRPO</option><option>CPBAO (Psychologists and Behaviour Analysts)</option><option>OCSWSSW (Social Workers)</option><option>Other Ontario college</option></select></label>
<label class="field">Registration number<input type="text" name="registration" required></label>
<label class="field">Clinical supervisor (if supervised)<input type="text" name="supervisor" placeholder="Name, designation"></label>
<label class="field">Years in practice<input type="number" name="yearsInPractice" min="0"></label>
<label class="field">Highest degree and school<input type="text" name="education" placeholder="e.g. MA Counselling Psychology, Yorkville University"></label>
<label class="field">Your gender (optional)<select name="gender">{opts(GENDERS, "Prefer not to say")}</select></label>
<div class="field full" style="display:flex;gap:16px;align-items:center;flex-wrap:wrap">
<img id="photoPreview" alt="" style="width:88px;height:88px;border-radius:50%;object-fit:cover;background:#E6EEF5;flex:0 0 auto">
<label class="field" style="flex:1 1 260px">Profile photo (required)<input type="file" name="photoFile" id="photoFile" accept="image/jpeg,image/png,image/webp" required>
<span class="tiny" style="font-weight:400">A clear, recent headshot. JPG, PNG or WebP. Shown on your public profile.</span></label></div>
<label class="field full">Personal statement<textarea name="bio" rows="6" maxlength="2500" required placeholder="Who you work with, how you work, and what clients can expect. Plain, factual language; no testimonials."></textarea></label>
<label class="field full">Short summary for search results<input type="text" name="summary" maxlength="180" placeholder="One or two sentences"></label>
</fieldset><div style="display:flex;justify-content:space-between;margin-top:22px">{step_btns(False, "Next: your practice")}</div></div>

<div class="step" data-title="Your practice" hidden><div style="display:flex;flex-direction:column;gap:18px">
<div><p class="field" style="margin:0 0 8px">Concerns you work with (choose all that apply)</p>{checks("issues", CONCERNS)}</div>
<div><p class="field" style="margin:0 0 8px">Top 3 specialties</p><fieldset><input type="text" name="spec1" aria-label="Specialty 1"><input type="text" name="spec2" aria-label="Specialty 2"><input type="text" name="spec3" aria-label="Specialty 3"></fieldset></div>
<div><p class="field" style="margin:0 0 8px">Approaches</p>{checks("approaches", APPROACHES)}</div>
<div><p class="field" style="margin:0 0 8px">Ages you see</p>{checks("ages", AGES)}</div>
<div><p class="field" style="margin:0 0 8px">Session types</p>{checks("sessionTypes", SESSION_TYPES)}</div>
<div><p class="field" style="margin:0 0 8px">Communities you're experienced with (optional)</p>{checks("communities", COMMUNITIES)}</div>
<div><p class="field" style="margin:0 0 8px">Languages</p>{checks("languages", LANGUAGES)}</div>
<label class="field" style="max-width:320px">Faith-informed practice (optional)<select name="faith">{opts(FAITHS, "None")}</select></label>
</div><div style="display:flex;justify-content:space-between;margin-top:22px">{step_btns(True, "Next: fees and format")}</div></div>

<div class="step" data-title="Fees and format" hidden><fieldset>
<label class="field">Lowest fee you offer ($ per session)<input type="number" name="feeLow" min="0" required></label>
<label class="field">Highest fee ($)<input type="number" name="feeHigh" min="0"></label>
<label class="field">Standard fee ($)<input type="number" name="standardFee" min="0"></label>
<label class="field">Couples fee ($, if offered)<input type="number" name="couplesFee" min="0"></label>
<label class="field">Low-cost spots open now<input type="number" name="lowCostSpots" min="0" value="1"></label>
<label class="field">Session length (minutes)<input type="number" name="sessionLength" min="15" value="50"></label>
<div class="full"><p class="field" style="margin:0 0 8px">Formats</p>{checks("formats", FORMATS)}</div>
<label class="field">City (for in-person)<input type="text" name="city"></label>
<label class="field">Office address (optional)<input type="text" name="address"></label>
<label class="field">Hours<input type="text" name="hours" placeholder="Weekdays, Tue/Thu evenings"></label>
<label class="field">Free consultation<select name="freeConsult"><option value="yes">Yes, 15 minutes</option><option value="no">No</option></select></label>
<div class="full"><p class="field" style="margin:0 0 8px">Payment methods</p>{checks("payment", PAYMENT)}</div>
<label class="field full">Insurers you bill directly (optional)<input type="text" name="insurersText" placeholder="Sun Life, Manulife, Canada Life, Green Shield…"></label>
</fieldset><div style="display:flex;justify-content:space-between;margin-top:22px">{step_btns(True, "Next: contact")}</div></div>

<div class="step" data-title="Contact and membership" hidden><fieldset>
<label class="field">Email for clients and for us<input type="email" name="email" required autocomplete="email"></label>
<label class="field">Phone for clients (optional)<input type="tel" name="phone"></label>
<label class="field">Website (optional)<input type="url" name="website" placeholder="https://"></label>
<label class="field">Online booking link (optional)<input type="url" name="bookingUrl" placeholder="Jane, Owl Practice, etc."></label>
<label class="field full">Referred by (optional)<input type="text" name="referredBy" placeholder="Name or email of the therapist who referred you"></label>
<label class="full" style="display:flex;gap:10px;align-items:flex-start;font-size:15px"><input type="checkbox" name="confirm" value="yes" required style="margin-top:4px;width:18px;height:18px">I confirm I am registered with an Ontario regulatory college, that the information above is accurate, and that I offer the fees listed.</label>
</fieldset>
<input type="text" name="hp" tabindex="-1" autocomplete="off" aria-hidden="true" style="position:absolute;left:-9999px">
<div style="display:flex;justify-content:space-between;margin-top:22px">{step_btns(True, None)}</div></div>
<p id="signupmsg" role="status" class="small" style="margin:0"></p>
</form></div></section>

{therapist_guides()}<section class="band white"><div class="wrap" style="max-width:860px"><h2 style="font-size:36px;margin-bottom:10px">Questions</h2>
<details><summary>Who can list?</summary><p class="muted">Any registered professional practising in Ontario, whether you're new in practice or established, including those in supervised practice: Registered Psychotherapists, RP (Qualifying), psychologists, psychological associates and registered social workers.</p></details>
<details><summary>Do I have to offer low-cost sessions?</summary><p class="muted">No. Any registered therapist can list at their own rates. People come here looking for affordable care, so profiles with reduced-fee or sliding-scale spots stand out in search.</p></details>
<details><summary>Who handles bookings and cancellations?</summary><p class="muted">You do. Clients contact you directly and your own booking and cancellation policies apply. We don't take part in the therapy relationship.</p></details>
<details><summary>Can you guarantee clients?</summary><p class="muted">No directory honestly can. You pay for the listing; people looking for affordable therapy can find and contact you.</p></details>
<details><summary>How does the referral month work?</summary><p class="muted">When a therapist who named you in "Referred by" starts their membership, we credit one free month to your account.</p></details>
<details><summary>Can I cancel?</summary><p class="muted">Anytime. Your profile stays up until the end of the month you've paid for.</p></details></div></section>"""
    js = """<script>
(function(){var f=document.getElementById('signup'),steps=[].slice.call(f.querySelectorAll('.step')),bars=f.querySelectorAll('.steps span'),lab=document.getElementById('steplabel'),m=document.getElementById('signupmsg'),i=0;
function show(n){steps.forEach(function(s,k){s.hidden=k!==n});[].forEach.call(bars,function(b,k){b.className=k<=n?'on':''});lab.textContent='Step '+(n+1)+' of 4 · '+steps[n].dataset.title;i=n;f.scrollIntoView({behavior:'smooth',block:'start'});}
function valid(s){var bad=[].filter.call(s.querySelectorAll('[required]'),function(x){return !(x.type==='checkbox'?x.checked:x.value.trim())});
if(bad.length){m.style.color='#9A2B1D';m.textContent='Please fill in the required fields.';bad[0].focus();return false}m.textContent='';return true}
f.addEventListener('click',function(e){if(e.target.hasAttribute('data-next')&&valid(steps[i]))show(i+1);if(e.target.hasAttribute('data-back'))show(i-1);});
var pf=document.getElementById('photoFile'),pv=document.getElementById('photoPreview'),photoData='';
pf.addEventListener('change',function(){photoData='';var file=pf.files[0];if(!file)return;var img=new Image(),url=URL.createObjectURL(file);
img.onload=function(){var max=800,sc=Math.min(1,max/Math.max(img.width,img.height)),c=document.createElement('canvas');c.width=Math.round(img.width*sc);c.height=Math.round(img.height*sc);
c.getContext('2d').drawImage(img,0,0,c.width,c.height);photoData=c.toDataURL('image/jpeg',0.85);pv.src=photoData;URL.revokeObjectURL(url);m.textContent='';};
img.onerror=function(){pf.value='';m.style.color='#9A2B1D';m.textContent='We couldn\\'t read that image. Please choose a JPG or PNG photo.';};img.src=url;});
f.addEventListener('submit',function(e){e.preventDefault();if(!valid(steps[i]))return;if(!photoData){m.style.color='#9A2B1D';m.textContent='Please add a profile photo (step 1).';return;}var d={},fd=new FormData(f);fd.delete('photoFile');fd.forEach(function(v,k){if(d[k]!==undefined){d[k]=[].concat(d[k],v)}else d[k]=v});d.photoData=photoData;
['issues','approaches','ages','sessionTypes','communities','languages','formats','payment'].forEach(function(k){if(d[k]!==undefined)d[k]=[].concat(d[k])});
var btn=f.querySelector('button[type=submit]');btn.disabled=true;m.style.color='#0F3D66';m.textContent='Sending…';
fetch('/api/therapist-signup',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify(d)}).then(function(r){if(!r.ok)throw 0;return r.json();}).then(function(res){var pay='STRIPE?prefilled_email='+encodeURIComponent(d.email||'')+(res&&res.ref?'&client_reference_id='+encodeURIComponent(res.ref):'');
steps.forEach(function(s){s.hidden=true});document.querySelector('.steps').hidden=true;lab.hidden=true;m.style.color='#0F3D66';
m.innerHTML='<strong style="font-size:20px;font-family:Fraunces,Georgia,serif">Thank you! Your profile is in.</strong><br>Last step: <a class="btn" style="margin:14px 0" href="\'+pay+\'">Start my $PRICE/month membership</a><br>We\\'ll verify your registration and email you when your profile is live.';})
.catch(function(){m.style.color='#9A2B1D';m.textContent='Sorry, something went wrong. Please try again in a moment.';}).finally(function(){btn.disabled=false;});});})();
</script>""".replace("STRIPE", STRIPE).replace("$PRICE", "$" + PRICE)
    b.page("for-therapists", "List your practice | Cheap Therapy for Ontario therapists",
           f"Get listed where Ontarians look for affordable therapy. ${PRICE}/month, no referral fees, refer a colleague for a free month.", body, scripts=js)


if __name__ == "__main__":
    b.OUT = sys.argv[1]
    for t in b.TOPICS:
        b.build_topic(t)
    b.build_simple()
    home(); search(); profile(); for_therapists()
    with open(os.path.join(b.OUT, "theme.css"), "w") as fh:
        fh.write(b.CSS.strip() + "\n")
