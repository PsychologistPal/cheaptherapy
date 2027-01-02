#!/usr/bin/env python3
"""Builds the whole Cheap Therapy site. Usage: LISTING_PRICE=39 python3 build_all.py <repo>"""
import html, json, os, shutil, sys

OUT = os.path.abspath(sys.argv[1])
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.argv = [sys.argv[0], OUT]
import build as b
b.OUT = OUT
import build_v2 as v2
import build_blog as blog
import pages
import art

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

def topic(t):
    f = TOPIC_FILTER.get(t[0], {})
    q = []
    if f.get("issue"):
        q.append(("issue=" if f["issue"] in v2.CONCERNS else "q=") + f["issue"].replace(" ", "+"))
    if f.get("type"):
        q.append("type=" + f["type"])
    if f.get("online"):
        q.append("online=1")
    more = "/therapists/" + ("?" + "&".join(q) if q else "")
    pages.topic(b, t, dict(target="matches", more=more, limit=5, **f), more)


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
        body = '<section class="hero"><div class="wrap" style="padding-top:22px;padding-bottom:22px"><a href="/therapists/">Back to all therapists</a></div></section><div class="wrap" style="padding-top:28px;padding-bottom:64px" id="profile"><p class="muted">Loading…</p></div>'
        path = f"therapist/{t['id']}"
        b.page(path, title, desc, body, og_type="profile", scripts='<script src="/assets/directory.js?v=5"></script><script>CT.profile();</script>')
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
    b.page("terms", "Terms of use | Cheap Therapy", "Terms for using the Cheap Therapy directory and for therapist memberships.", open(os.path.join(HERE, "terms.main.html")).read())
    pages.home(b); pages.about(b); v2.search(); v2.profile(); v2.for_therapists()
    blog.index()
    for p in blog.POSTS:
        blog.article(p)
    for c in b.CITIES:
        pages.city(b, c)
    pages.ontario(b)
    pages.not_found(b)
    profiles()
    blog.sitemap(OUT)
    # real (non-sample) therapist pages go in the sitemap
    _real = [t for t in json.load(open(os.path.join(OUT, 'data', 'therapists.json'))) if not t.get('sample') and t.get('active') is not False]
    sm = open(os.path.join(OUT, "sitemap.xml")).read()
    extra = ""
    extra += "".join(f"  <url><loc>{b.SITE}/therapist/{t['id']}/</loc></url>\n" for t in _real)
    open(os.path.join(OUT, "sitemap.xml"), "w").write(sm.replace("</urlset>", extra + "</urlset>"))
    with open(os.path.join(OUT, "theme.css"), "w") as fh:
        fh.write(b.CSS.strip() + "\n")
    os.makedirs(os.path.join(OUT, "assets", "img"), exist_ok=True)
    for n in os.listdir(os.path.join(HERE, "img")):
        shutil.copy(os.path.join(HERE, "img", n), os.path.join(OUT, "assets", "" if n == "favicon.svg" else "img", n))
    art.write(OUT)
    shutil.copy(os.path.join(HERE, "directory.js"), os.path.join(OUT, "assets", "directory.js"))
    shutil.copy(os.path.join(HERE, "therapist-signup.js"), os.path.join(OUT, "functions", "api", "therapist-signup.js"))
    shutil.copy(os.path.join(HERE, "_middleware.js"), os.path.join(OUT, "functions", "_middleware.js"))
    # the bare template has no therapist of its own; the function in functions/therapist turns indexing on for real profiles
    fp = os.path.join(OUT, "therapist", "index.html")
    h = open(fp).read().replace('content="index,follow"', 'content="noindex,follow"', 1)
    open(fp, "w").write(h)
    import find_help  # noqa: F401  builds /find-help/
    print("built")
