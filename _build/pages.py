# -*- coding: utf-8 -*-
"""Content and structure for cloudrock.ng. Edit here, then run build.py."""

CDN = "https://d8j0ntlcm91z4.cloudfront.net/user_3IYChrLEOw1reeW33EZHHh6ierJ/"

IMG = {
    "office":        (CDN + "hf_20260830_150016_187f9e68-d91a-4467-af92-24032886ebca_min.webp", "/assets/office.webp"),
    "manufacturing": (CDN + "hf_20260830_150016_2ceaff1f-c65b-4316-965f-e12395be5408_min.webp", "/assets/manufacturing.webp"),
    "retail":        (CDN + "hf_20260830_150015_7c8cf1d5-e133-42ea-98ed-232ed8b7847d_min.webp", "/assets/retail.webp"),
    "hospitality":   (CDN + "hf_20260830_150016_a44d5ec9-41a8-4248-af28-1af367929901_min.webp", "/assets/hospitality.webp"),
    "logistics":     (CDN + "hf_20260830_150016_d61a5b7c-d6ce-4a43-a074-3e092bceddf8_min.webp", "/assets/logistics.webp"),
    "team":          (CDN + "hf_20260830_150016_2ff5671f-5bc8-4053-9bfb-3f01343b37ec_min.webp", "/assets/team.webp"),
    "dashboard":     (CDN + "hf_20260830_150016_af6f8fff-6ebb-4562-b25d-f804c7e3a4eb_min.webp", "/assets/dashboard.webp"),
}

HERO_VIDEO = CDN + "hf_20260830_145955_9ee26733-04b2-4dc7-9266-46a094802cd7.mp4"   # filled in by build-time replacement

SITE = {
    "origin": "https://cloudrock.ng",
    "email": "connect@cloudrock.ng",
    "phone": "(+234) 814 7630 280",
    "phone_href": "+2348147630280",
    "address": "4th Floor, Nigerian Institute of Surveyors, 123 Assbifi Road, "
               "Central Business District, Alausa, Ikeja, 100278 Lagos, Nigeria",
    "address_short": "Ikeja, Lagos, Nigeria",
    "cta": "Book a working session",
    "cta_url": "/contact/",
    "og_image": "https://cloudrock.ng/assets/og-cover.png",
    # Paste the Turnstile site key here to switch the widget on. Public by
    # design. Leave empty and the form still works, with the silent checks only.
    "turnstile_sitekey": "",
    "footer_blurb": "ERPNext and Zoho implementation for Nigerian businesses. "
                    "We scope it properly, configure it to how you actually work, "
                    "train your people and stay after go-live.",
}

NAV = [
    {"label": "About", "url": "/about/"},
    {"label": "Services", "children": [
        {"label": "Business Applications", "url": "/services/business-applications/",
         "blurb": "Scoping, configuration, data, training and support"},
        {"label": "Cloud Services", "url": "/services/cloud/",
         "blurb": "Hosting, migration, DevOps and managed operations"},
        {"label": "Digital Consulting", "url": "/services/digital-consulting/",
         "blurb": "Process review before software, not after"},
    ]},
    {"label": "Solutions", "children": [
        {"label": "ERPNext", "url": "/solutions/erpnext/",
         "blurb": "Full open-source ERP, implemented and supported"},
        {"label": "Zoho Workplace", "url": "/solutions/zoho-workplace/",
         "blurb": "Mail, docs and collaboration on one licence"},
        {"label": "Microsoft Azure", "url": "/solutions/microsoft-azure/",
         "blurb": "Cloud strategy, migration and cloud-native builds"},
    ]},
    {"label": "Industries", "children": [
        {"label": "Manufacturing", "url": "/industries/manufacturing/",
         "blurb": "Production, BOMs, stock and costing"},
        {"label": "Retail", "url": "/industries/retail/",
         "blurb": "POS, inventory accuracy and multi-outlet"},
        {"label": "Hospitality", "url": "/industries/hospitality/",
         "blurb": "Front desk, folios and outlet billing"},
        {"label": "Logistics", "url": "/industries/logistics/",
         "blurb": "Fleet, warehousing and delivery costing"},
    ]},
    {"label": "Work", "url": "/work/"},
    {"label": "How we work", "url": "/how-we-work/"},
    {"label": "Insights", "url": "/insights/"},
]

FOOTER_COLS = [
    {"title": "Services", "links": [
        ("Business Applications", "/services/business-applications/"),
        ("Cloud Services", "/services/cloud/"),
        ("Digital Consulting", "/services/digital-consulting/"),
    ]},
    {"title": "Solutions", "links": [
        ("ERPNext", "/solutions/erpnext/"),
        ("Zoho Workplace", "/solutions/zoho-workplace/"),
        ("Microsoft Azure", "/solutions/microsoft-azure/"),
    ]},
    {"title": "Industries", "links": [
        ("Manufacturing", "/industries/manufacturing/"),
        ("Retail", "/industries/retail/"),
        ("Hospitality", "/industries/hospitality/"),
        ("Logistics", "/industries/logistics/"),
    ]},
    {"title": "Company", "links": [
        ("About", "/about/"),
        ("Our work", "/work/"),
        ("How we work", "/how-we-work/"),
        ("Insights", "/insights/"),
        ("Contact", "/contact/"),
    ]},
]


TURNSTILE = (
    f'<div class="cf-turnstile" data-sitekey="{SITE["turnstile_sitekey"]}" '
    f'data-theme="light" data-size="flexible" data-action="contact"></div>'
    if SITE["turnstile_sitekey"] else
    '<!-- Turnstile off: set turnstile_sitekey in _build/pages.py to enable -->'
)
TURNSTILE_SCRIPT = (
    '<script src="https://challenges.cloudflare.com/turnstile/v0/api.js" async defer></script>'
    if SITE["turnstile_sitekey"] else ''
)


# ───────────────────────── components ─────────────────────────

def arrow(text, url, cls="arrow"):
    return (f'<a class="{cls}" href="{url}">{text}'
            f'<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg></a>')


def img(key, alt, cls="", sizes=""):
    src, local = IMG[key]
    return (f'<img{" class=" + chr(34) + cls + chr(34) if cls else ""} src="{src}" '
            f'data-local="{local}" alt="{alt}" loading="lazy" decoding="async"{sizes}>')


def phero(eyebrow, h1, lede, crumbs):
    trail = ''.join(f'<a href="{u}">{t}</a><i>/</i>' for t, u in crumbs[:-1]) + f'<span>{crumbs[-1][0]}</span>'
    return f'''
<section class="phero">
  <div class="wrap phero__inner">
    <nav class="crumb" aria-label="Breadcrumb"><a href="/">Home</a><i>/</i>{trail}</nav>
    <p class="eyebrow">{eyebrow}</p>
    <h1>{h1}</h1>
    <p class="lede">{lede}</p>
  </div>
</section>'''


def band(h2, p, cta_text="Book a working session", cta_url="/contact/"):
    return f'''
<section class="section section--tight">
  <div class="wrap">
    <div class="band rise">
      <div class="band__inner">
        <div><h2>{h2}</h2><p>{p}</p></div>
        <a class="btn" href="{cta_url}">{cta_text}</a>
      </div>
    </div>
  </div>
</section>'''


def cards(items, cols=3, link_style=False):
    out = []
    for it in items:
        ico = ''
        if it.get('ico'):
            ico = (f'<div class="card__ico {it.get("ico_cls", "")}">'
                   f'<svg viewBox="0 0 24 24" aria-hidden="true">{it["ico"]}</svg></div>')
        no = f'<div class="card__no">{it["no"]}</div>' if it.get('no') else ''
        link = arrow(it['link_text'], it['url']) if it.get('url') else ''
        tag = 'a' if (it.get('url') and link_style) else 'div'
        href = f' href="{it["url"]}"' if tag == 'a' else ''
        cls = 'card rise card--link' if tag == 'a' else 'card rise'
        out.append(f'<{tag} class="{cls}"{href}>{no}{ico}<h3>{it["h"]}</h3>'
                   f'<p>{it["p"]}</p>{"" if tag == "a" else link}</{tag}>')
    return f'<div class="grid grid--{cols}">' + ''.join(out) + '</div>'


def rows(items):
    out = []
    for i, it in enumerate(items, 1):
        out.append(f'<div class="row rise"><div class="row__no">{i:02d}</div>'
                   f'<h3>{it["h"]}</h3><p>{it["p"]}</p></div>')
    return '<div class="rows">' + ''.join(out) + '</div>'


def split(copy, media_key, alt, rev=False, ratio=""):
    src, local = IMG[media_key]
    return f'''
<div class="split{' split--rev' if rev else ''}">
  <div class="split__copy rise">{copy}</div>
  <figure class="split__media rise"{ratio}>
    <img src="{src}" data-local="{local}" alt="{alt}" loading="lazy" decoding="async">
  </figure>
</div>'''


