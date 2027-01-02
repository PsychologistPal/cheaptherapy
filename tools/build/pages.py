"""Home, concern, city, about and 404 pages."""
import json, os, shutil
import theme as t
from lists import CONCERNS
e = t.e
DIR_JS = '<script src="/assets/directory.js?v=6"></script>'

GROUPS = [
    ("Mood and worry", ["Anxiety", "Depression", "Panic attacks", "Stress", "Burnout", "Social anxiety", "Health anxiety", "Phobias", "Loneliness", "Sleep and insomnia"]),
    ("Relationships and family", ["Relationship issues", "Divorce and separation", "Infidelity", "Family conflict", "Parenting", "Codependency", "Sex and intimacy", "Infertility", "Perinatal and postpartum"]),
    ("Hard experiences", ["Trauma", "PTSD", "Grief and loss", "Childhood issues", "Sexual abuse", "Domestic abuse", "Racial trauma and identity"]),
    ("Mind and attention", ["ADHD", "OCD", "Autism", "Bipolar disorder", "Borderline personality", "Personality disorders", "Learning disabilities"]),
    ("Life, work and identity", ["Career and work stress", "School issues", "Life transitions", "Newcomer and immigration stress", "LGBTQ+ issues", "Men's issues", "Women's issues", "Spirituality"]),
    ("Body, habits and coping", ["Addiction", "Substance use", "Gambling", "Eating disorders", "Body image", "Chronic illness", "Chronic pain", "Self-esteem", "Anger management", "Emotional regulation", "Coping skills", "Self-harm", "Suicidal thoughts"]),
]
assert sorted(c for _, g in GROUPS for c in g) == sorted(CONCERNS)
OWN = {"Anxiety": "anxiety-therapy", "Depression": "depression-therapy", "Burnout": "stress-burnout-therapy", "Trauma": "trauma-therapy",
       "Grief and loss": "grief-counselling", "ADHD": "adhd-therapy", "OCD": "ocd-therapy", "Relationship issues": "couples-therapy", "Family conflict": "family-therapy"}


def concern_link(c):
    from urllib.parse import quote
    return f"/{OWN[c]}/" if c in OWN else "/therapists/?issue=" + quote(c)


def help988(hidden=True):
    return f'<div class="help988" id="help988"{" hidden" if hidden else ""} role="status"><h2>You can talk to someone right now</h2><p>Call or text 9-8-8, day or night. It’s free, and a trained person answers. If you’re in danger, call 911. A therapist’s inbox can’t respond to emergencies.</p><div class="chips"><a class="btn sun" href="tel:988">Call 9-8-8</a><a class="btn ghost" style="color:#fff!important;box-shadow:inset 0 0 0 2px #7FA6DC" href="sms:988">Text 9-8-8</a></div></div>'


HOME_FAQ = [
    ("Is Cheap Therapy free to use?", "Yes. Searching and contacting therapists is always free for clients. Therapists pay a flat monthly fee to be listed, and they can't pay to rank higher."),
    ("How do I book?", "Open a profile and contact the therapist by email, phone or their booking link. You arrange your first session directly with them."),
    ("Do the prices include tax?", "Psychotherapy provided by regulated professionals in Ontario is exempt from HST, so in most cases the fee on the profile is what you pay. Confirm with the therapist when you book."),
    ("Are the therapists real professionals?", "Every therapist is checked against their regulatory college's public register before their profile goes live. Profiles marked Sample only show what a listing looks like."),
    ("How do I cancel or reschedule?", "With your therapist directly. Each therapist sets their own cancellation policy, so ask about it in your first conversation."),
    ("What if I need help right now?", "Therapists can't respond to emergencies. Call or text 9-8-8 any time, or call 911 if you are in danger."),
]


COLLEGES = ["College of Registered Psychotherapists of Ontario (CRPO)", "Ontario College of Social Workers and Social Service Workers (OCSWSSW)", "College of Psychologists and Behaviour Analysts of Ontario (CPBAO)",
            "College of Nurses of Ontario (CNO)", "College of Occupational Therapists of Ontario (COTO)", "College of Physicians and Surgeons of Ontario (CPSO)"]
