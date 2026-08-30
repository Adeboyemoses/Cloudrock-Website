# cloudrock.ng — Cloudrock Technologies

A 21-page static site, generated from source, ready for Cloudflare Pages.
No framework, no build toolchain, no runtime dependency.

## Structure

```
.
├── index.html                    generated
├── about/  services/  solutions/  industries/
├── work/  how-we-work/  insights/  contact/
├── styles.css                    the whole design system
├── app.js                        nav, reveals, hero film, form
├── assets/
│   ├── cloudrock-logo.png        your existing wordmark
│   ├── favicon.svg
│   └── og-cover.png              1200x630 social card
├── functions/api/contact.js      Cloudflare Pages Function
├── _headers  _redirects  robots.txt  sitemap.xml  site.webmanifest
├── fetch-assets.sh               pulls the generated photography
└── _build/                       generator source, NOT part of the site
    ├── pages.py                  all page content lives here
    ├── build.py                  renders pages.py to HTML
    ├── verify.mjs                headless checks
    └── og.mjs                    regenerates the social card
```

## Editing content

Every word on the site lives in `_build/pages.py`. Change it, then:

```bash
python3 _build/build.py
```

That rewrites the HTML and the sitemap. The shared header, navigation and footer are
defined once in `build.py`, so adding a nav item updates all 21 pages at once.

You can also edit the generated HTML directly. Just know that the next `build.py` run
overwrites it, so put lasting changes in `pages.py`.

Delete `_build/` before deploying if you would rather not ship the source. The site
works without it.

## Brand

Taken from the live site's own CSS and the logo file, not invented:

| Token | Value | Use |
|---|---|---|
| Orange | `#FF6900` | primary CTAs, accents, eyebrow rules |
| Orange deep | `#E85E00` | hover |
| Blue | `#004AAD` | links, secondary icons, the logo's wordmark |
| Ink | `#0B1220` | headings, dark CTA band, footer |
| Mist / fog | `#F7F8FA` / `#EFF1F5` | alternating section grounds |
| Line | `#E3E7EC` | hairline borders |

Headings are **Space Grotesk**, as on the current site. Body text is **Inter**: the live
site uses Proxima Nova, which is an Adobe Fonts licence rather than a free webfont, so
Inter stands in. If you keep the Typekit subscription, swap the `--sans` variable in
`styles.css` and add your Typekit `<link>` in `build.py`.

## Get the generated photography

Seven images and the hero film currently load from the generator's CDN.

```bash
bash fetch-assets.sh
```

Each `<img>` carries a `data-local` path and `app.js` switches to it as soon as the local
file exists. No code edit needed.

## Deploy

```bash
python3 _build/build.py                          # if you edited _build/pages.py
wrangler pages deploy . --project-name=cloudrock
```

HTML always revalidates, and CSS and JS carry a five-minute cache. `/assets/*` is cached
for a year as `immutable`, so if you replace an image under the same filename either rename
it or purge the cache (Caching → Configuration → Purge Everything).

Then Custom domains → `cloudrock.ng` and `www.cloudrock.ng`. Check SSL/TLS is **Full**.

`_redirects` already maps every old WordPress URL to its new home, including
`/business-application-services/`, `/retails/`, `/about-us/`, `/contact-us/` and the five
old article slugs, so existing links and search rankings carry over.

## Map

The contact page embeds Google Maps with the keyless `?output=embed` form, so there is
nothing to configure and no key to leak. `_headers` allows `frame-src https://www.google.com
https://maps.google.com` — remove that and the map silently renders nothing.

The pin is placed by Google's own geocoding of the address string, so it is as accurate as
the address is. If you want exact control, or you already hold a Maps API key, swap the
`src` in `_build/pages.py` for the Embed API form:

    https://www.google.com/maps/embed/v1/place?key=YOUR_KEY&q=6.6135,3.3607&zoom=16

## Contact form

`POST /api/contact` with `{ name, company, email, phone, interest, message }`. Bindings,
all optional, in Pages → Settings → Variables and Secrets (Production):

| Binding | Effect |
|---|---|
| `ENQUIRY_KV` | stores each enquiry as `enquiry:<ts>:<email>` |
| `ENQUIRY_WEBHOOK` | JSON POST to Slack, Zapier or your own API |
| `ZEPTO_TOKEN` + `MAIL_FROM` | ZeptoMail sending |
| `MAIL_TO` | where enquiries land, e.g. `connect@cloudrock.ng` |
| `MAIL_FROM_NAME` | defaults to `Cloudrock Technologies` |
| `ZEPTO_HOST` | `api.zeptomail.eu` / `.in` if your Zoho account is not US |
| `MAIL_CONFIRM=off` | skip the acknowledgement to the sender |

Same pattern as hobiahq.com and phaneum.com. Verify a deploy with
`https://cloudrock.ng/api/contact?check=1` — booleans only, no secrets. Bindings attach
at deploy time, so add them and then redeploy.

The enquiry alert sets reply-to as the sender, so hitting reply reaches the prospect
directly. The acknowledgement offers the discovery questionnaire, which is the natural
next step in your sales process.

## Spam protection