ICO = {
    "layers": '<path d="M12 2l9 5-9 5-9-5 9-5z"/><path d="M3 12l9 5 9-5"/><path d="M3 17l9 5 9-5"/>',
    "cloud": '<path d="M17.5 19a4.5 4.5 0 0 0 .5-8.97A6 6 0 0 0 6.1 11 4 4 0 0 0 7 19h10.5z"/>',
    "compass": '<circle cx="12" cy="12" r="9"/><path d="M15.5 8.5l-2 5-5 2 2-5 5-2z"/>',
    "chart": '<path d="M3 3v18h18"/><path d="M7 15l4-5 3 3 5-7"/>',
    "shield": '<path d="M12 3l8 4v6c0 5-3.5 7.5-8 8-4.5-.5-8-3-8-8V7l8-4z"/><path d="M9 12l2 2 4-4"/>',
    "users": '<circle cx="9" cy="8" r="3.2"/><path d="M2.5 20a6.5 6.5 0 0 1 13 0"/><path d="M17 5.2a3.2 3.2 0 0 1 0 5.6"/><path d="M18 14.4a6.5 6.5 0 0 1 3.5 5.6"/>',
    "box": '<path d="M21 8l-9-5-9 5v8l9 5 9-5V8z"/><path d="M3 8l9 5 9-5"/><path d="M12 13v8"/>',
    "gear": '<circle cx="12" cy="12" r="3"/><path d="M19.4 15a1.6 1.6 0 0 0 .3 1.8l.1.1a2 2 0 1 1-2.8 2.8l-.1-.1a1.6 1.6 0 0 0-2.7 1.1V21a2 2 0 1 1-4 0v-.1A1.6 1.6 0 0 0 7.9 19l-.1.1A2 2 0 1 1 5 16.3l.1-.1A1.6 1.6 0 0 0 4 13.5H4a2 2 0 1 1 0-4h.1A1.6 1.6 0 0 0 5.2 6.8L5.1 6.7A2 2 0 1 1 7.9 3.9l.1.1a1.6 1.6 0 0 0 1.8.3H10a1.6 1.6 0 0 0 1-1.5V2a2 2 0 1 1 4 0v.1a1.6 1.6 0 0 0 2.7 1.1l.1-.1A2 2 0 1 1 20.6 6l-.1.1a1.6 1.6 0 0 0-.3 1.8V8a1.6 1.6 0 0 0 1.5 1H22a2 2 0 1 1 0 4h-.1a1.6 1.6 0 0 0-1.5 1z"/>',
    "phone": '<path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1 1 .4 1.9.7 2.8a2 2 0 0 1-.5 2.1L8.1 9.9a16 16 0 0 0 6 6l1.3-1.2a2 2 0 0 1 2.1-.5c.9.3 1.8.6 2.8.7a2 2 0 0 1 1.7 2z"/>',
    "mail": '<rect x="2" y="4" width="20" height="16" rx="2"/><path d="M2 7l10 6 10-6"/>',
    "pin": '<path d="M20 10c0 6-8 12-8 12s-8-6-8-12a8 8 0 0 1 16 0z"/><circle cx="12" cy="10" r="3"/>',
    "clock": '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
}


# ───────────────────────────── pages ─────────────────────────────

PAGES = []


def page(url, title, description, body, schema=""):
    PAGES.append({"url": url, "title": title, "description": description,
                  "body": body, "schema": schema})


# ── HOME ──────────────────────────────────────────────────────
page("/",
     "Cloudrock Technologies | ERPNext & Zoho implementation in Lagos, Nigeria",
     "Cloudrock implements ERPNext and Zoho for Nigerian businesses. Structured discovery, "
     "configuration to how you actually work, training and support after go-live.",
     f'''
<section class="hero">
  <div class="hero__grid" aria-hidden="true"></div>
  <div class="hero__glow" aria-hidden="true"></div>
  <div class="wrap hero__inner">
    <div class="hero__copy">
      <p class="eyebrow rise">ERPNext &amp; Zoho partner &middot; Lagos</p>
      <h1 class="rise">Get off spreadsheets. Onto a system that matches how you actually work.</h1>
      <p class="lede rise">Cloudrock scopes, configures and supports ERPNext and Zoho for Nigerian
      businesses. We start with a structured requirements review, not a licence quote, so the
      system you go live on is the one your team will actually use.</p>
      <div class="hero__actions rise">
        <a class="btn" href="/contact/">Book a working session</a>
        <a class="btn btn--ghost" href="/work/">See our work</a>
      </div>
    </div>
    <figure class="hero__media rise">
      <img src="{IMG['office'][0]}" data-local="{IMG['office'][1]}" alt="Cloudrock consultants reviewing an ERPNext dashboard" width="1200" height="900" fetchpriority="high" decoding="async">
      <video id="heroVideo" muted playsinline loop preload="none" aria-hidden="true">
        <source src="/assets/hero-film.mp4" type="video/mp4">
        <source src="{HERO_VIDEO}" type="video/mp4">
      </video>
    </figure>
  </div>
</section>

<div class="trust">
  <div class="wrap trust__inner">
    <span class="trust__label">Delivering for</span>
    <div class="trust__names">
      <span>Nutrichem</span><span>Greenlife Pharmaceuticals</span><span>Polad Confectionaries</span>
      <span>AmazFam</span><span>Exotic Pet Cafe</span><span>FrontdeskExperts</span>
    </div>
  </div>
</div>

<section class="section">
  <div class="wrap">
    <div class="sechead rise">
      <p class="eyebrow">What we do</p>
      <h2>Three ways we get a business onto software that holds.</h2>
      <p>Most of our work is ERPNext and Zoho, end to end. Some clients need the cloud
      underneath it. Others need the process fixed before any software is chosen.</p>
    </div>
    {cards([
        {"h": "Business Applications", "ico": ICO["layers"],
         "p": "ERPNext and Zoho implementation: requirements analysis, configuration, data migration, training and support after go-live.",
         "url": "/services/business-applications/", "link_text": "How we implement"},
        {"h": "Cloud Services", "ico": ICO["cloud"], "ico_cls": "card__ico--blue",
         "p": "Hosting, migration and managed operations for the systems we implement, plus DevOps for teams building their own.",
         "url": "/services/cloud/", "link_text": "Cloud services"},
        {"h": "Digital Consulting", "ico": ICO["compass"],
         "p": "A structured look at how the business actually runs before anyone talks about software. Sometimes the answer is not a new system.",
         "url": "/services/digital-consulting/", "link_text": "Our approach"},
    ], 3, link_style=True)}
  </div>
</section>

<section class="section section--mist">
  <div class="wrap">
    {split(f"""
      <p class="eyebrow">Why Cloudrock</p>
      <h2>ERP projects fail in the scoping, not the software.</h2>
      <p>Every prospect goes through a structured requirements questionnaire before we quote
      anything. It surfaces the things that quietly destroy ERP projects: how many entities,
      how many warehouses, which bank accounts need reconciliation, whether payroll carries
      statutory deductions, and where your process does not match the software's assumptions.</p>
      <p>That is why our quotes are built rather than guessed, and why our timelines hold.</p>
      <ul class="ticks">
        <li>Requirements captured in writing before a price is given</li>
        <li>Configured to your process, not a generic template</li>
        <li>Your data migrated and reconciled, not dumped</li>
        <li>Training for the people who will use it daily</li>
        <li>Named support contacts after go-live, not a ticket queue</li>
      </ul>
      {arrow("How we work", "/how-we-work/")}
    """, "dashboard", "An ERPNext dashboard on a laptop in a Lagos office")}
  </div>
</section>

<section class="section">
  <div class="wrap">
    <div class="sechead sechead--center rise">
      <p class="eyebrow">By the numbers</p>
      <h2>A delivery business, built one reference at a time.</h2>
    </div>
    <div class="stats stats--3 rise">
      <div class="stat"><b data-count="2022">2022</b><span>Founded in Lagos</span></div>
      <div class="stat"><b data-count="12">12</b><span>Specialists on the team</span></div>
      <div class="stat stat--accent"><b>ERPNext</b><span>and Zoho, end to end</span></div>
    </div>
  </div>
</section>

<section class="section section--mist">
  <div class="wrap">
    <div class="sechead rise">
      <p class="eyebrow">Solutions</p>
      <h2>The platforms we implement, and why.</h2>
      <p>We are deliberately narrow. We would rather be genuinely deep in three platforms than
      shallow across twenty.</p>
    </div>
    {cards([
        {"h": "ERPNext", "ico": ICO["box"],
         "p": "Open-source ERP covering accounts, stock, manufacturing, CRM, HR and projects. No per-user licence trap, and the source is yours.",
         "url": "/solutions/erpnext/", "link_text": "ERPNext with Cloudrock"},
        {"h": "Zoho Workplace", "ico": ICO["mail"], "ico_cls": "card__ico--blue",
         "p": "Business email, documents, chat and meetings on one affordable licence, with migration from Google or Microsoft handled.",
         "url": "/solutions/zoho-workplace/", "link_text": "Zoho Workplace"},
        {"h": "Microsoft Azure", "ico": ICO["cloud"], "ico_cls": "card__ico--blue",
         "p": "Cloud strategy, migration and cloud-native development for businesses standardising on Microsoft.",
         "url": "/solutions/microsoft-azure/", "link_text": "Azure services"},
    ], 3, link_style=True)}
  </div>
</section>

<section class="section">
  <div class="wrap">
    <div class="sechead rise">
      <p class="eyebrow">Industries</p>
      <h2>We have sat inside these operations.</h2>
      <p>Sector knowledge is the difference between configuring a system and understanding
      what the numbers are supposed to mean.</p>
    </div>
    {cards([
        {"h": "Manufacturing", "p": "Bills of materials, work orders, batch traceability and true production costing.",
         "url": "/industries/manufacturing/", "link_text": "Manufacturing"},
        {"h": "Retail", "p": "Point of sale, stock accuracy across outlets, supplier credit and reorder discipline.",
         "url": "/industries/retail/", "link_text": "Retail"},
        {"h": "Hospitality", "p": "Front desk, room folios, outlet billing and one ledger across the property.",
         "url": "/industries/hospitality/", "link_text": "Hospitality"},
        {"h": "Logistics", "p": "Fleet and trip costing, warehousing, delivery status and customer billing.",
         "url": "/industries/logistics/", "link_text": "Logistics"},
    ], 4, link_style=True)}
  </div>
</section>
''' + band("Bring us your messiest process.",
           "A working session costs you an hour and gets you a written view of what an "
           "implementation would actually involve. No licence pitch."),
     schema='''{"@context":"https://schema.org","@type":"Organization","name":"Cloudrock Technologies","url":"https://cloudrock.ng","email":"connect@cloudrock.ng","telephone":"+2348147630280","foundingDate":"2022","address":{"@type":"PostalAddress","streetAddress":"4th Floor, Nigerian Institute of Surveyors, 123 Assbifi Road, Central Business District, Alausa","addressLocality":"Ikeja","addressRegion":"Lagos","postalCode":"100278","addressCountry":"NG"},"description":"ERPNext and Zoho implementation and consulting for Nigerian businesses."}''')