RECORD = """<div class="record"><header>What a profile shows <span>Example</span></header><dl>
<div><dt>Registration</dt><dd class="ok">Checked with the college</dd></div>
<div><dt>College and number</dt><dd>Shown on the profile</dd></div>
<div><dt>Designation</dt><dd>Shown, such as RP or RSW</dd></div>
<div><dt>Supervision</dt><dd>Supervisor named</dd></div>
<div><dt>Fee range</dt><dd>Shown before you write</dd></div>
<div><dt>Low-cost spots</dt><dd>Open or full</dd></div></dl></div>"""


def checking():
    return f"""<section class="band" id="checks"><div class="wrap"><div class="split" style="align-items:start"><div>
<h2 style="font-size:40px;margin-bottom:16px">How we check every therapist</h2>
<p class="muted" style="margin:0 0 26px;font-size:18px">In Ontario, psychotherapy is regulated. No profile is published until we’ve done these three things.</p>
<ol class="how"><li><h3>Ask for their registration</h3><p>Each therapist gives us their college and registration number. Supervised therapists name their clinical supervisor.</p></li>
<li><h3>Look them up</h3><p>We check the name on the college’s own public register.</p></li>
<li><h3>Publish the details</h3><p>The college and number go on the profile, so you can look them up too.</p></li></ol>
<p style="margin:6px 0 0"><a href="https://crpo.ca/resources/registered-psychotherapist-status-check/" rel="noopener">Check a Registered Psychotherapist on the CRPO register</a></p></div><div class="card"><h3 style="font-size:22px;margin-bottom:6px">Ontario colleges that regulate psychotherapy</h3><ul class="plain">{"".join(f"<li>{e(c)}</li>" for c in COLLEGES)}</ul><p class="tiny" style="margin:14px 0 0">Cheap Therapy is an independent directory and isn’t affiliated with any college.</p></div></div></div></section>"""


