#!/usr/bin/env python3
"""Generates the Cheap Therapy directory site into the repo folder given as argv[1]."""
import html, json, os, shutil, sys

OUT = sys.argv[1]
LISTING_PRICE = os.environ.get("LISTING_PRICE", "")  # e.g. "29" -> "$29 / month"; empty = "Pricing announced soon"

from theme import CSS, shell
import sys as _sys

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
    shell(_sys.modules[__name__], path, title, desc, body, extra_head, scripts, og_type)


def build_simple():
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