# ── ABOUT ─────────────────────────────────────────────────────
page("/about/",
     "About Cloudrock Technologies | ERP implementation partner in Lagos",
     "Founded in 2022, Cloudrock is a team of 12 delivering ERPNext and Zoho "
     "implementations for Nigerian businesses from Lagos, Nigeria.",
     phero("About us",
           "We started with one client who could not afford a big systems integrator.",
           "Cloudrock Technologies was founded in 2022 to give Nigerian businesses a serious "
           "ERP option without enterprise pricing. Today we are a team of twelve delivering "
           "ERPNext and Zoho implementations from Lagos, Nigeria.",
           [("About", "/about/")]) + f'''
<section class="section">
  <div class="wrap">
    <div class="stats stats--3 rise">
      <div class="stat"><b data-count="2022">2022</b><span>Founded in Lagos</span></div>
      <div class="stat"><b data-count="12">12</b><span>Specialists on the team</span></div>
      <div class="stat stat--accent"><b>ERPNext</b><span>and Zoho, end to end</span></div>
    </div>
  </div>
</section>

<section class="section section--mist">
  <div class="wrap">
    {split("""
      <p class="eyebrow">The story</p>
      <h2>One delivery became the reference that won the next one.</h2>
      <p>It began the way most consulting businesses begin, with one client and no brand. A
      Nigerian company needed to get off spreadsheets and could not justify a large systems
      integrator. We scoped the work, configured the system, ran the training and supported it
      after go-live.</p>
      <p>What we built after that was less about ERP and more about turning delivery into
      something repeatable: a discovery process every prospect goes through, a pricing model
      built from a blended day rate rather than guessed, and a support and hosting base that
      renews annually instead of starting from zero each year.</p>
      <p>Work that used to sit entirely with the founder now runs through colleagues who handle
      requirement gathering, client briefs and engineering delivery.</p>
    """, "team", "The Cloudrock team working together in the Lagos office")}
  </div>
</section>

<section class="section">
  <div class="wrap">
    <div class="sechead rise">
      <p class="eyebrow">What we believe</p>
      <h2>Four things we will not trade away.</h2>
    </div>
    {cards([
        {"h": "Scope before price", "no": "01",
         "p": "We will not quote an ERP implementation from a phone call. The questionnaire comes first, always, even when it costs us the speed advantage."},
        {"h": "The numbers must be right", "no": "02",
         "p": "A system that produces confident wrong numbers is worse than the spreadsheet it replaced. We reconcile migrated data before we call anything done."},
        {"h": "Train the people, not the room", "no": "03",
         "p": "Adoption fails when only the project team understands the system. We train the people who touch it daily, in their own process language."},
        {"h": "Stay after go-live", "no": "04",
         "p": "Go-live is the middle of the project, not the end. Support is a named person who knows your configuration, not a queue."},
    ], 2)}
  </div>
</section>

<section class="section section--mist">
  <div class="wrap wrap--narrow">
    <div class="sechead rise">
      <p class="eyebrow">Where we are</p>
      <h2>Lagos based, on site when it matters.</h2>
      <p>ERP work needs people in the room during discovery, training and go-live week. We are
      in Lagos, Nigeria, and we travel to client sites across the country for the parts of an
      implementation that cannot be done over a call.</p>
    </div>
    {arrow("Get in touch", "/contact/")}
  </div>
</section>
''' + band("Want to know whether we are the right fit?",
           "The fastest way to find out is a working session on your actual process."))


# ── SERVICES: BUSINESS APPLICATIONS ───────────────────────────
page("/services/business-applications/",
     "Business Application Services | ERPNext & Zoho implementation | Cloudrock",
     "Our implementation method: functional analysis, project management, data conversion, "
     "training and ongoing support for ERPNext and Zoho.",
     phero("Services",
           "Business Application Services",
           "We implement and support cloud business applications for small and mid-size "
           "companies. A successful implementation needs a real understanding of your business "
           "process first, so our method starts with analysis and ends with support that lasts.",
           [("Business Applications", "/services/business-applications/")]) + f'''
<section class="section">
  <div class="wrap">
    <div class="sechead rise">
      <p class="eyebrow">Our method</p>
      <h2>Five stages, in this order, every time.</h2>
      <p>Skipping any one of them is how ERP projects end up over budget, late, or quietly
      abandoned six months after go-live.</p>
    </div>
    {rows([
        {"h": "Functional analysis",
         "p": "A structured review of your current operations, supporting processes and future requirements, combined with a technical assessment of the systems you already run. It stops us recommending things that duplicate what you have, or changes that would block where you are going."},
        {"h": "Project management",
         "p": "One plan, one owner, and a schedule with named client-side responsibilities. Most implementation delays are client-side decisions waiting on someone, so we make those visible from week one."},
        {"h": "Data conversion",
         "p": "Chart of accounts, opening balances, item masters, customers, suppliers and history. Migrated, then reconciled against your existing records before anyone signs off. Bad opening data is the single most common reason a new ERP is distrusted."},
        {"h": "Training",
         "p": "Role-based sessions for the people who use the system daily, taught in your process language rather than the software's. Plus a written runbook your team keeps."},
        {"h": "Ongoing support",
         "p": "A named contact who knows your configuration, a defined response commitment, and the option of a retained block of days for the changes every business needs in its first year."},
    ])}
  </div>
</section>

<section class="section section--mist">
  <div class="wrap">
    {split("""
      <p class="eyebrow">What it covers</p>
      <h2>Financials, supply chain and workforce in one system.</h2>
      <p>We have delivered tailor-made solutions on both on-premise and cloud platforms for
      businesses of every size, and we specialise in small and mid-size companies across
      multiple verticals.</p>
      <p>The scope is usually the same shape: get the accounting right, get stock accurate,
      get the people processes off paper, then connect them so the reports mean something.</p>
      <ul class="ticks">
        <li>Financial accounting, tax and bank reconciliation</li>
        <li>Inventory, warehousing and procurement</li>
        <li>Sales, CRM and customer billing</li>
        <li>HR, payroll and leave</li>
        <li>Projects, assets and helpdesk</li>
      </ul>
    """, "dashboard", "ERPNext modules on screen", rev=True)}
  </div>
</section>
''' + band("Start with the questionnaire.",
           "It takes about thirty minutes to complete and it is the fastest way to get a "
           "realistic scope and price rather than a range."))


# ── SERVICES: CLOUD ───────────────────────────────────────────
page("/services/cloud/",
     "Cloud Services | Hosting, migration and managed operations | Cloudrock",
     "Cloud hosting, migration, DevOps and managed operations for the business systems "
     "we implement, priced for Nigerian small and mid-size businesses.",
     phero("Services",
           "Cloud Services",
           "The alternative to buying servers you will outgrow or under-use. We host and run "
           "the systems we implement, migrate what you already have, and hand over cleanly "
           "if you would rather run it yourself.",
           [("Cloud Services", "/services/cloud/")]) + f'''
<section class="section">
  <div class="wrap">
    <div class="sechead rise">
      <p class="eyebrow">Why it matters here</p>
      <h2>Four practical reasons, not four buzzwords.</h2>
    </div>
    {cards([
        {"h": "Scale when you actually grow", "ico": ICO["chart"],
         "p": "Add outlets, users and storage as the business needs them, without a capital request and a three-month lead time on hardware."},
        {"h": "Pay for what you use", "ico": ICO["clock"], "ico_cls": "card__ico--blue",
         "p": "No idle server depreciating in a cupboard. Hosting is a line item you can forecast and we quote it separately from implementation so you can see it."},
        {"h": "Security you can point to", "ico": ICO["shield"],
         "p": "Managed backups with tested restores, access control per role, and patching that actually happens on a schedule."},
        {"h": "Works from anywhere", "ico": ICO["users"], "ico_cls": "card__ico--blue",
         "p": "Branch managers, field staff and your accountant see the same live data, which is the entire point of leaving spreadsheets behind."},
    ], 2)}
  </div>
</section>

<section class="section section--mist">
  <div class="wrap">
    <div class="sechead rise">
      <p class="eyebrow">What we run</p>
      <h2>From a single ERP instance to a managed estate.</h2>
    </div>
    {rows([
        {"h": "Cloud infrastructure", "p": "Migration planning and execution, network and access design, backup and restore, and documented disaster recovery you have actually tested."},
        {"h": "Cloud and SaaS operations", "p": "Monitoring, performance tuning, patching, capacity review and a service level you can hold us to."},
        {"h": "Cloud development", "p": "Solution design, integration between systems, connectors, and the data pipelines that make reporting possible."},
        {"h": "DevOps", "p": "Build and release automation, environment management, and continuous monitoring for teams shipping their own software."},
        {"h": "Cloud consulting", "p": "Assessment, architecture review, cost analysis and optimisation, for businesses already in the cloud and paying too much for it."},
    ])}
  </div>
</section>
''' + band("Not sure whether to host or self-manage?",
           "We will lay out both options with real numbers for your size of business."))