def home(b):
    seg = ""
    for v, big, small in [("free", "$0", "free help"), ("40", "$40", "or less"), ("60", "$60", "or less"), ("80", "$80", "or less"), ("100", "$100", "or less"), ("0", "Any", "fee")]:
        seg += f'<label><input type="radio" name="max" value="{v}"{" checked" if v == "0" else ""}><span>{big}<small>{small}</small></span></label>'
    opts = '<option value="">Any concern</option>' + "".join(f"<option>{e(c)}</option>" for c in CONCERNS)
    cols = "".join(f'<div><h3>{e(n)}</h3><ul>' + "".join(f'<li><a href="{concern_link(c)}">{e(c)}</a></li>' for c in g) + "</ul></div>" for n, g in GROUPS)
    cities = "".join(f'<a class="chip" href="/therapists/ontario/{b.city_slug(c)}/">{c}</a>' for c in b.CITIES) + '<a class="chip" href="/affordable-online-therapy/">Online, anywhere in Ontario</a>'
    org = t.ld({"@context": "https://schema.org", "@graph": [
        {"@type": "Organization", "@id": t.SITE + "/#org", "name": "Cheap Therapy", "url": t.SITE + "/", "logo": t.SITE + "/assets/icon-512.png", "email": "hello@cheaptherapy.ca", "areaServed": {"@type": "AdministrativeArea", "name": "Ontario"},
         "description": "A directory of registered therapists in Ontario who offer low-cost and sliding-scale sessions, with the fee on every profile."},
        {"@type": "WebSite", "@id": t.SITE + "/#site", "name": "Cheap Therapy", "alternateName": "CheapTherapy.ca", "url": t.SITE + "/", "inLanguage": "en-CA", "publisher": {"@id": t.SITE + "/#org"}}]})
    body = f"""{org}
<section class="hero"><div class="wrap" style="padding-top:40px;padding-bottom:40px"><div class="split flip home" style="margin-bottom:32px"><div>
<h1 style="font-size:54px">Affordable therapy in Ontario, from registered therapists</h1>
<p style="font-size:20px;margin:20px 0 0;max-width:580px">Search by fee, concern and city. We check every therapist’s registration before we publish a profile, and you contact them directly.</p></div>
{RECORD}</div>
<form id="finder" class="finder" action="/therapists/" method="get">
<fieldset class="seg"><legend>The most you can pay for one session</legend>{seg}</fieldset>
<div id="free" hidden style="display:none;grid-column:1/-1"><h2 style="font-size:25px;margin:6px 0">Free help exists in Ontario</h2><p class="muted" style="margin:0 0 14px">Answer five questions and get a short plan: who to call, where to sign up, and what to say. Nothing is saved.</p><a class="btn" href="/find-help/">Get my free help plan</a></div>
<div id="find" style="display:contents"><label class="field">Concern<select name="issue">{opts}</select></label>
<label class="field">City<input type="text" name="city" placeholder="Toronto, or leave blank for online" autocomplete="address-level2"></label>
<button class="btn" type="submit">Find a therapist</button></div></form>
<div style="margin-top:16px">{help988()}</div></div></section>

<section style="background:#fff;border-bottom:1px solid var(--line)"><div class="wrap"><dl class="facts">
<div><dt>Registration checked</dt><dd>Against the college’s public register, before a profile goes live.</dd></div>
<div><dt>Fees shown upfront</dt><dd>The fee range is on every profile.</dd></div>
<div><dt>No paid ranking</dt><dd>Therapists can’t pay to appear higher in results.</dd></div>
<div><dt>Free for clients</dt><dd>No account, no booking fee, no referral fee.</dd></div></dl></div></section>

{checking()}

<section class="band white"><div class="wrap"><h2 style="font-size:40px;margin-bottom:10px">Browse by concern</h2>
<p class="muted" style="margin:0 0 34px;max-width:640px;font-size:18px">Therapists choose the areas they’re trained in. You don’t need a diagnosis or a referral to contact one.</p><div class="cols">{cols}</div></div></section>

<section class="band"><div class="wrap split"><div><h2 style="font-size:40px;margin-bottom:26px">How it works</h2><ol class="how">
<li><h3>Search by what you can pay</h3><p>Set a maximum fee, then add a concern, a language or a city.</p></li>
<li><h3>Compare profiles</h3><p>See fees, training, registration, open low-cost spots and whether the first call is free.</p></li>
<li><h3>Contact the therapist</h3><p>Use their own email, phone or booking link. Your messages don’t pass through us.</p></li></ol></div>
{t.video("how-it-works")}</div></section>

<section class="band pine" id="fees"><div class="wrap"><div class="split flip" style="margin-bottom:48px">{t.video("sliding-scale")}
<div class="stack"><h2 style="font-size:40px">What makes therapy cost less</h2><p class="muted" style="margin:0;font-size:18px">The same kind of session can cost very different amounts. Ask about any of these four before you book.</p><p style="margin:0"><a href="/blog/how-much-does-therapy-cost-in-ontario/">See what therapy costs in Ontario</a></p></div></div>
<ul class="ways"><li><h3>Sliding scale</h3><p>Some therapists keep reduced-fee spots based on income. Profiles here show the range. <a href="/blog/sliding-scale-therapy-explained/">How sliding scale works</a></p></li>
<li><h3>Supervised therapists</h3><p>Newer therapists who work under a clinical supervisor often charge less. Profiles say who is supervised.</p></li>
<li><h3>No HST, no booking fee</h3><p>Psychotherapy from regulated professionals in Ontario is HST-exempt, and we never charge clients.</p></li>
<li><h3>Your benefits</h3><p>Many workplace and school plans cover part of psychotherapy, and some therapists bill your insurer directly.</p></li></ul></div></section>

<section class="band white"><div class="wrap"><h2 style="font-size:34px;margin-bottom:20px">Find a therapist by city</h2><div class="chips">{cities}</div></div></section>

<section class="band"><div class="wrap split" style="align-items:start"><div><h2 style="font-size:40px;margin-bottom:20px">Common questions</h2>
<div class="stack" style="gap:12px"><a class="card tile" href="/blog/how-to-find-affordable-therapy-in-ontario/">How to find affordable therapy in Ontario</a><a class="card tile" href="/blog/is-therapy-covered-by-ohip/">Is therapy covered by OHIP?</a><a class="card tile" href="/blog/free-and-low-cost-therapy-in-toronto/">Free and low-cost therapy in Toronto</a></div></div>
<div>{t.faq(HOME_FAQ)}</div></div></section>

<section class="band white" style="border-top:1px solid var(--line)"><div class="wrap split"><div class="stack"><h2 style="font-size:40px">For registered therapists</h2>
<p class="muted" style="margin:0;font-size:18px">List your practice where people in Ontario search by fee. You set your fees, keep all of what you charge, and use your own booking tools.</p>
<p style="margin:0">The first 50 therapists get 6 months free, no card needed. After that it’s $39 a month.</p><a class="btn navy" style="align-self:flex-start" href="/for-therapists/">List your practice</a></div>
<div class="record"><header>Listing <span>For Ontario therapists</span></header><dl><div><dt>First 6 months</dt><dd>Free for the first 50 therapists</dd></div><div><dt>After that</dt><dd>$39 a month, cancel anytime</dd></div><div><dt>Commission</dt><dd>None</dd></div><div><dt>Your fees</dt><dd>Set by you</dd></div></dl></div></div></section>"""
    js = """<script>(function(){var f=document.getElementById('finder'),a=document.getElementById('free'),b=document.getElementById('find'),h=document.getElementById('help988');
function up(){var z=f.max.value==='free';a.hidden=!z;a.style.display=z?'':'none';b.style.display=z?'none':'contents';h.hidden=['Suicidal thoughts','Self-harm'].indexOf(f.issue.value)<0}
f.addEventListener('change',up);f.addEventListener('submit',function(x){if(f.max.value==='free'){x.preventDefault();location.href='/find-help/'}});up()})();</script>"""
    t.shell(b, "", "Affordable therapy in Ontario | Cheap Therapy", "Find registered therapists in Ontario with low-cost and sliding-scale fees. Registration checked, fees shown on every profile, free for clients.", body, scripts=js)


