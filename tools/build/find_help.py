#!/usr/bin/env python3
"""Free help plan page. Usage: python3 tools/build/find_help.py <repo>. Facts were checked on the services' own pages, December 2026."""
import os, sys
OUT = os.path.abspath(sys.argv[1]); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); sys.argv = [sys.argv[0], OUT]
import build as b
b.OUT = OUT
def q(name, title, items, hint=''):
    r = ''.join(f'<label class="hp-o"><input type="radio" name="{name}" value="{v}"><span>{t}</span></label>' for v, t in items)
    return f'<fieldset class="hp-q card" data-q="{name}"><legend>{title}</legend>{f"<p class=muted>{hint}</p>" if hint else ""}<div class="hp-os">{r}</div></fieldset>'
body = f'''<section class="hero"><div class="wrap" style="max-width:900px;padding-top:64px;padding-bottom:170px;text-align:center;display:flex;flex-direction:column;gap:18px;align-items:center">
<h1 style="font-size:54px">Can’t afford therapy?<br>Start here.</h1>
<p class="muted" style="font-size:19px;margin:0;max-width:660px">Ontario has free and low-cost help, but it’s hard to find. Answer five quick questions. You’ll get a short plan, with the right phone numbers and a message that’s ready to send.</p>
<div class="trust"><span>About two minutes</span><span>Free</span><span>Nothing is saved or sent</span></div></div></section>
<div class="wrap hp" style="max-width:820px;margin-top:-110px;position:relative;z-index:2;padding-bottom:72px">
<form id="hp">
{q('who','How old is the person who needs help?',[('u12','Under 12'),('teen','12 to 17'),('young','18 to 25'),('adult','26 or older')])}
{q('area','Where in Ontario?',[('toronto','Toronto'),('central','Peel, York, Barrie, Muskoka'),('west','Hamilton, Niagara, London, Waterloo, Windsor'),('durham','Durham, Peterborough'),('ottawa','Ottawa, Kingston, the east'),('ne','Sudbury, the northeast'),('nw','Thunder Bay, the northwest')])}
{q('what','What’s hardest at the moment?',[('mood','Anxiety, worry, panic or low mood'),('rel','My relationship or family'),('trauma','Something that happened to me'),('grief','A loss'),('sub','Alcohol, drugs or gambling'),('focus','Focus, ADHD'),('other','Something else, or I’m not sure'),('unsafe','Someone hurts or scares me at home'),('crisis','I think about ending my life')])}
{q('pay','What could you pay for one session?',[('0','Nothing right now'),('60','Up to $60'),('100','Up to $100'),('more','More than $100')])}
{q('ben','Do you have benefits from a job, a school or a family member?',[('yes','Yes'),('stu','I’m a college or university student'),('no','No'),('dk','I don’t know')])}
</form>
<div id="plan" tabindex="-1" hidden></div>
<p class="tiny" style="margin-top:28px">This page gives general information. It isn’t medical advice, and it can’t tell you what’s wrong. We’re not connected with the services in your plan, and nobody pays to be in it. We checked them in December 2026. Hours and rules change, so look at their own page first. Your answers stay in your browser.</p>
</div>'''
css = '''<style>.hp-q{display:block;border:0;margin:0 0 16px;padding:22px 24px}.hp-q legend{float:left;width:100%;font:600 23px/1.2 Fraunces,Georgia,serif;margin-bottom:14px;padding:0}.hp-os{display:flex;clear:both;flex-wrap:wrap;gap:10px}.hp-o{position:relative;cursor:pointer}.hp-o input{position:absolute;opacity:0;inset:0}.hp-o span{display:inline-flex;align-items:center;min-height:46px;padding:9px 18px;border:1px solid #C9D7E3;border-radius:23px;background:#fff;font-weight:500}.hp-o:hover span{border-color:var(--sea)}.hp-o input:checked+span{background:var(--sea);color:#fff;border-color:var(--sea)}.hp-o input:focus-visible+span{outline:3px solid #E08A1E;outline-offset:3px}
#plan{outline:0;scroll-margin-top:90px}#plan h2{font-size:38px;margin:26px 0 16px}.st{margin:0 0 16px;padding:24px 26px}.st .n{display:inline-block;font-weight:700;color:#0F4E8C;margin-bottom:4px}.st h3{font:600 25px/1.2 Fraunces,Georgia,serif;margin:0 0 8px}.st p{margin:0 0 12px}.st .chips{margin-top:4px}.st pre{white-space:pre-wrap;font:16px/1.6 Inter,system-ui,sans-serif;background:var(--foam);border:1px solid var(--line);border-radius:16px;padding:16px 18px;margin:0 0 14px}.st.now{background:#0F3D66;color:#fff;border:0}.st.now .n,.st.now a:not(.btn){color:#FFE2B2}@media print{header,footer,.crisis,form,.hero,.noprint{display:none!important}.hp{margin:0!important}}@media(max-width:600px){.hero h1{font-size:40px!important}#plan h2{font-size:31px}}</style>'''
b.page('find-help', 'Free and low-cost therapy in Ontario: get your plan | Cheap Therapy', 'Can’t afford therapy? Answer five questions and get a plan with free and low-cost help in Ontario that fits your age, area and budget. Nothing is saved.', body, extra_head=css, scripts='<script src="/assets/find-help.js?v=1"></script>')