# ── SERVICES: DIGITAL CONSULTING ──────────────────────────────
page("/services/digital-consulting/",
     "Digital Consulting | Process review before software | Cloudrock Technologies",
     "Discover, elaborate, optimise. A structured look at how your business actually runs "
     "before anyone chooses software.",
     phero("Services",
           "Digital Consulting",
           "Sometimes the honest answer is that you do not need a new system, you need three "
           "processes fixed. We would rather tell you that early than sell you an "
           "implementation that cannot succeed.",
           [("Digital Consulting", "/services/digital-consulting/")]) + f'''
<section class="section">
  <div class="wrap">
    <div class="sechead rise">
      <p class="eyebrow">Approach</p>
      <h2>Discover, elaborate, optimise.</h2>
      <p>Three stages, each with something written at the end of it that you own whether or
      not you go further with us.</p>
    </div>
    {cards([
        {"h": "Discover", "no": "01",
         "p": "Our consultants investigate the actual problem in your product, service or operation, talking to the people doing the work rather than only the people managing it."},
        {"h": "Elaborate", "no": "02",
         "p": "We specify the solution in enough detail to be costed and built, including what stays manual and why. Specification is where scope creep is prevented."},
        {"h": "Optimise", "no": "03",
         "p": "As delivery progresses we review technical readiness, tighten the process and set up the testing and improvement rhythm your team will keep after we leave."},
    ], 3)}
  </div>
</section>

<section class="section section--mist">
  <div class="wrap">
    {split("""
      <p class="eyebrow">What you get</p>
      <h2>Consulting that ends in a decision, not a deck.</h2>
      <p>We work with companies of every size on specific business challenges rather than
      general transformation programmes. The engagement is short, the output is concrete, and
      the recommendation is allowed to be that you should not spend money yet.</p>
      <ul class="ticks">
        <li>A written map of how the process actually runs today</li>
        <li>The specific failure points, ranked by what they cost you</li>
        <li>Options with realistic cost and time, including doing nothing</li>
        <li>A recommendation with the reasoning shown</li>
      </ul>
    """, "office", "Cloudrock consultants in a working session", rev=True)}
  </div>
</section>
''' + band("Bring a process that is not working.",
           "One session, your real numbers, and an honest read on whether software fixes it."))



# ── SOLUTIONS: ERPNEXT ────────────────────────────────────────
page("/solutions/erpnext/",
     "ERPNext implementation in Nigeria | Cloudrock Technologies",
     "ERPNext implementation, customisation, hosting and support from Cloudrock. "
     "Full open-source ERP without per-user licence costs.",
     phero("Solutions",
           "ERPNext, implemented properly",
           "ERPNext covers accounting, stock, manufacturing, CRM, HR and projects in one "
           "open-source system. The software is free. Making it fit your business is the work, "
           "and that is what we do.",
           [("ERPNext", "/solutions/erpnext/")]) + f'''
<section class="section">
  <div class="wrap">
    <div class="sechead rise">
      <p class="eyebrow">Modules</p>
      <h2>What you can run on it.</h2>
      <p>We implement the modules your business needs and leave the rest switched off. A
      smaller, well configured system beats a complete one nobody trusts.</p>
    </div>
    {cards([
        {"h": "Financial accounting", "p": "Multi-company chart of accounts, tax, bank reconciliation and period close that produces statements you can file."},
        {"h": "Stock and warehousing", "p": "Multi-warehouse inventory, batch and serial tracking, stock counts and valuation that survives an audit."},
        {"h": "Buying and selling", "p": "Quotations, orders, receipts and invoicing with approval flows that match who is actually allowed to approve what."},
        {"h": "Manufacturing", "p": "Bills of materials, work orders, subcontracting and production costing at the level your margins need."},
        {"h": "CRM", "p": "Leads, opportunities and the pipeline visibility that makes a sales meeting about facts rather than recollection."},
        {"h": "HR and payroll", "p": "Employee records, leave, attendance and payroll runs configured for Nigerian statutory deductions."},
        {"h": "Projects", "p": "Tasks, timesheets and project profitability, so you learn which jobs actually make money."},
        {"h": "Assets", "p": "Asset register, depreciation schedules and maintenance history in the same ledger as everything else."},
        {"h": "Helpdesk and web", "p": "Customer ticketing and a website or portal that reads from the same data as the back office."},
    ], 3)}
  </div>
</section>

<section class="section section--mist">
  <div class="wrap">
    {split("""
      <p class="eyebrow">Why ERPNext</p>
      <h2>No licence trap, and the system stays yours.</h2>
      <p>ERPNext is open source. There is no per-user licence escalating every time you hire,
      and no vendor able to hold your data hostage at renewal. For a growing Nigerian business
      paying in naira, that difference compounds every year.</p>
      <p>It is also genuinely complete. Most mid-size companies we work with can retire three
      or four separate tools on day one.</p>
      <ul class="ticks">
        <li>No per-user licence fees as the team grows</li>
        <li>Customisable to your process without a vendor gatekeeper</li>
        <li>Hosted by us or on your own infrastructure</li>
        <li>An implementation partner in your timezone</li>
      </ul>
    """, "dashboard", "ERPNext running on a laptop", rev=True)}
  </div>
</section>
''' + band("See it running on your own numbers.",
           "We will set up a demo with your chart of accounts and a slice of your real data, "
           "which tells you far more than a generic walkthrough.",
           "Book a demo"))


# ── SOLUTIONS: ZOHO ───────────────────────────────────────────
page("/solutions/zoho-workplace/",
     "Zoho Workplace for Nigerian businesses | Cloudrock Technologies",
     "Business email, documents, chat and meetings on one affordable licence. "
     "Migration from Google or Microsoft handled by Cloudrock.",
     phero("Solutions",
           "Zoho Workplace",
           "Email, instant messaging, documents, storage and meetings in one suite, at a price "
           "that makes sense when you are paying in naira. We handle migration from Gmail or "
           "Microsoft 365 without losing mail or breaking calendars.",
           [("Zoho Workplace", "/solutions/zoho-workplace/")]) + f'''
<section class="section">
  <div class="wrap">
    <div class="sechead rise">
      <p class="eyebrow">The suite</p>
      <h2>Nine tools, one licence, one admin console.</h2>
    </div>
    {cards([
        {"h": "Mail", "p": "Secure, ad-free business email on your own domain, with the admin controls an IT lead actually needs."},
        {"h": "Cliq", "p": "Team messaging and channels, so operational chatter stops living in personal WhatsApp."},
        {"h": "WorkDrive", "p": "Shared document storage with real permissions and version history."},
        {"h": "Writer", "p": "Word processing with live collaboration and clean export."},
        {"h": "Sheet", "p": "Spreadsheets that several people can work in at once without emailing versions around."},
        {"h": "Show", "p": "Presentations, built and broadcast from the browser."},
        {"h": "Meeting", "p": "Online meetings and webinars with screen sharing and Q and A."},
        {"h": "Connect", "p": "An internal collaboration space for teams, resources and announcements."},
        {"h": "Showtime", "p": "Live online training with learner engagement, useful if you run customer or staff onboarding."},
    ], 3)}
  </div>
</section>

<section class="section section--mist">
  <div class="wrap wrap--narrow">
    <div class="sechead rise">
      <p class="eyebrow">The economics</p>
      <h2>The smart economic alternative for Nigerian businesses.</h2>
      <p>Per-seat pricing in dollars has become a real line item for Nigerian companies. Zoho
      Workplace covers what most teams actually use from the larger suites, at a fraction of
      the cost, and the migration is a weekend rather than a project.</p>
    </div>
    <ul class="ticks rise">
      <li>Migration from Gmail or Microsoft 365 with mail, contacts and calendars intact</li>
      <li>Your domain and DNS configured properly, including SPF, DKIM and DMARC</li>
      <li>Admin training so your team is not dependent on us for routine changes</li>
      <li>Optional bundling with your ERPNext support agreement</li>
    </ul>
  </div>
</section>
''' + band("Work out what you would actually save.",
           "Send us your current seat count and licences and we will put real numbers against a switch."))


# ── SOLUTIONS: AZURE ──────────────────────────────────────────
page("/solutions/microsoft-azure/",
     "Microsoft Azure services | Cloud strategy and migration | Cloudrock",
     "Azure cloud strategy, migration and cloud-native development for businesses "
     "standardising on Microsoft.",
     phero("Solutions",
           "Microsoft Azure",
           "For businesses already standardised on Microsoft, we take the breadth of Azure and "
           "narrow it to what your operation actually needs. Migration is the start of the "
           "work, not the end of it.",
           [("Microsoft Azure", "/solutions/microsoft-azure/")]) + f'''
<section class="section">
  <div class="wrap">
    {rows([
        {"h": "Cloud strategy", "p": "Business agility, cost and time to market are the reasons to move, so we start from your business strategy and work back to the architecture rather than the reverse."},
        {"h": "Cloud migration", "p": "Moving from upfront capital expenditure to a forecastable operating cost, with a plan that sequences the low-risk systems first and proves the approach before touching anything critical."},
        {"h": "Cloud-native development", "p": "Applications designed for rapid change, scale and resilience, using the managed services that take infrastructure work off your team's plate."},
        {"h": "Governance and cost control", "p": "Tagging, budgets, alerts and a monthly review, because an unmanaged Azure bill grows quietly and nobody notices until it is a board question."},
    ])}
  </div>
</section>

<section class="section section--mist">
  <div class="wrap">
    {split("""
      <p class="eyebrow">Consultation</p>
      <h2>We will tell you if you should not move.</h2>
      <p>Not every workload belongs in the cloud, and a lift-and-shift of a badly behaved
      application usually just moves the problem somewhere more expensive.</p>
      <p>Our assessment covers what should move, what should be rebuilt, what should stay where
      it is, and what the twelve-month cost looks like in each case.</p>
    """, "office", "An Azure architecture review session")}
  </div>
</section>
''' + band("Get an honest cloud assessment.",
           "Including the parts where the answer is to leave things alone."))