# slug: (what it can look like, approaches, question worth asking)
COPY = {
"anxiety-therapy": ("Anxiety can show up as constant worry, a racing heart, poor sleep, or avoiding things you used to do. You don’t need a diagnosis to ask for help with it.", "Cognitive behavioural therapy (CBT) is one of the best-studied approaches for anxiety. Exposure-based work, acceptance and commitment therapy (ACT) and mindfulness-based approaches are also common.", "Do you use exposure or homework between sessions, and what would that look like for me?"),
"depression-therapy": ("Low mood can mean sadness, but also numbness, tiredness, irritability, or losing interest in people and things you like. If it lasts more than a couple of weeks, it’s worth talking to someone, including your family doctor.", "CBT, behavioural activation and interpersonal approaches are often used for depression. Some people combine therapy with medication, which a doctor or nurse practitioner can discuss with you.", "How will we know whether this is working, and when would we change the plan?"),
"stress-burnout-therapy": ("Burnout often builds slowly: you’re exhausted, more cynical about work, and rest doesn’t seem to help. Stress can also come from caregiving, money or studies.", "Therapists may work on boundaries, rest, problem-solving and the beliefs that keep you overworking. CBT, ACT and solution-focused therapy are common choices.", "Can we work on what has to change around me, as well as how I cope?"),
"trauma-therapy": ("After something frightening or harmful, people can have flashbacks, feel on guard, go numb or avoid reminders. This can start long after the event.", "Trauma-focused CBT, cognitive processing therapy, prolonged exposure and EMDR are established approaches for PTSD. A good trauma therapist goes at your pace and helps you feel steady first.", "What training do you have in trauma, and how do you help if a session feels like too much?"),
"grief-counselling": ("Grief has no timetable. It can follow a death, but also a breakup, a diagnosis, a move, or the loss of a future you had planned.", "Grief counselling gives you room to talk about the loss and adjust to life around it. Some therapists also offer groups, which usually cost less than individual sessions.", "Have you worked with losses like mine, and do you offer a group?"),
"adhd-therapy": ("Adults with ADHD often describe missed deadlines, lost time, unfinished projects and years of being told to try harder. Therapy can help with the practical side and with how that has felt.", "CBT adapted for adult ADHD and skills-based work on planning are common. Diagnosis and medication are separate: ask a family doctor, nurse practitioner, psychologist or psychiatrist about those.", "Do you offer skills for planning and time, or an assessment too, and what does each cost?"),
"ocd-therapy": ("OCD involves unwanted thoughts that keep coming back, and things you do or think to make the distress stop. Many people feel ashamed of the thoughts and wait years to mention them. Therapists who know OCD have heard them before.", "Exposure and response prevention (ERP), a form of CBT, is a first-choice therapy for OCD. It needs specific training, so it’s fair to ask about it directly.", "Are you trained in ERP, and how much of your work is with OCD?"),
"couples-therapy": ("Couples come for constant arguments, distance, a breach of trust, or a big decision. You don’t have to be close to breaking up. Couples therapy isn’t the right fit when one partner is afraid of the other; in that case, individual support is safer.", "Emotionally focused therapy (EFT) and the Gottman method are two well-known approaches. Couples sessions are often longer and cost more than individual ones, so check the couples fee.", "What is your fee for couples, and how long is a session?"),
"family-therapy": ("Family counselling can help with conflict between parents and children, separation, blended families, illness, or a change that everyone is reacting to differently.", "Family therapists look at patterns between people and don’t single out one person as the problem. Not everyone has to attend every session.", "Who should come to the first session, and do you charge more for a family?"),
"child-teen-therapy": ("Children and teens may show distress through behaviour, school problems, stomach aches, sleep or withdrawal. Ontario also has free services for people under 18, so check those first or use them while you wait.", "Play therapy and art-based work are often used with younger children, and CBT or DBT skills with teens. Parents are usually involved in some way.", "How do you involve parents, and what stays private between you and my child?"),
"individual-therapy": ("Individual therapy is one person and one therapist, usually for 50 minutes at a time. You can come with a clear goal, or only a feeling that something isn’t right.", "Fit matters as much as method. Many therapists combine approaches, and a free first call is a good way to compare two or three people.", "What would our first three sessions look like?"),
"cbt-therapy": ("Cognitive behavioural therapy looks at how thoughts, feelings and actions affect each other. It’s practical and often short, with things to try between sessions.", "CBT is used for anxiety, depression, insomnia, OCD and more. Adults with depression or anxiety can also apply for free CBT through the Ontario Structured Psychotherapy program.", "How many sessions do you usually plan, and is there homework?"),
"dbt-therapy": ("Dialectical behaviour therapy teaches skills for strong emotions, conflict and getting through a crisis without making it worse.", "Full DBT includes individual therapy, a skills group and coaching between sessions. Many therapists offer DBT-informed sessions, which use some of those parts and usually cost less.", "Do you offer full DBT or DBT-informed therapy, and is there a skills group?"),
"emdr-therapy": ("EMDR is used mainly for trauma. You bring a memory to mind while following a side-to-side movement, tapping or sound, in short sets.", "EMDR has several phases, and preparation comes before any work on memories. It can be done in person or online by a therapist with specific training.", "Where did you train in EMDR, and how many preparation sessions should I expect?"),
"affordable-online-therapy": ("Online sessions happen by video or phone. They open up every therapist who can work with clients in Ontario, which helps if you live outside a big city or can’t travel.", "You need a private place, a steady connection and headphones. If home isn’t private, some people take sessions in a parked car or a booked library room.", "Which platform do you use, and what happens if the connection drops?"),
"therapy-without-insurance": ("Without a benefits plan you pay the therapist directly, so the fee decides a lot. Sliding-scale spots, supervised therapists and group therapy are the three most common ways to bring it down.", "Free options exist too: walk-in counselling, Ontario’s structured psychotherapy program for adults with depression or anxiety, and student services. Seeing a therapist every second week can also halve the monthly cost, if it suits your situation.", "Do you have a reduced-fee spot, and could we meet every two weeks?"),
}