Six layers, running in this order. The first three cost the visitor nothing and need no
configuration; they are already live.

| Layer | What it does | Config |
|---|---|---|
| Origin check | rejects POSTs that did not come from your own domain | `ALLOWED_ORIGIN` (optional) |
| Honeypot | a field called `cr_reference`, positioned off-screen. People never see it; scripts fill it | none |
| Timing | a form completed in under 3 seconds was not completed by a person | none |
| Turnstile | Cloudflare's CAPTCHA replacement, usually invisible | `TURNSTILE_SECRET` + site key |
| Rate limit | 5 submissions per IP per hour | needs `ENQUIRY_KV`, tune with `RATE_MAX` |
| Content check | rejects messages carrying more than three links, flags any with one | none |

The honeypot and timing failures return **200 OK and discard the message**. A bot that gets
an error learns which check caught it and adapts; one that gets a success moves on. Real
enquiries that trip a softer check get a plain-English explanation instead.

The honeypot field is deliberately named `cr_reference` rather than something like
`website`, because browsers and password managers autofill the obvious names and would
silently drop genuine enquiries.

It is hidden with **inline styles**, not just a CSS class. A honeypot that depends on an
external stylesheet becomes a visible, confusing "Reference" box the moment that stylesheet
is stale, blocked or slow, which is exactly the failure it must never have. The `.hp` class
remains as a second layer.

### Turning Turnstile on

1. Cloudflare dashboard → **Turnstile** → **Add widget**. Domain `cloudrock.ng`, widget mode
   **Managed**. You get a **site key** (public) and a **secret key**.
2. Paste the site key into `turnstile_sitekey` in `_build/pages.py`, then run
   `python3 _build/build.py`. The widget and its script only render when a key is present.
3. Add `TURNSTILE_SECRET` as a **secret** in Pages → Settings → Variables and Secrets
   (Production), and redeploy.
4. Confirm with `/api/contact?check=1` — the `protection.turnstile` field flips to `true`.

`_headers` already allows `challenges.cloudflare.com` in `script-src` and `frame-src`.
Without those the widget renders blank with no console error.

If Turnstile's API is unreachable the Function **fails open** and accepts the message. Losing
a real enquiry to a network blip is worse than letting one spam message through.

### Worth adding at the zone level

- **A WAF rate-limiting rule** on `/api/contact` is stronger than the KV counter, which is
  eventually consistent and therefore approximate. The free plan includes one rule.
- **Do not switch on Bot Fight Mode** without testing. It challenges requests indiscriminately
  and can break the form's `fetch` call. A WAF custom rule scoped to the path is the safer tool.

### Already handled

All user input is HTML-escaped before it goes into the notification email, so a submission
cannot inject markup or a tracking pixel into your inbox. The reply-to is set to the sender's
address but the From stays your own verified domain, which keeps your sending reputation
intact.

## What changed from the old site

- **Real numbers.** The old site claimed "Trusted by 50k Business All Over The World" and
  showed "2012 Experts Onboard" where a headcount belongs. Replaced with founded 2022 and
  12 specialists. Revenue is deliberately not published.
- **Proof added.** A `/work/` page naming six clients — Nutrichem, Greenlife
  Pharmaceuticals, Polad Confectionaries, AmazFam, Exotic Pet Cafe and FrontdeskExperts —
  plus the four-subsidiary programme currently in proposal.
- **`/how-we-work/` is new.** Discovery questionnaire, commercial structure and the
  delivery sequence. This is your actual differentiator and it was nowhere on the old site.
- **Industry pages rebuilt.** Each was ~120 words of generic text. Each now has the real
  problems that bring that sector to you and what changes afterwards.
- **"Alternatives" positioning dropped.** It framed Cloudrock as the cheap substitute.
  The site now leads with scoping discipline instead.
- **Copy errors fixed:** "fast- aced", "t requires", "digital ransformation", "Retails",
  and the leftover Azure heading on the ERPNext page.
- **Forms rebuilt.** The old ones rendered as "Contact Form Demo (#4)" and "Blank Form (#3)"
  with an unlabelled "Textarea" field.
- **Insights:** four articles kept and lightly edited, plus a new lead piece on ERP and
  process discipline for bakeries and confectioners. The old "Global Adaptation Mapping
  Initiative" was a duplicate of "Moving your business to the cloud" under an unrelated
  title, so it redirects there instead.

## Decide before launch

- [ ] **Geometric Power is unnamed.** The `/work/` page describes the four-subsidiary
      programme without naming the client, because it is pipeline rather than won. Add the
      name once it is signed and they agree.
- [ ] **Client detail.** The six case cards say what we can defend: engagement type and
      status. Outcome metrics for each would make them much stronger, but I did not want to
      invent them.
- [ ] **Check the map pin.** It is geocoded from the address string. If Google places it
      off by a block, switch to the Embed API form with exact coordinates (see Map above).
- [ ] **Commercial structure, not rates.** `/how-we-work/` explains that you price off a
      blended day rate, support as a share of project, hosting separately. The actual rate
      and margins stay internal, which I think is right.
- [ ] Add `/privacy/` and `/terms/` if you want them; nothing links to them today.