# ── INDUSTRIES ────────────────────────────────────────────────

def industry(slug, name, lede, body_intro, problems, outcomes, media, title, desc):
    page(f"/industries/{slug}/", title, desc,
         phero("Industries", name, lede, [(name, f"/industries/{slug}/")]) + f'''
<section class="section">
  <div class="wrap">
    {split(body_intro, media, name + " operations running on Cloudrock systems")}
  </div>
</section>

<section class="section section--mist">
  <div class="wrap">
    <div class="sechead rise">
      <p class="eyebrow">What we hear</p>
      <h2>The problems that bring {name.lower()} businesses to us.</h2>
    </div>
    {rows(problems)}
  </div>
</section>

<section class="section">
  <div class="wrap">
    <div class="sechead rise">
      <p class="eyebrow">What changes</p>
      <h2>What the business looks like afterwards.</h2>
    </div>
    {cards(outcomes, 3)}
  </div>
</section>
''' + band(f"Run a {name.lower()} business?",
           "Book a working session and we will walk your actual process, not a generic demo."))


industry(
    "manufacturing", "Manufacturing",
    "Production, bills of materials, stock and true costing in one system, so you find out "
    "what a unit actually costs you before the year end, not after it.",
    """
      <p class="eyebrow">The work</p>
      <h2>Costing is where manufacturing ERP earns its money.</h2>
      <p>We implement the production side of ERPNext against your real routing: bills of
      materials, work orders, subcontracting, scrap and batch traceability, tied into stock
      valuation and the general ledger so the cost of a finished unit is calculated rather
      than estimated.</p>
      <p>Most manufacturers we meet have decent production discipline on the floor and no
      reliable link between that discipline and the accounts. That gap is the project.</p>
    """,
    [
        {"h": "Nobody agrees what a unit costs", "p": "Materials sit in one spreadsheet, labour in another, overhead is a guess applied at year end. Pricing decisions get made on instinct."},
        {"h": "Stock on the system is not stock on the floor", "p": "Issues to production are recorded late or not at all, so variance is discovered during a stock count and written off without explanation."},
        {"h": "Traceability is manual", "p": "When a batch is questioned, tracing what went into it and where it went means someone digging through paper for two days."},
        {"h": "Production planning lives in one person's head", "p": "Which is fine until they are on leave and an order is promised that cannot be made."},
    ],
    [
        {"h": "Costed output", "p": "Every work order carries its materials, labour and overhead, so unit cost and margin are reportable per product line."},
        {"h": "Stock that reconciles", "p": "Issues, receipts and scrap posted as they happen, with counts that investigate variance rather than absorbing it."},
        {"h": "Traceable batches", "p": "Batch and serial tracking from raw material receipt to customer delivery, queryable in seconds."},
    ],
    "manufacturing",
    "ERPNext for manufacturers in Nigeria | Cloudrock Technologies",
    "Bills of materials, work orders, batch traceability and true production costing in "
    "ERPNext, implemented by Cloudrock for Nigerian manufacturers.")

industry(
    "retail", "Retail",
    "Point of sale, stock accuracy across outlets and supplier credit in one system, so the "
    "shop floor and the back office finally agree.",
    """
      <p class="eyebrow">The work</p>
      <h2>Accurate stock is the whole game.</h2>
      <p>We implement point of sale, inventory and purchasing together, because retail
      problems are almost never a point of sale problem in isolation. Sales move stock, stock
      drives reorder, reorder depends on supplier terms, and all three post to one ledger.</p>
      <p>For multi-outlet businesses we set up per-location stock, transfers between outlets
      and consolidated reporting, so head office sees one truth instead of four returns.</p>
    """,
    [
        {"h": "Stock figures nobody trusts", "p": "Shrinkage, unrecorded transfers and manual adjustments mean the system number is treated as a suggestion."},
        {"h": "Reordering by memory", "p": "Fast movers run out and slow movers tie up cash, because there is no reorder level anyone maintains."},
        {"h": "Outlets that report differently", "p": "Every branch has its own spreadsheet format and head office spends the first week of the month normalising them."},
        {"h": "Supplier credit tracked on paper", "p": "Nobody can say with confidence what is owed to whom and when it falls due."},
    ],
    [
        {"h": "One stock truth", "p": "Per-outlet stock with transfers, counts and variance investigation, visible from head office in real time."},
        {"h": "Reorder discipline", "p": "Reorder levels and lead times per item and location, so purchasing is triggered by data rather than a phone call."},
        {"h": "Clean supplier ledger", "p": "Purchase orders, receipts and invoices matched, with ageing that tells you what is genuinely due."},
    ],
    "retail",
    "ERPNext and POS for retailers in Nigeria | Cloudrock Technologies",
    "Point of sale, multi-outlet inventory accuracy, reorder discipline and supplier credit "
    "in ERPNext, implemented by Cloudrock for Nigerian retailers.")

industry(
    "hospitality", "Hospitality",
    "Front desk, room folios, outlet billing and one ledger across the property, so a guest "
    "charging dinner to a room does not create a reconciliation problem.",
    """
      <p class="eyebrow">The work</p>
      <h2>One property, one ledger.</h2>
      <p>Hotels and restaurants usually run a property management system, a separate
      restaurant till, and accounts in a third place. The joins are manual and they leak.</p>
      <p>We implement booking and front desk alongside outlet billing and the back office, so
      room revenue, food and beverage, and stock consumption all post into the same accounts
      without anyone rekeying a thing.</p>
    """,
    [
        {"h": "Room and outlet revenue never tie out", "p": "Charges posted to a folio at the restaurant do not match what the till reported, and the difference is argued about at month end."},
        {"h": "Beverage and kitchen stock is guesswork", "p": "Consumption is not linked to sales, so theoretical and actual usage are never compared."},
        {"h": "Booking data lives outside the accounts", "p": "Occupancy and average rate come from one system and revenue from another, and the two rarely agree."},
        {"h": "Shift handovers lose information", "p": "Cash, comps and voids are recorded inconsistently depending on who was on."},
    ],
    [
        {"h": "Folios that hold", "p": "Every charge from any outlet lands on the guest folio and in the ledger at the same moment."},
        {"h": "Recipe-level stock", "p": "Sales deplete ingredients by recipe, so theoretical versus actual usage becomes a weekly report rather than an annual surprise."},
        {"h": "Revenue you can report", "p": "Occupancy, average rate and outlet performance from the same data the accounts are built on."},
    ],
    "hospitality",
    "ERPNext for hotels and restaurants in Nigeria | Cloudrock Technologies",
    "Front desk, room folios, outlet billing and recipe-level stock on one ledger, "
    "implemented by Cloudrock for Nigerian hospitality businesses.")

industry(
    "logistics", "Logistics",
    "Fleet and trip costing, warehousing and delivery status in one system, so you know which "
    "routes and which customers are actually profitable.",
    """
      <p class="eyebrow">The work</p>
      <h2>Profit per trip, not profit per month.</h2>
      <p>Logistics businesses usually know their total costs and almost never know their cost
      per trip, per vehicle or per customer. Fuel, maintenance, driver cost and demurrage sit
      in separate records that are only combined at year end, by which point pricing decisions
      have already been made.</p>
      <p>We implement fleet, warehousing and billing so that each trip carries its own costs
      and revenue, and the report you need exists on demand.</p>
    """,
    [
        {"h": "Cost per trip is unknown", "p": "Fuel and maintenance are tracked as monthly totals, so an unprofitable route can run for a year unnoticed."},
        {"h": "Maintenance is reactive", "p": "Servicing happens when something breaks, and the cost of that downtime is never attributed to the vehicle."},
        {"h": "Warehouse and transport are separate worlds", "p": "Stored goods, movements and deliveries are recorded in different places, so customer queries take hours."},
        {"h": "Billing lags the work", "p": "Invoices go out late because proof of delivery has to be collected and matched by hand."},
    ],
    [
        {"h": "Costed trips", "p": "Fuel, driver, maintenance and third-party costs attach to the trip, so route and customer profitability are reportable."},
        {"h": "Planned maintenance", "p": "Service schedules by mileage or hours, with history and cost per vehicle in the asset register."},
        {"h": "Faster billing", "p": "Delivery confirmation feeds invoicing directly, shortening the gap between work done and cash collected."},
    ],
    "logistics",
    "ERPNext for logistics companies in Nigeria | Cloudrock Technologies",
    "Fleet and trip costing, warehousing, delivery status and faster billing in ERPNext, "
    "implemented by Cloudrock for Nigerian logistics businesses.")