def related(b, slug, n=6):
    i = [x[0] for x in b.TOPICS].index(slug)
    order = (b.TOPICS[i + 1:] + b.TOPICS[:i])[:n]
    return "".join(f'<a class="chip" href="/{x[0]}/">{e(x[1].replace(" in Ontario", ""))}</a>' for x in order)


def topic(b, tp, opts, more):
    slug, title, what = tp[0], tp[1], tp[3]
    looks, approach, ask = COPY[slug]
    trail = t.crumbs([("Home", "/"), ("Find a therapist", "/therapists/"), (title.replace(" in Ontario", ""), f"/{slug}/")])
    cities = "".join(f'<a class="chip" href="/therapists/ontario/{b.city_slug(c)}/">{c}</a>' for c in b.CITIES)
    body = f"""<section class="hero"><div class="wrap split flip" style="padding-top:36px;padding-bottom:40px">
<div class="stack">{trail}<h1 style="font-size:48px">{e(title)}</h1><p style="font-size:20px;margin:0;max-width:600px">{looks}</p>
<div class="chips"><a class="btn" href="{more}">See therapists and fees</a><a class="btn ghost" href="/find-help/">I need free help</a></div></div>
<div class="card" style="padding:30px"><h2 style="font-size:24px;margin-bottom:12px">What to ask in a first call</h2><ul style="margin:0;padding-left:20px"><li><strong>{ask}</strong></li><li>What is your fee, and is a reduced-fee spot open?</li><li>Are you fully registered, or supervised? By whom?</li><li>Which title will be on my receipt for insurance?</li></ul><p style="margin:16px 0 0"><a href="/blog/questions-to-ask-in-a-free-therapy-consultation/">More questions for a free consultation</a></p></div></div></section>
<section class="band"><div class="wrap"><h2 style="font-size:34px;margin-bottom:18px">Therapists for {e(what.split(',')[0] if len(what) > 60 else what)}</h2><div id="matches" class="stack" style="min-height:300px"><p class="muted">Loading profiles…</p></div></div></section>
<section class="band white"><div class="wrap"><div class="prose">
<h2 style="font-size:32px;margin-bottom:10px">What kind of therapy helps?</h2><p>{approach}</p>
<h2 style="font-size:32px;margin-bottom:10px">Paying less for it</h2><p>Ask about sliding-scale spots, look at supervised therapists, and check whether a workplace or school plan covers the therapist’s designation. Every profile here shows the fee range and whether low-cost spots are open. <a href="/blog/sliding-scale-therapy-explained/">How sliding scale works</a>.</p>
<p class="tiny">General information, not medical advice. In crisis, call or text 9-8-8, or call 911 in an emergency.</p></div>
</div></section>
<section class="band"><div class="wrap stack"><h2 style="font-size:28px">By city</h2><div class="chips">{cities}</div><h2 style="font-size:28px;margin-top:20px">Related</h2><div class="chips">{related(b, slug)}</div></div></section>"""
    t.shell(b, slug, f"{title} | Cheap Therapy", f"Registered Ontario therapists for {what}, with low-cost and sliding-scale fees on every profile. What helps, what to ask, and how to pay less.", body, scripts=f"{DIR_JS}<script>CT.embed({json.dumps(opts)});</script>")


OSP = {"toronto": ("CAMH", "https://www.camh.ca/en/your-care/programs-and-services/ontario-structured-psychotherapy-osp-program"), "york": ("CMHA York and South Simcoe", "https://cmha-yr.on.ca/get-support/osp/"),
       "barrie": ("Waypoint", "https://www.therapyontario.ca/"), "west": ("OSP West", "https://www.ospwest.ca/"), "east": ("The Royal", "https://www.theroyal.ca/osp")}
WALK = {"Toronto": 'Young people can use <a href="https://stridestoronto.ca/program-service/whats-up-walk-in/" rel="noopener">What’s Up Walk-In</a>, with free sessions at several Toronto sites and online. Check the age range at the site you choose.',
        "Ottawa": 'The <a href="https://walkincounselling.com/" rel="noopener">Walk-In Counselling Clinic</a> is free for all ages in Ottawa and the region around it, with no referral.'}
CITY = {  # note, OSP key, nearby
    "Toronto": ("Toronto has one of the largest and most diverse groups of therapists in Ontario, including many who work in languages other than English. University clinics such as the one at OISE also offer supervised sessions.", "toronto", ["Mississauga", "Brampton"]),
    "Ottawa": ("In Ottawa, many therapists offer sessions in both English and French, in person or online.", "east", ["Kingston"]),
    "Mississauga": ("Mississauga clients often combine in-person options close to home with online sessions across the GTA.", "york", ["Toronto", "Brampton"]),
    "Brampton": ("Brampton is home to many newcomer and South Asian families, so language is often part of the search. You can filter by Punjabi, Hindi, Urdu and more.", "york", ["Mississauga", "Toronto"]),
    "Hamilton": ("In Hamilton, look at supervised therapists as well as sliding-scale spots, and compare both with online sessions from elsewhere in Ontario.", "west", ["Kitchener-Waterloo", "Mississauga"]),
    "London": ("In London, students and young adults often look for supervised therapists with lower fees. If you study here, start with your school’s counselling centre, which is usually free.", "west", ["Windsor", "Kitchener-Waterloo"]),
    "Kitchener-Waterloo": ("Kitchener-Waterloo’s student population means many people look for affordable, flexible and online options. Check your student health plan before you pay.", "west", ["Hamilton", "London"]),
    "Windsor": ("In Windsor, online sessions widen your choice to therapists anywhere in Ontario.", "west", ["London"]),
    "Barrie": ("Barrie and Simcoe County clients can combine local in-person therapists with online sessions.", "barrie", ["Toronto"]),
    "Kingston": ("In Kingston, online therapy can be a practical way to find a specialist with an opening. Students can start with their school’s counselling centre.", "east", ["Ottawa"]),
}