# ── WORK ──────────────────────────────────────────────────────
page("/work/",
     "Our work | ERPNext implementations across Nigeria | Cloudrock",
     "The businesses running on systems Cloudrock implemented, and the scale of programme "
     "we are trusted to quote for today.",
     phero("Our work",
           "Every delivery becomes the reference that wins the next one.",
           "We are deliberately careful about what we publish on behalf of clients. What "
           "follows is what we can say plainly: who is live on our systems, what we built, "
           "and the scale of work we compete for now.",
           [("Our work", "/work/")]) + f'''
<section class="section">
  <div class="wrap">
    <div class="grid grid--3">
      <article class="case rise">
        <div class="case__top">
          <div class="case__client">Nutrichem</div>
          <div class="case__sector">ERPNext implementation</div>
        </div>
        <div class="case__body">
          <div><h4>Scope</h4><p>End-to-end ERPNext implementation covering the core financial and
          operational modules, delivered through our standard method: requirements analysis,
          configuration, data migration, training and post go-live support.</p></div>
          <div class="case__foot">Live and supported</div>
        </div>
      </article>

      <article class="case rise">
        <div class="case__top">
          <div class="case__client">Greenlife Pharmaceuticals</div>
          <div class="case__sector">ERP implementation</div>
        </div>
        <div class="case__body">
          <div><h4>Scope</h4><p>ERP implementation for a pharmaceutical business, where batch
          and expiry discipline, controlled stock and an auditable trail are not optional
          extras but the reason the system exists.</p></div>
          <div class="case__foot">Live and supported</div>
        </div>
      </article>

      <article class="case rise">
        <div class="case__top">
          <div class="case__client">Polad Confectionaries Ltd</div>
          <div class="case__sector">ERP implementation</div>
        </div>
        <div class="case__body">
          <div><h4>Scope</h4><p>ERP implementation for a baking and confectionery manufacturer,
          covering recipe-driven production, ingredient consumption and the costing that turns
          a batch into a margin you can actually see.</p></div>
          <div class="case__foot">Live and supported</div>
        </div>
      </article>

      <article class="case rise">
        <div class="case__top">
          <div class="case__client">AmazFam</div>
          <div class="case__sector">ERPNext implementation &amp; hosting</div>
        </div>
        <div class="case__body">
          <div><h4>Scope</h4><p>ERPNext implementation with managed hosting and an annual support
          agreement, so the system has a named owner on our side rather than reverting to the
          client's IT once the project closed.</p></div>
          <div class="case__foot">Live, hosted and supported</div>
        </div>
      </article>

      <article class="case rise">
        <div class="case__top">
          <div class="case__client">Exotic Pet Cafe</div>
          <div class="case__sector">ERP for retail implementation</div>
        </div>
        <div class="case__body">
          <div><h4>Scope</h4><p>Retail-focused ERP implementation bringing point of sale, stock
          and the back office onto one ledger, for a business where the counter and the
          kitchen draw on the same inventory.</p></div>
          <div class="case__foot">Live and supported</div>
        </div>
      </article>

      <article class="case rise">
        <div class="case__top">
          <div class="case__client">FrontdeskExperts</div>
          <div class="case__sector">Business systems</div>
        </div>
        <div class="case__body">
          <div><h4>Scope</h4><p>Business systems implementation and ongoing support, delivered by
          the same team that scoped it, which is how we keep the knowledge with the account
          rather than in a handover document.</p></div>
          <div class="case__foot">Live and supported</div>
        </div>
      </article>
    </div>
  </div>
</section>

<section class="section section--mist">
  <div class="wrap">
    {split("""
      <p class="eyebrow">Where we are now</p>
      <h2>The scale of work we could not credibly quote for in 2022.</h2>
      <p>We are currently in proposal for a group-wide ERPNext implementation covering four
      subsidiaries, roughly one hundred and fifty users, across a thirty-week delivery
      programme with a multi-year support arrangement alongside it.</p>
      <p>That is a different class of engagement from where this business started, and it is
      the direct result of delivering the earlier ones properly. We will publish the detail
      when it is signed and the client is happy for us to.</p>
      <ul class="ticks">
        <li>Four subsidiaries on one group instance</li>
        <li>Around one hundred and fifty users</li>
        <li>A thirty-week delivery programme</li>
        <li>Annual support and hosting alongside it</li>
      </ul>
    """, "team", "The Cloudrock delivery team", rev=True)}
  </div>
</section>

<section class="section">
  <div class="wrap wrap--narrow">
    <div class="quote rise">
      <p>ERP implementation only makes sense above a certain company size. There is a very large
      layer of businesses below that line with the same problems and no affordable answer.
      Serving that layer properly is the whole business.</p>
      <cite>Managing Partner, Cloudrock Technologies</cite>
    </div>
  </div>
</section>
''' + band("Want a reference call?",
           "We will introduce you to a client running a system close to what you need, "
           "and you can ask them whatever you like."))


# ── HOW WE WORK ───────────────────────────────────────────────
page("/how-we-work/",
     "How we work | Discovery, pricing and delivery | Cloudrock Technologies",
     "Our discovery questionnaire, how we price an ERP implementation, and what an "
     "engagement with Cloudrock actually involves week by week.",
     phero("How we work",
           "Scope first. Price second. Software third.",
           "Most ERP projects are lost before delivery starts, in a scoping conversation that "
           "never happened. This is the process we run instead, and the reason our timelines "
           "hold.",
           [("How we work", "/how-we-work/")]) + f'''
<section class="section">
  <div class="wrap">
    <div class="sechead rise">
      <p class="eyebrow">Discovery</p>
      <h2>The questionnaire comes before the quote. Always.</h2>
      <p>Every prospect goes through a structured requirements questionnaire before anyone
      quotes. It surfaces the things that quietly destroy ERP projects.</p>
    </div>
    {cards([
        {"h": "How many entities", "p": "One company or a group. Consolidation, intercompany trading and separate statutory reporting change the shape of an implementation entirely."},
        {"h": "How many locations", "p": "Warehouses, outlets and whether they are colocated. Stock design follows from this and is expensive to change later."},
        {"h": "Which bank accounts", "p": "Reconciliation scope drives a surprising amount of configuration and testing effort."},
        {"h": "Payroll and statutory", "p": "Whether payroll carries statutory deductions, and which. This is frequently discovered late and always costs time."},
        {"h": "Where the process diverges", "p": "The places your business does not work the way the software assumes. This is where the real project risk lives."},
        {"h": "What data exists", "p": "What you have, in what condition, and how much of it needs to come across. Migration effort is proportional to mess, not volume."},
    ], 3)}
  </div>
</section>

<section class="section section--mist">
  <div class="wrap">
    <div class="sechead rise">
      <p class="eyebrow">Commercials</p>
      <h2>Quotes are built, not guessed.</h2>
      <p>You will always be able to see how a number was arrived at. The structure is the same
      for every client, whatever the size of the engagement.</p>
    </div>
    {rows([
        {"h": "Implementation, priced off a blended day rate", "p": "We estimate the work in days by workstream from the discovery output, and price those days at a blended rate. You can see the day count per workstream and challenge it."},
        {"h": "Support, priced as a share of the project", "p": "Annual support is quoted as a defined proportion of the implementation rather than an arbitrary retainer, so it scales with the complexity of what we built."},
        {"h": "Hosting, priced separately", "p": "Infrastructure is quoted as its own line so you can compare it, take it elsewhere, or run it yourself. We would rather lose the hosting than bundle it invisibly."},
        {"h": "Change, priced before it happens", "p": "Scope changes are estimated and agreed in writing before work starts on them. Nobody discovers a variation on the final invoice."},
    ])}
  </div>
</section>

<section class="section">
  <div class="wrap">
    <div class="sechead rise">
      <p class="eyebrow">Delivery</p>
      <h2>What the weeks actually look like.</h2>
      <p>Timelines vary with scope. The sequence does not.</p>
    </div>
    {rows([
        {"h": "Blueprint", "p": "We document how the business will run on the system, module by module, and you sign it off. Open questions are listed as open questions rather than assumed away."},
        {"h": "Configuration", "p": "The system is built against the blueprint in an environment you can log into and poke at while it is being built."},
        {"h": "Data migration", "p": "Masters and opening balances loaded, then reconciled against your existing records. We do not proceed on data you have not agreed is correct."},
        {"h": "User acceptance testing", "p": "Your people run their own real scenarios. Issues are logged, fixed and retested before anyone talks about a go-live date."},
        {"h": "Training", "p": "Role-based sessions in your process language, with a written runbook your team keeps."},
        {"h": "Go-live and hypercare", "p": "We are present for the first close, because month one is where the questions actually surface."},
    ])}
  </div>
</section>
''' + band("Start with the questionnaire.",
           "Thirty minutes of your time gets you a scope and a price that will hold, "
           "rather than a range that will not."))


# ── INSIGHTS ──────────────────────────────────────────────────