def city(b, c):
    slug = b.city_slug(c)
    note, k, near = CITY[c]
    o = OSP[k]
    trail = t.crumbs([("Home", "/"), ("Ontario", "/therapists/ontario/"), (c, f"/therapists/ontario/{slug}/")])
    topics = "".join(f'<a class="chip" href="/{x[0]}/">{e((lambda s: s[0].upper() + s[1:])(x[1].replace("Affordable ", "").replace(" in Ontario", "")))}</a>' for x in b.TOPICS[:12])
    rest = near + [x for x in b.CITIES if x != c and x not in near]
    others = "".join(f'<a class="chip" href="/therapists/ontario/{b.city_slug(x)}/">{x}</a>' for x in rest)
    guide = '<p>Read our full guide: <a href="/blog/free-and-low-cost-therapy-in-toronto/">free and low-cost therapy in Toronto</a>.</p>' if c == "Toronto" else ""
    body = f"""<section class="hero"><div class="wrap split flip" style="padding-top:40px;padding-bottom:48px"><div class="stack">{trail}
<h1 style="font-size:50px">Affordable therapists in {c}, Ontario</h1><p style="font-size:20px;margin:0;max-width:600px">{e(note)}</p>
<div class="chips"><a class="btn" href="/therapists/?city={c}">Search {c} by price</a><a class="btn ghost" href="/therapists/?online=1">Online across Ontario</a></div></div>
{RECORD}</div></section>
<section class="band"><div class="wrap"><h2 style="font-size:34px;margin-bottom:18px">Therapists in {c} and online</h2><div id="matches" class="stack" style="min-height:300px"><p class="muted">Loading profiles…</p></div></div></section>
<section class="band white"><div class="wrap split" style="align-items:start"><div class="prose"><h2 style="font-size:34px;margin-bottom:10px">Free options to try first in {c}</h2>
{f'<p>{WALK[c]}</p>' if c in WALK else ''}<p>Adults with depression or anxiety can sign up for free CBT through the Ontario Structured Psychotherapy program. For {c}, start with <a href="{o[1]}" rel="noopener">{o[0]}</a>.</p>
<p>For anything else, <a href="https://www.connexontario.ca/" rel="noopener">ConnexOntario</a> knows the free services in your area and how long the wait is. Call 1-866-531-2600, day or night. Anyone up to 17, and their parents, can use <a href="https://onestoptalk.ca/" rel="noopener">One Stop Talk</a> for a free session by phone or video.</p>{guide}
<p class="tiny">Checked December 2026. Programs change, so confirm on their own page.</p></div>
<div class="card" style="background:var(--sage);border:0;padding:30px"><h2 style="font-size:27px;margin-bottom:10px">Not sure where to begin?</h2><p style="margin:0 0 18px">Answer five questions and get a short plan for your age, area and budget, with a message you can send to therapists.</p><a class="btn" href="/find-help/">Get my free help plan</a></div></div></section>
<section class="band"><div class="wrap stack"><h2 style="font-size:28px">By concern</h2><div class="chips">{topics}</div><h2 style="font-size:28px;margin-top:20px">Other cities</h2><div class="chips">{others}</div></div></section>"""
    opts = dict(target="matches", city=c, more=f"/therapists/?city={c}", limit=6)
    t.shell(b, f"therapists/ontario/{slug}", f"Affordable therapists in {c}, ON | Cheap Therapy", f"Low-cost and sliding-scale therapists in {c}, Ontario, with fees shown upfront, plus free local options to try first.", body, scripts=f"{DIR_JS}<script>CT.embed({json.dumps(opts)});</script>")