ARTICLES = [
    {
        "slug": "erp-for-baking-and-confectionery",
        "title": "Modern ERP and process discipline for bakeries and confectioners",
        "desc": "Recipe costing, shelf life, waste and route-to-market. What a modern ERP "
                "changes for a baking or confectionery manufacturer, and the process "
                "discipline it depends on.",
        "date": "30 August 2026",
        "excerpt": "Baking is manufacturing with a clock attached. Recipes drift, yields vary "
                   "by batch and the product starts losing value the moment it leaves the oven. "
                   "Here is what a modern ERP actually fixes, and what it will not.",
        "body": """
<p>Bakeries and confectioners sit in an awkward place. They are manufacturers, with bills of
materials, yields, batch costs and shift planning. They are also perishable-goods
distributors, with shelf life, returns and a delivery window measured in hours. Most software
is built for one of those and hopes the other sorts itself out.</p>
<p>We have implemented ERP for businesses in this category, and the pattern of what actually
goes wrong is consistent enough to write down.</p>

<h2>Recipes are the system of record, or nothing works</h2>
<p>In most bakeries the true recipe lives with the head baker and the written one is out of
date. Flour is added by feel, a syrup is adjusted for the weather, and the standard batch on
paper has not matched the batch on the floor for two years.</p>
<p>Everything downstream depends on fixing this. Ingredient consumption, theoretical versus
actual usage, cost per unit and reorder planning are all calculated from the bill of
materials. If the recipe in the system is wrong, the ERP will confidently produce wrong
numbers faster than the spreadsheet did.</p>
<p>The first workstream in a bakery implementation is therefore not configuration. It is
sitting with production and writing down what is actually being made, in what quantity, with
what expected yield.</p>

<h2>Yield variance is the number that pays for the project</h2>
<p>Once recipes are accurate, the system can compare what a batch should have consumed against
what it did consume. That single report is usually where the money is.</p>
<p>Dough loss, over-portioning, trim, burnt trays and unrecorded sampling are all invisible in
a monthly stock count and obvious in a daily variance report. Most operations we have seen
carry a few percentage points of avoidable loss that nobody had a way to observe.</p>

<h2>Batch and expiry tracking is not optional</h2>
<p>Baking is a food business, which means traceability is a regulatory and reputational
question rather than an operational nicety. Every production batch should carry its inputs,
its production date and its shelf life, and every delivery should be traceable back to it.</p>
<p>Configure this properly and a customer complaint is a two-minute query. Configure it badly
and it is two days of paperwork, at exactly the moment you can least afford the delay.</p>

<h3>What to insist on</h3>
<ul>
  <li>Batch numbers generated at production, not written on a clipboard afterwards</li>
  <li>Shelf life derived from the production date, so expiry is calculated rather than typed</li>
  <li>First-expiry-first-out picking enforced by the system, not by the storekeeper's memory</li>
  <li>Full traceability in both directions: batch to customer, and customer back to batch</li>
</ul>

<h2>Returns and waste need a real process</h2>
<p>Confectionery and bread go out on sale-or-return more often than not. If returns are
handled as an informal credit at the depot, two things happen: revenue is overstated until
someone reconciles it, and the waste never gets attributed to the product or the route that
caused it.</p>
<p>Treat returns as a transaction. Goods come back into a quarantine location, are dispositioned
as resale, discount or waste, and the write-off posts against the route and the product. Then
you can answer the question that matters, which is which product on which route is quietly
losing money.</p>

<h2>Cost per unit, calculated rather than estimated</h2>
<p>Ingredient prices in Nigeria move sharply and often. A cost per unit worked out at the start
of the year is fiction by the middle of it, and pricing decisions made on that fiction erode
margin without anyone seeing it happen.</p>
<p>A properly configured system revalues as purchase prices change, so the cost of a batch
reflects what the flour actually cost this month. Combined with yield variance, this is what
lets you price with confidence instead of adding a percentage and hoping.</p>

<h2>Production planning against real demand</h2>
<p>Bakery demand is patterned: weekday versus weekend, month end, festive periods, school
terms. Once sales history sits in the same system as production, planning stops being a
morning guess and becomes a forecast someone can challenge with evidence.</p>
<p>This is also where the shift and labour conversation becomes possible, because you can see
what capacity a given plan actually requires.</p>

<h2>The process discipline it all depends on</h2>
<p>None of the above is a software feature you can buy your way into. Each one depends on a
habit being kept:</p>
<ul>
  <li>Production is recorded as it happens, not reconstructed at the end of the shift</li>
  <li>Issues to production are booked against the batch, every time</li>
  <li>Returns come back through the system rather than being settled informally</li>
  <li>Recipes are version controlled, and a change is a decision rather than a drift</li>
  <li>Stock counts investigate variance instead of absorbing it</li>
</ul>
<p>This is why we start every implementation with a structured requirements review rather than
a licence quote. In a bakery, the software is rarely the constraint. The constraint is whether
the operation is willing to record what it is doing at the moment it does it, and an
implementation that does not confront that honestly will produce a very expensive set of
numbers nobody trusts.</p>

<h2>What a good implementation looks like</h2>
<p>Sequence it. Get the recipes right and the stock accurate first, because costing and
planning are built on them. Add batch and expiry next, since traceability has an external
deadline attached. Bring returns and route profitability in once the basics hold. Trying to
do all of it in the first eight weeks is the most common way these projects stall.</p>
<p>Done in that order, a bakery ends up knowing what a unit costs, where the waste is, which
route earns its keep and which batch went to which customer. That is a different business from
one running on a stock book and a strong memory.</p>
"""
    },
    {
        "slug": "benefits-of-software-as-a-service",
        "title": "The top 5 benefits of using Software as a Service",
        "desc": "Reduced time to benefit, lower cost, scalability, easier upgrades and "
                "accessibility. Why SaaS suits Nigerian small and mid-size businesses.",
        "date": "23 September 2024",
        "excerpt": "SaaS gives you access to a vendor's cloud-based software without building "
                   "the server, installing the program and configuring it yourself. Here is what "
                   "that actually buys you.",
        "body": """
<p>SaaS, or software as a service, is a cloud computing model that gives you access to a
vendor's cloud-based software. It offers an appealing alternative to traditional installation,
where you must provision the server, install the program and configure it before anyone can
use it. Instead the application is hosted on a remote network reachable over the web or an
API, and it works like a rental: you have permission to use it for a period and you pay for
what you use.</p>

<h2>1. Reduced time to benefit</h2>
<p>The application is already installed and configured. Provisioning is a matter of hours
rather than weeks, which removes both the installation effort and the class of problems that
appear during software distribution.</p>

<h2>2. Lower cost</h2>
<p>SaaS usually sits in a shared or multi-tenant environment, so hardware and licence costs
are lower than the traditional model. Maintenance is the provider's responsibility, which
matters more than it sounds: for a small business, the cost of keeping software patched and
running is frequently larger than the licence itself.</p>

<h2>3. Scalability and integration</h2>
<p>Capacity is a setting rather than a purchase order. You can add users at your busiest
period and remove them afterwards, and most serious SaaS products expose APIs that let them
talk to the rest of your stack.</p>

<h2>4. Easier upgrades</h2>
<p>The provider handles upgrades centrally. You stop maintaining a version, and you stop
carrying the risk of falling several releases behind the software you depend on.</p>

<h2>5. Accessibility</h2>
<p>Anything with a browser and a connection can reach it. For a business with outlets,
warehouses or field staff, that is the difference between one live set of numbers and a
weekly exercise in consolidation.</p>

<h2>The caveat worth stating</h2>
<p>SaaS is not automatically cheaper at every size, and per-seat pricing in foreign currency
has become a real line item for Nigerian companies. The economics deserve to be worked out
rather than assumed. That is a calculation we are happy to run with you.</p>
""",
    },
    {
        "slug": "erp-for-manufacturing-operations",
        "title": "Streamlining manufacturing operations with an ERP system",
        "desc": "Visibility, efficiency, cost reduction and better decisions. What an ERP "
                "system changes for a manufacturing business.",
        "date": "23 September 2024",
        "excerpt": "ERP systems have become essential to running a manufacturing enterprise. "
                   "Here is what they actually change on the floor and in the accounts.",
        "body": """
<p>Enterprise resource planning systems are software designed to streamline and automate core
business processes: accounting, inventory, procurement, production planning and customer
relationships. In manufacturing they have moved from a luxury to the thing that makes the
rest of the operation legible.</p>

<h2>Enhanced visibility and control</h2>
<p>An ERP provides one database across every function, so managers see inventory levels,
production schedules, sales orders and financial transactions as they happen rather than in
arrears. Better visibility means faster decisions and the ability to respond to a change in
demand before it has already cost you.</p>

<h2>Improved efficiency and productivity</h2>
<p>Order processing, inventory movement and production scheduling stop being manual. That
saves time, but more importantly it removes a category of error. Manual re-entry between
systems is where most bad manufacturing data originates.</p>

<h2>Reduced costs</h2>
<p>Costs fall in several places at once: less manual labour on administration, fewer expensive
mistakes, and better purchasing decisions because stock and demand are visible together.
Companies that get this right generally find the saving in working capital before they find
it in headcount.</p>

<h2>Better decisions</h2>
<p>The reason to do any of this is the decision quality at the end. When unit cost, margin by
product line and true capacity are reportable rather than estimated, pricing and investment
conversations change character entirely.</p>

<h2>Where it goes wrong</h2>
<p>ERP projects in manufacturing fail on data and on process discipline, almost never on
software capability. If issues to production are recorded late today, they will be recorded
late in the new system too. That is why our implementations start with the process review
rather than the configuration.</p>
""",
    },
    {
        "slug": "moving-your-business-to-the-cloud",
        "title": "Moving your business to the cloud",
        "desc": "How to research, trial and plan a move to the cloud, and what to ask a "
                "provider before you commit.",
        "date": "23 September 2024",
        "excerpt": "Cloud computing can bring real benefits, but without honest advice from "
                   "the right partner it is easy to buy the wrong thing well.",
        "body": """
<p>The first step to moving your business to the cloud is research. Consider your options and
find the right partner. Cloud computing can have real benefits, but without honest advice you
can end up buying the wrong thing competently.</p>
<p>Once you have established that cloud is the right direction, your provider should support
the move itself, offering as much or as little help as you need to be running in a sensible
timeframe.</p>

<h2>Analyse your existing infrastructure</h2>
<p>Start from the business, not the servers. What are your short and long-term goals? What is
working and what is not? How do your employees need their tools to work for them? Could a
different approach lift productivity? What has to change technically for those goals to be
reachable?</p>

<h2>Consider a trial</h2>
<p>Any credible provider can offer a trial or a demonstration. Choose the people who will
actually use the system to run it, because they will ask the questions that matter. Watch how
quickly they adapt, how much training is implied, and how much more efficient the team
genuinely is on the new approach.</p>

<h2>Plan the migration properly</h2>
<p>Sequence the low-risk systems first and prove the approach before touching anything
critical. Agree what success looks like in advance, and agree who is responsible for the data
that moves.</p>

<h2>Ask the awkward questions</h2>
<p>What happens to your data if you leave? What is the restore process, and when was it last
tested? Who has administrative access? A provider that answers these plainly is a provider
worth having.</p>
""",
    },
    {
        "slug": "an-it-strategy-that-would-please",
        "title": "An IT strategy that would please",
        "desc": "Four steps to developing an IT strategy: find the right fit, identify the "
                "benefits, plan for change and measure the result.",
        "date": "12 September 2024",
        "excerpt": "A new ERP system will not by itself turn around a struggling business. "
                   "Due diligence on the strategy matters more than the budget.",
        "body": """
<p>There is a belief that a new ERP system by itself will turn around a struggling business,
or make a thriving one more successful. As exciting as a new system can be, servers, software
and hardware are expensive, and the belief is usually wrong.</p>
<p>Organisations need to do due diligence on the right IT strategy for their needs instead of
focusing solely on budget. An outside set of eyes helps here, because they are not bound by
department loyalties and can see the current environment for what it is.</p>

<h2>1. Find the right fit</h2>
<p>Cost is usually the primary metric companies apply, but there is much more to weigh before
committing. Should your workloads be hosted in the cloud or on-premise? Do your people need
connectivity on the road? How long will you live with this decision? Are staff connecting
their own devices? Is there enough bandwidth? How large and how capable is your own IT team?
All of it matters alongside price.</p>

<h2>2. Identify the benefits</h2>
<p>Establish a baseline of current business processes first. Without it you cannot demonstrate
improvement, and you will end up arguing about whether the project worked on the basis of
impressions.</p>

<h2>3. Plan for the change, not just the system</h2>
<p>Most of the cost of a new system is not the system. It is the process change, the training
and the period where people are learning. Budget for it explicitly.</p>

<h2>4. Measure and adjust</h2>
<p>Agree the handful of measures that will tell you whether this worked, and review them at
three and twelve months. A strategy without a review date is a wish.</p>
""",
    },
]