def ontario(b):
    cards = "".join(f'<a class="card tile" href="/therapists/ontario/{b.city_slug(c)}/">{c}</a>' for c in b.CITIES)
    trail = t.crumbs([("Home", "/"), ("Ontario", "/therapists/ontario/")])
    body = f"""<section class="hero"><div class="wrap" style="padding-top:40px;padding-bottom:48px"><div class="stack">{trail}<h1 style="font-size:50px">Affordable therapists across Ontario</h1><p style="font-size:20px;margin:0">Choose a city, or see therapists who offer online sessions anywhere in the province.</p><div class="chips"><a class="btn" href="/affordable-online-therapy/">Online, anywhere in Ontario</a></div></div></div></section>
<section class="band"><div class="wrap"><h2 style="font-size:34px;margin-bottom:18px">Choose your city</h2><div class="grid">{cards}</div></div></section>"""
    t.shell(b, "therapists/ontario", "Affordable therapists in Ontario by city | Cheap Therapy", "Browse affordable, registered therapists by Ontario city, or find online therapy anywhere in Ontario.", body)


def about(b):
    trail = t.crumbs([("Home", "/"), ("About", "/about/")])
    body = f"""<section class="hero"><div class="wrap split" style="padding-top:36px;padding-bottom:36px"><div class="stack">{trail}<h1 style="font-size:48px">A directory of registered, affordable therapists in Ontario</h1><p style="font-size:20px;margin:0">Too many people who need therapy go without it, and too many therapists who could help have open hours. We built Cheap Therapy to close that gap.</p></div>{RECORD}</div></section>
<section class="band"><div class="wrap"><ul class="ways"><li><h3>What we do</h3><p>We’re a directory. We help people in Ontario find registered therapists who offer low-cost and sliding-scale sessions. We don’t provide therapy ourselves.</p></li>
<li><h3>Who can be listed</h3><p>Registered professionals, including those in supervised practice. We check every registration on the college’s public register before a profile goes live.</p></li>
<li><h3>How we make money</h3><p>Therapists pay a flat monthly fee to be listed. We never charge referral fees or take a share of session fees, and nobody can pay to rank higher.</p></li>
<li><h3>What we leave out</h3><p>Reviews and testimonials, in line with the advertising rules for regulated health professionals in Ontario.</p></li></ul></div></section>{checking()}<section class="band white"><div class="wrap"><a class="btn" href="/therapists/">Find a therapist</a></div></section>"""
    t.shell(b, "about", "About Cheap Therapy | Ontario therapist directory", "Why Cheap Therapy exists, who can be listed, how we check therapists, and how we make money.", body)


def not_found(b):
    body = """<section class="hero"><div class="wrap" style="padding-top:72px;padding-bottom:88px"><div class="stack"><h1 style="font-size:48px">We can’t find that page</h1><p style="font-size:20px;margin:0">It may have moved, or the link has a typo. These are good places to start again.</p><div class="chips"><a class="btn" href="/therapists/">Find a therapist</a><a class="btn ghost" href="/find-help/">Get free help</a><a class="btn ghost" href="/">Home page</a></div></div></div></section>"""
    t.shell(b, "_404tmp", "Page not found | Cheap Therapy", "Page not found.", body)
    src = os.path.join(b.OUT, "_404tmp", "index.html")
    s = open(src).read().replace('content="index,follow"', 'content="noindex,follow"')
    open(os.path.join(b.OUT, "404.html"), "w").write(s)
    shutil.rmtree(os.path.dirname(src))