_post_cards = ''.join(
    f'''<a class="post rise" href="/insights/{a["slug"]}/">
      <div class="article__meta">{a["date"]}</div>
      <h3>{a["title"]}</h3>
      <p>{a["excerpt"]}</p>
      {arrow("Read", "/insights/" + a["slug"] + "/")}
    </a>''' for a in ARTICLES)

page("/insights/",
     "Insights | ERP, cloud and IT strategy | Cloudrock Technologies",
     "Practical writing on ERP, cloud migration and IT strategy for Nigerian small and "
     "mid-size businesses.",
     phero("Insights",
           "Notes from delivery",
           "Practical writing on ERP, cloud and IT strategy, based on what we run into inside "
           "real Nigerian businesses.",
           [("Insights", "/insights/")]) + f'''
<section class="section">
  <div class="wrap">
    <div class="grid grid--2">{_post_cards}</div>
  </div>
</section>
''' + band("Have a question this did not answer?",
           "We would rather talk it through than write another article about it."))

for _a in ARTICLES:
    _others = ''.join(
        f'''<a class="post rise" href="/insights/{o["slug"]}/">
          <div class="article__meta">{o["date"]}</div>
          <h3>{o["title"]}</h3><p>{o["excerpt"]}</p>{arrow("Read", "/insights/" + o["slug"] + "/")}
        </a>''' for o in ARTICLES if o["slug"] != _a["slug"])
    page(f'/insights/{_a["slug"]}/',
         f'{_a["title"]} | Cloudrock Technologies',
         _a["desc"],
         phero("Insights", _a["title"], _a["excerpt"],
               [("Insights", "/insights/"), (_a["title"], "")]) + f'''
<section class="section">
  <div class="wrap">
    <article class="article rise">
      <div class="article__meta">{_a["date"]} &middot; Cloudrock Technologies</div>
      {_a["body"]}
    </article>
  </div>
</section>

<section class="section section--mist">
  <div class="wrap">
    <div class="sechead rise"><p class="eyebrow">More insights</p><h2>Keep reading.</h2></div>
    <div class="grid grid--3">{_others}</div>
  </div>
</section>
''' + band("Want this applied to your business?",
           "Book a working session and we will look at your actual process."),
         schema=('{"@context":"https://schema.org","@type":"Article","headline":"'
                 + _a["title"].replace('"', "'") + '","datePublished":"2024-09-23",'
                 '"author":{"@type":"Organization","name":"Cloudrock Technologies"},'
                 '"publisher":{"@type":"Organization","name":"Cloudrock Technologies"}}'))


# ── CONTACT ───────────────────────────────────────────────────
page("/contact/",
     "Contact Cloudrock Technologies | Book a working session",
     "Talk to Cloudrock about an ERPNext or Zoho implementation. Ikeja, Lagos, Nigeria. "
     "connect@cloudrock.ng, (+234) 814 7630 280.",
     phero("Contact",
           "Let's talk about the process, not the software.",
           "Tell us what is not working. We will come back with an honest read on whether an "
           "implementation solves it, and what it would realistically take.",
           [("Contact", "/contact/")]) + f'''
<section class="section">
  <div class="wrap contact">
    <div class="info rise">
      <div class="info__item">
        <div class="info__ico"><svg viewBox="0 0 24 24" aria-hidden="true">{ICO["pin"]}</svg></div>
        <div>
          <h3>Office</h3>
          <p>4th Floor, Nigerian Institute of Surveyors<br>123 Assbifi Road, Central Business
          District<br>Alausa, Ikeja, 100278 Lagos, Nigeria</p>
        </div>
      </div>
      <div class="info__item">
        <div class="info__ico"><svg viewBox="0 0 24 24" aria-hidden="true">{ICO["phone"]}</svg></div>
        <div><h3>Phone</h3><p><a href="tel:{SITE["phone_href"]}">{SITE["phone"]}</a></p></div>
      </div>
      <div class="info__item">
        <div class="info__ico"><svg viewBox="0 0 24 24" aria-hidden="true">{ICO["mail"]}</svg></div>
        <div><h3>Email</h3><p><a href="mailto:{SITE["email"]}">{SITE["email"]}</a></p></div>
      </div>
      <div class="info__item">
        <div class="info__ico"><svg viewBox="0 0 24 24" aria-hidden="true">{ICO["clock"]}</svg></div>
        <div><h3>Hours</h3><p>Monday to Friday, 9am to 6pm WAT<br>On client sites during
        discovery, training and go-live weeks</p></div>
      </div>
      <div class="map">
        <div class="map__fallback" aria-hidden="true"></div>
        <iframe
          title="Google map showing Cloudrock Technologies in Ikeja, Lagos"
          src="https://www.google.com/maps?q=Nigerian+Institute+of+Surveyors%2C+123+Assbifi+Road%2C+Alausa%2C+Ikeja%2C+Lagos%2C+Nigeria&amp;z=15&amp;output=embed"
          loading="lazy" allowfullscreen referrerpolicy="no-referrer-when-downgrade"></iframe>
        <div class="map__card">
          <h4><span class="map__pin"></span> Ikeja, Lagos, Nigeria</h4>
          <p>4th Floor, Nigerian Institute of Surveyors, 123 Assbifi Road, Central
          Business District</p>
          {arrow("Get directions", "https://www.google.com/maps/search/?api=1&amp;query=Nigerian+Institute+of+Surveyors%2C+123+Assbifi+Road%2C+Alausa%2C+Ikeja%2C+Lagos")}
        </div>
      </div>
    </div>

    <form class="form rise" id="contactForm" novalidate>
      <div class="field field--2">
        <div><label for="name">Name</label><input id="name" name="name" type="text" autocomplete="name" required></div>
        <div><label for="company">Company</label><input id="company" name="company" type="text" autocomplete="organization"></div>
      </div>
      <div class="field field--2">
        <div><label for="email">Email</label><input id="email" name="email" type="email" autocomplete="email" required></div>
        <div><label for="phone">Phone</label><input id="phone" name="phone" type="tel" autocomplete="tel"></div>
      </div>
      <div class="field">
        <label for="interest">What do you need?</label>
        <select id="interest" name="interest">
          <option value="erpnext">ERPNext implementation</option>
          <option value="zoho">Zoho Workplace</option>
          <option value="azure">Microsoft Azure / cloud</option>
          <option value="consulting">Digital consulting / process review</option>
          <option value="support">Support for an existing system</option>
          <option value="other">Something else</option>
        </select>
      </div>
      <div class="field">
        <label for="message">Tell us about the process that is not working</label>
        <textarea id="message" name="message" placeholder="How many entities, how many locations, what you run today, and what is going wrong." required></textarea>
      </div>
      <!-- Silent bot checks. Both are ignored by people and filled in by scripts. -->
      <div class="hp" aria-hidden="true" style="position:absolute!important;left:-9999px!important;top:auto!important;width:1px!important;height:1px!important;overflow:hidden!important;opacity:0!important;pointer-events:none">
        <label for="cr_reference">Reference</label>
        <input id="cr_reference" name="cr_reference" type="text" tabindex="-1" autocomplete="off" style="width:1px;height:1px;opacity:0">
      </div>
      <input type="hidden" name="loaded_at" id="loadedAt" value="">
      {TURNSTILE}
      <button class="btn btn--full" type="submit" id="submitBtn">Send message</button>
      <p class="form__status" id="status" role="status" aria-live="polite"></p>
      <p class="form__legal">We use your details only to reply to this enquiry.</p>
    </form>
  </div>
</section>
''',
     schema='''{"@context":"https://schema.org","@type":"ContactPage","name":"Contact Cloudrock Technologies","mainEntity":{"@type":"Organization","name":"Cloudrock Technologies","email":"connect@cloudrock.ng","telephone":"+2348147630280","address":{"@type":"PostalAddress","streetAddress":"4th Floor, Nigerian Institute of Surveyors, 123 Assbifi Road, Central Business District, Alausa","addressLocality":"Ikeja","addressRegion":"Lagos","postalCode":"100278","addressCountry":"NG"}}}''')
