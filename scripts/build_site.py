#!/usr/bin/env python3
"""Generates the five static pages of the Zipkul site.   Usage: python3 -I scripts/build_site.py [out_dir]"""
import html, json, os, sys
from urllib.parse import quote

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import viz
from viz import plate

OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

PHONE = ("+91 78381 69219", "+917838169219")
EMAIL = "hello@zipkul.com"
ADDRESS = "252/240 Rakabganj, Nehrucross, Lucknow 226004"
SITE_URL = "https://zipkul.netlify.app"  # change when a custom domain is connected
TAGLINE = "Family of fast growing brands"
WA = "https://wa.me/917838169219?text=" + quote("Hello Zipkul, I'd like to talk about growing my business online.")
DISCLAIMER = ("Zipkul is a private company and is not affiliated with any government body. "
              "Approval of any scheme, grant or loan is decided by the relevant authority.")

NAV = [("index.html", "Home"), ("services.html", "Services"), ("government-support.html", "Government support"),
       ("about.html", "About"), ("founder.html", "Founder’s journey"), ("contact.html", "Contact")]

# key, title, benefit, tag, visual
SERVICES = [
    ("onboarding", "Marketplace onboarding and account setup",
     "Get your seller accounts live on the right platforms, set up properly from day one.", None, viz.viz_onboarding),
    ("sourcing", "Product selection and sourcing",
     "Choose products buyers are looking for, and find dependable ways to source them.", None, viz.viz_sourcing),
    ("listings", "Cataloguing, listings and SEO",
     "Clear titles, details and keywords, so buyers can find your products and trust them.", None, viz.viz_listing),
    ("creatives", "Creatives and A+ content",
     "Product images and A+ content that show buyers why your product is worth choosing.", "From ₹3,999 per SKU", viz.viz_creatives),
    ("advertising", "Amazon and marketplace advertising",
     "Ads with a clear plan and a set budget, watched closely so less money goes to waste.", None, viz.viz_ads),
    ("social", "Social media and performance marketing",
     "Reach buyers on social media and bring them to your store or website.", None, viz.viz_social),
    ("management", "Marketplace management and channel expansion",
     "We run your accounts day to day, and add new channels when you are ready.", None, viz.viz_tree),
    ("vpob-apob", "VPOB and APOB registration support",
     "Through our team and partners. Register additional places of business so your stock can sit closer to buyers, which can help with delivery.", None, viz.viz_vpob),
    ("global", "Global expansion with documentation support",
     "Take your products abroad with help on the paperwork, including IEC, AD code and Importer of Record.", None, viz.viz_world),
    ("trademark", "Trademark and compliance support",
     "Protect your brand name and keep your registrations in order.", None, viz.viz_trademark),
    ("funding", "Funding readiness",
     "We prepare your business for investment rounds, grants and loans. Our consultants help you choose the route that fits your size, your growth and the government schemes open to you. Consultation charges apply, and nothing is guaranteed.", None, viz.viz_funding),
]

PLATFORMS = [
    ("Marketplaces", ["Amazon", "Flipkart", "Meesho", "Myntra", "AJIO", "Nykaa", "JioMart", "Snapdeal", "Tata CLiQ", "FirstCry", "Pepperfry"], "wide"),
    ("Quick commerce", ["Blinkit", "Zepto", "Swiggy Instamart", "BigBasket", "Flipkart Minutes", "Amazon Now"], ""),
    ("D2C websites", ["Shopify", "WooCommerce"], ""),
    ("Global", ["Amazon international marketplaces", "Walmart", "eBay", "Etsy"], "wide"),
]

STEPS = [
    ("Understand your business", "We learn your products, your goals and how you work today."),
    ("Set up accounts and compliance", "We open the right seller accounts and sort out the registrations."),
    ("Build listings and creatives", "We write your listings and make images that help buyers decide."),
    ("Launch and advertise", "We go live and run ads with a clear plan and budget."),
    ("Review and grow", "We look at what works, fix what doesn’t and add new channels."),
]

BRANDS = [("yplayz.png", "Yplayz"), ("indeekos.png", "Indeekos"), ("softovac.png", "Softovac"), ("teentrums.png", "TeenTrums"),
          ("javinishka.png", "Javinishka"), ("house-of-himalayas.png", "House of Himalayas"), ("bonvie.png", "Bonvie"), ("aadar.png", "Aadar"),
          ("boheco.png", "Boheco, Bombay Hemp Company"), ("pii.png", "Pharmaceutical Institute of India Pvt. Ltd."), ("revlon.png", "Revlon")]

def ico(name):
    p = {
        "compass": '<circle cx="12" cy="12" r="9"/><path d="M15.5 8.5l-2 5-5 2 2-5z"/>',
        "bank": '<path d="M3 10l9-6 9 6M5 10v8M9.5 10v8M14.5 10v8M19 10v8M3 20h18"/>',
        "star": '<path d="M12 3l2.6 5.3 5.9.9-4.3 4.1 1 5.8L12 16.4 6.8 19.1l1-5.8L3.5 9.2l5.9-.9z"/>',
        "globe": '<circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3c2.5 2.6 3.8 5.6 3.8 9s-1.3 6.4-3.8 9c-2.5-2.6-3.8-5.6-3.8-9S9.5 5.6 12 3z"/>',
        "seed": '<path d="M12 21v-8M12 13c0-4 3-6 7-6 0 4-3 6-7 6zM12 15c0-3-2-5-6-5 0 3 2 5 6 5z"/>',
        "file": '<path d="M14 3H7a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h10a2 2 0 0 0 2-2V8z"/><path d="M14 3v5h5M9 13h6M9 17h4"/>',
        "info": '<circle cx="12" cy="12" r="9"/><path d="M12 11v6M12 7.5h.01"/>',
    }[name]
    return ('<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" '
            f'stroke-linejoin="round" aria-hidden="true" focusable="false">{p}</svg>')

WA_ICON = ('<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false">'
           '<path d="M20.5 11.6a8.6 8.6 0 0 1-12.7 7.6L3.5 20.5l1.4-4.1a8.6 8.6 0 1 1 15.6-4.8z"/>'
           '<path d="M9 8.6c.3-.5.9-.6 1.2-.2l.8 1.4c.2.3.1.7-.2 1l-.5.4c.5 1.1 1.4 2 2.5 2.5l.4-.5c.3-.3.7-.4 1-.2l1.4.8c.4.3.3.9-.2 1.2-.8.6-1.8.7-2.7.3a8 8 0 0 1-3.9-3.9c-.4-.9-.3-1.9.2-2.8z" fill="currentColor" stroke="none"/></svg>')

SPEED = '<span class="speed" aria-hidden="true"><span></span><span></span></span>'
SPEED_BG = '<div class="speed-bg" aria-hidden="true"><i></i><i class="o"></i><i></i><i class="o"></i></div>'
JAALI = '<div class="jaali" aria-hidden="true"></div>'

def header(active):
    links = "\n".join(f'        <a class="nav-link" href="{h}"{" aria-current=\"page\"" if h == active else ""}>{l}</a>' for h, l in NAV)
    return f'''<a class="skip-link" href="#main">Skip to content</a>
<header class="site-header">
  <div class="wrap header-inner">
    <a class="brand" href="index.html" aria-label="Zipkul Brands Pvt. Ltd. home"><img src="assets/logo-sm.png" width="380" height="135" alt="Zipkul Brands Pvt. Ltd. Family of fast growing brands"></a>
    <button class="nav-toggle" type="button" aria-expanded="false" aria-controls="site-nav"><span class="bars" aria-hidden="true"><span></span><span></span><span></span></span><span class="nav-toggle-text">Menu</span></button>
    <nav class="site-nav" id="site-nav" aria-label="Main">
{links}
        <a class="btn btn-primary" href="contact.html">Talk to us</a>
    </nav>
  </div>
</header>'''

def footer(consult=True):
    links = "\n".join(f'          <li><a href="{h}">{l}</a></li>' for h, l in NAV)
    prompt = ('''<aside class="consult" id="consult" aria-label="Request a consultation call" hidden>
  <p>Looking to book a consultation call?</p>
  <a class="btn btn-primary" href="contact.html">Request a call</a>
  <button type="button" class="consult-later">Maybe later</button>
</aside>''' if consult else "")
    return f'''<footer class="site-footer">
  <div class="wrap">
    <div class="footer-grid">
      <div class="footer-brand">
        <a class="logo-plate" href="index.html" aria-label="Zipkul Brands Pvt. Ltd. home"><img src="assets/logo-sm.png" width="380" height="135" alt="Zipkul Brands Pvt. Ltd." loading="lazy"></a>
        <p class="small">A Lucknow-based e-commerce growth partner for Indian MSMEs, small brands and small enterprises.</p>
      </div>
      <div>
        <h2>Pages</h2>
        <ul class="footer-links">
{links}
          <li><a href="tools.html">Free tools</a></li>
        </ul>
      </div>
      <div>
        <h2>Contact</h2>
        <div class="footer-contact">
          <a href="tel:{PHONE[1]}">{PHONE[0]}</a>
          <a href="mailto:{EMAIL}">{EMAIL}</a>
          <a href="{WA}" target="_blank" rel="noopener">WhatsApp us</a>
          <address>Registered office:<br>{ADDRESS}</address>
        </div>
      </div>
    </div>
    <div class="footer-bottom">
      <p>© 2026 Zipkul Brands Pvt. Ltd. All rights reserved. <a href="privacy.html">Privacy policy</a> · <a href="terms.html">Terms</a></p>
      <p class="fine-print">{DISCLAIMER} Platform and brand names and logos belong to their owners; Zipkul is not affiliated with them.</p>
    </div>
  </div>
</footer>
<a class="wa-float" href="{WA}" target="_blank" rel="noopener" aria-label="Chat with Zipkul on WhatsApp">{WA_ICON}<span class="wa-label">WhatsApp us</span></a>
{prompt}'''

def cta(heading="Let’s grow your business online.", lead="Tell us about your products. We’ll tell you, honestly, where to start."):
    return f'''<section class="cta" aria-labelledby="cta-title">
  {SPEED_BG}
  <div class="wrap reveal">
    <h2 class="h-lg" id="cta-title">{heading}</h2>
    <p class="lead">{lead}</p>
    <div class="btn-row">
      <a class="btn btn-dark" href="contact.html">Talk to us</a>
      <a class="btn btn-ghost" href="{WA}" target="_blank" rel="noopener">WhatsApp us</a>
    </div>
    <p class="contact-inline"><a href="tel:{PHONE[1]}">{PHONE[0]}</a><a href="mailto:{EMAIL}">{EMAIL}</a></p>
  </div>
</section>'''

def brand_marquee():
    one = "".join(f'<li><span class="disc"><img src="brands/web/{f}" alt="{a}" width="120" height="48" loading="lazy" decoding="async"></span></li>' for f, a in BRANDS)
    dup = "".join(f'<li aria-hidden="true"><span class="disc"><img src="brands/web/{f}" alt="" width="120" height="48" loading="lazy" decoding="async"></span></li>' for f, a in BRANDS)
    return f'<div class="marquee"><ul class="marquee-track">{one}{dup}</ul></div>'


def brands_strip(cls="paper"):
    return f'''<section class="section brands {cls}" aria-labelledby="brands-title">
  <div class="wrap reveal">
    <h2 class="h-sm" id="brands-title">Brands our founder has worked with</h2>
    {brand_marquee()}
  </div>
</section>'''

def platforms_section():
    groups = "\n".join(f'''      <div class="platform-group {cls}">
        <h3>{name}</h3>
        <ul class="tiles">
{chr(10).join(f'          <li class="tile">{plate(p)}<span class="name">{p}</span></li>' for p in items)}
        </ul>
      </div>''' for name, items, cls in PLATFORMS)
    return f'''<section class="section navy" aria-labelledby="plat-title">
  {SPEED_BG}
  <div class="wrap">
    <div class="section-head reveal">
      <h2 class="h-lg title" id="plat-title">Platforms we help you sell on.</h2>
      <p class="lead">Marketplaces, quick commerce, your own website and global stores. We help you choose the right mix for your products.</p>
    </div>
    <div class="platform-groups reveal-stagger">
{groups}
    </div>
  </div>
</section>'''

def plans_section(cls="white", teaser=False):
    chips = "".join(f'<li class="chip">{t}</li>' for t in ["Marketplace management", "Listings and SEO", "Advertising", "Social and performance marketing",
                                              "Channel expansion", "Compliance support"])
    tiers = [("Basic", "15,000", "plan-basic", ""), ("Advanced", "25,000", "plan-advanced", ""), ("Premium", "60,000", "plan-premium", " tier-top")]
    cards = "".join(f'''<li class="tier{top}"><h3>{n}</h3><p class="price">₹{amt}<span> a month</span></p>
        <a class="btn {'btn-primary' if top else 'btn-ghost'}" href="contact.html?service={k}">Ask about {n}<span class="sr-only"> plan</span></a></li>''' for n, amt, k, top in tiers)
    return f'''<section class="section {cls}" id="plans" aria-labelledby="plans-title">
  <div class="wrap">
    <div class="section-head reveal">
      <h2 class="h-lg title" id="plans-title">Brand growth subscription.</h2>
      <p class="lead">Plans start from ₹15,000 a month. Tell us what your brand needs and we will shape the work around it. We do the work with you, and we tell you honestly what makes sense.</p>
    </div>
    <ul class="tiers reveal-stagger">{cards}</ul>
    <div class="plan-more reveal">
      <p class="plan-label">Services you can choose from</p>
      <ul class="chips chips-lg">{chips}</ul>
      <p class="fine-note">Consultation charges apply. We do not guarantee sales, rankings, funding, grants, loans or delivery times.</p>
      {'<div class="btn-row"><a class="btn btn-ghost" href="services.html">See all services</a></div>' if teaser else ''}
    </div>
  </div>
</section>'''

def page(filename, title, description, body, extra_head="", consult=True, base=False, noindex=False):
    url = SITE_URL + ("/" if filename == "index.html" else "/" + filename)
    base_tag = '<base href="/">\n' if base else ""
    robots = '<meta name="robots" content="noindex">\n' if noindex else ""
    canon = "" if noindex else f'<link rel="canonical" href="{url}">\n<meta property="og:url" content="{url}">\n'
    doc = f'''<!DOCTYPE html>
<html lang="en-IN">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
{base_tag}{robots}<title>{html.escape(title)}</title>
<meta name="description" content="{html.escape(description)}">
<meta name="theme-color" content="#0D1838">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Zipkul Brands Pvt. Ltd.">
<meta property="og:title" content="{html.escape(title)}">
<meta property="og:description" content="{html.escape(description)}">
<meta property="og:image" content="{SITE_URL}/assets/og.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:locale" content="en_IN">
<meta name="twitter:card" content="summary_large_image">
{canon}
<link rel="icon" type="image/png" href="assets/favicon.png">
<link rel="apple-touch-icon" href="assets/apple-touch-icon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Manrope:wght@500;600;700&amp;family=Sora:wght@600;700;800&amp;display=swap">
<link rel="stylesheet" href="css/styles.css">
<link rel="preload" as="image" href="assets/logo-sm.png">
<script>document.documentElement.classList.add("js");</script>
{extra_head}</head>
<body>
{header(filename)}
<main id="main">
{body}
</main>
{footer(consult)}
<script src="js/main.js" defer></script>
{"<script src=\"js/tools.js\" defer></script>" if filename == "tools.html" else ""}
</body>
</html>
'''
    with open(os.path.join(OUT, filename), "w", encoding="utf-8") as fh:
        fh.write(doc)


PAST_NOTE = ("These are results from the founder’s own brand and from brands he has worked with. They show his track record. "
             "They are not a promise of results for your brand.")

def stats(items, cls=""):
    li = "".join(f'<li><p class="big">{n}</p><p>{t}</p></li>' for n, t in items)
    return f'<ul class="stats {cls}">{li}</ul>'

FOUNDER_STATS = [("9+", "Years in e-commerce: entrepreneurship, agency and brand side"),
                 ("10+", "Brands and MSMEs grown on marketplaces"),
                 ("₹7 Cr", "Built at Gosmartkart, the company he founded and ran")]

def proof_home():
    return f'''<section class="section paper proof" aria-labelledby="proof-title">
  <div class="wrap reveal">
    <h2 class="h-lg title" id="proof-title">Built by a founder who has done this work.</h2>
    {stats(FOUNDER_STATS)}
    <h3 class="logos-title">Brands our founder has worked with</h3>
    {brand_marquee()}
    <a class="text-link" href="founder.html">Read the founder’s journey</a>
  </div>
</section>'''


# ============================================================ FAQ
FAQS = [
    ("What does Zipkul do?", "We help Indian MSMEs and small brands sell online: marketplace set-up, listings, creatives, ads, registrations and more. We work as a partner that does the work with you."),
    ("Where are you based?", "Our registered office is in Lucknow, Uttar Pradesh. We support Indian MSMEs, small brands and small enterprises."),
    ("Which platforms do you help with?", "Marketplaces such as Amazon, Flipkart, Meesho and Myntra, quick commerce, your own D2C website and global stores. See the full list of platforms on the home page."),
    ("How much does it cost?", "Our brand growth subscription starts from ₹15,000 a month. Consultation charges apply. We explain what fits your brand before you decide."),
    ("Do you guarantee sales or rankings?", "No. We do not promise sales, rankings, funding, grants, loans or delivery times. We do the work with you and tell you honestly what makes sense."),
    ("Do you give loans or grants?", "No. Zipkul is a private company and is not affiliated with any government body. We guide you on what may apply and help with the paperwork. Approval of any scheme, grant or loan is decided by the relevant authority."),
    ("What do I need to get started?", "Tell us what you sell and where you want to grow. After that we tell you which registrations and documents your category may need."),
    ("How do I reach you?", f"Call or WhatsApp {PHONE[0]}, email {EMAIL}, or send your details with the form on the Contact page."),
]

def faq_section(cls="paper"):
    items = "\n".join(f'      <details class="faq-item"><summary>{q}</summary><p>{a}</p></details>' for q, a in FAQS)
    return f'''<section class="section {cls}" id="faq" aria-labelledby="faq-title">
  <div class="wrap">
    <div class="section-head reveal"><h2 class="h-lg title" id="faq-title">Questions we hear often.</h2></div>
    <div class="faq reveal">
{items}
    </div>
  </div>
</section>'''

faq_ld = {"@context": "https://schema.org", "@type": "FAQPage",
          "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in FAQS]}

# ============================================================ HOME
holds = [
    ("Not knowing where to start", "Which platform, which account, which first step? It is hard to know."),
    ("Weak listings", "Thin details and poor photos make buyers scroll past good products."),
    ("Ad money wasted", "Ads without a plan spend fast and bring little back."),
    ("Slow delivery", "Shipping everything from one city can make delivery slower for buyers far away."),
    ("Registrations and paperwork", "Registrations, compliance and forms take time away from running the business."),
    ("Limited access to funding", "Growth needs money, and getting ready to raise it is not simple."),
]
holds_html = "\n".join(f'      <li><span class="num" aria-hidden="true">{i:02d}</span><div><h3>{t}</h3><p>{d}</p></div></li>' for i, (t, d) in enumerate(holds, 1))
svc_links = "\n".join(f'      <li><a href="services.html#{s[0]}"><span class="i">{n:02d}</span><span class="t">{s[1]}</span></a></li>' for n, s in enumerate(SERVICES, 1))
steps_html = "\n".join(f'      <li class="step"><span class="n" aria-hidden="true">{i}</span><h3><span class="sr-only">Step {i}: </span>{t}</h3><p>{d}</p></li>' for i, (t, d) in enumerate(STEPS, 1))

org_ld = {"@context": "https://schema.org", "@type": "Organization", "name": "Zipkul Brands Pvt. Ltd.", "slogan": TAGLINE,
          "url": SITE_URL, "logo": SITE_URL + "/assets/logo.png", "email": EMAIL, "telephone": PHONE[1],
          "address": {"@type": "PostalAddress", "streetAddress": "252/240 Rakabganj, Nehrucross", "addressLocality": "Lucknow",
                      "postalCode": "226004", "addressRegion": "Uttar Pradesh", "addressCountry": "IN"}}

home = f'''<section class="hero navy" aria-labelledby="hero-title">
  {JAALI}{SPEED_BG}
  <div class="wrap hero-grid">
    <div class="hero-copy">
      <div class="hero-mark">{SPEED}</div>
      <h1 class="h-xl" id="hero-title">Your products deserve a <span class="accent">bigger market.</span></h1>
      <p class="lead">Zipkul helps Indian MSMEs and small brands sell online across marketplaces, D2C and quick commerce.</p>
      <div class="btn-row">
        <a class="btn btn-primary" href="contact.html">Talk to us</a>
        <a class="btn btn-ghost" href="services.html">See our services</a>
      </div>
    </div>
    <div class="hero-art">{viz.hero_catalogue()}</div>
  </div>
</section>

{proof_home()}

<section class="section white" aria-labelledby="why-title">
  <div class="wrap split">
    <div class="reveal">
      <h2 class="h-lg title" id="why-title">Your customers are already shopping online.</h2>
      <p class="lead">Customers are buying online. A small business can now reach the whole country without opening a shop in every city.</p>
    </div>
    <div class="reveal why-points">
      <p class="big">Many good Indian businesses make good products but struggle to expand because selling online feels complex.</p>
      <p>Now is the time for small businesses to go online, and they need a partner who does the work with them. This supports Atmanirbhar Bharat and Vocal for Local.</p>
    </div>
  </div>
</section>

<section class="section navy" aria-labelledby="hold-title">
  {SPEED_BG}
  <div class="wrap">
    <div class="section-head reveal">
      <h2 class="h-lg title" id="hold-title">Good products. Hard road online.</h2>
      <p class="lead">These are the problems business owners face most. We help with each one.</p>
    </div>
    <ol class="holds reveal-stagger">
{holds_html}
    </ol>
  </div>
</section>

<section class="section paper" aria-labelledby="svc-title">
  <div class="wrap">
    <div class="section-head reveal">
      <h2 class="h-lg title" id="svc-title">Eleven services. One partner.</h2>
      <p class="lead">From your first seller account to new markets abroad. Pick what you need, or let us handle the whole journey.</p>
    </div>
    <ul class="svc-list reveal">
{svc_links}
    </ul>
    <div class="btn-row reveal"><a class="btn btn-primary" href="services.html">See our services</a></div>
  </div>
</section>

{platforms_section()}

<section class="section paper" aria-labelledby="how-title">
  <div class="wrap">
    <div class="section-head reveal"><h2 class="h-lg title" id="how-title">Five clear steps. We do them with you.</h2></div>
    <ol class="steps unlock">
{steps_html}
    </ol>
  </div>
</section>

<section class="section white" aria-labelledby="start-title">
  <div class="wrap">
    <div class="section-head reveal"><h2 class="h-lg title" id="start-title">Not sure where to start?</h2></div>
    <ul class="chooser reveal-stagger">
      <li><a href="contact.html?service=onboarding"><strong>I am not selling online yet</strong><span>Start with account set-up</span></a></li>
      <li><a href="contact.html?service=listings"><strong>I sell, but sales are not moving</strong><span>Start with listings and creatives</span></a></li>
      <li><a href="contact.html?service=management"><strong>I sell on marketplaces and want to scale</strong><span>Start with channel management</span></a></li>
    </ul>
    <p class="tools-line reveal">Prefer to check your numbers first? Try the free <a class="text-link" href="tools.html#margin">margin calculator</a>, the <a class="text-link" href="tools.html#ads">ad profit calculator</a> or the <a class="text-link" href="tools.html#ready">readiness check</a>.</p>
  </div>
</section>

{plans_section("paper", teaser=True)}

{faq_section("white")}

{cta()}'''
page("index.html", "Zipkul Brands | E-commerce growth partner for Indian MSMEs",
     "Zipkul Brands helps Indian MSMEs and small brands sell online across marketplaces, D2C websites and quick commerce. Based in Lucknow.",
     home, f'<script type="application/ld+json">{json.dumps(org_ld, ensure_ascii=False)}</script>\n<script type="application/ld+json">{json.dumps(faq_ld, ensure_ascii=False)}</script>\n')

# ============================================================ SERVICES
rows = ""
for n, (k, t, d, tag, fn) in enumerate(SERVICES, 1):
    flip = " flip" if n % 2 == 0 else ""
    rows += f'''
    <article class="svc-row{flip} reveal" id="{k}">
      <div class="svc-text">
        <span class="num" aria-hidden="true">{n:02d}</span>
        <h2 class="h-md">{t}</h2>
        {f'<p class="tag">{tag}</p>' if tag else ''}
        <p class="lead">{d}</p>
        <a class="text-link" href="contact.html?service={k}">Ask about this<span class="sr-only">: {t}</span></a>
      </div>
      <div class="svc-viz">{fn()}</div>
    </article>'''

services = f'''<section class="page-hero navy" aria-labelledby="page-title">
  {JAALI}{SPEED_BG}
  <div class="wrap">
    <div class="hero-mark">{SPEED}</div>
    <h1 class="h-lg title" id="page-title">Everything a small brand needs to <span class="accent">sell online.</span></h1>
    <p class="lead">Take one service or the full set. Either way, we do the work with you and tell you honestly what makes sense for your business.</p>
    <div class="btn-row"><a class="btn btn-primary" href="contact.html">Talk to us</a><a class="btn btn-ghost" href="#plans">See plans</a></div>
  </div>
</section>

<section class="section paper svc-rows" aria-label="Our services">
  <div class="wrap">{rows}
  </div>
</section>

<section class="section white" aria-labelledby="who-title">
  <div class="wrap">
    <div class="section-head reveal"><h2 class="h-lg title" id="who-title">Who does what.</h2><p class="lead">Clear roles from day one.</p></div>
    <div class="who reveal-stagger">
      <div><h3>Zipkul</h3><p>Prepares accounts and registrations, writes listings and creatives, plans and runs ads, and reviews results with you.</p></div>
      <div><h3>You</h3><p>Your products and stock, and the final say on prices and ad budgets.</p></div>
      <div><h3>Marketplace or authority</h3><p>Account approval, rankings, payouts, and approval of any scheme, grant or loan.</p></div>
    </div>
  </div>
</section>

{plans_section("paper")}

{platforms_section()}

{cta("Not sure which service you need?", "Tell us about your business. We’ll help you pick the right first step.")}'''
page("services.html", "Services | Zipkul Brands",
     "Marketplace onboarding, listings and SEO, A+ content, advertising, VPOB and APOB support, global expansion, trademark and funding readiness for Indian MSMEs.",
     services)

# ============================================================ GOVERNMENT SUPPORT
areas = [
    ("bank", "Funding", "Programmes that can support MSMEs with loans and finance to grow."),
    ("star", "Grants", "Support that can help with specific costs of building and growing a business."),
    ("globe", "Exports", "Programmes that can support businesses taking their products to global markets."),
    ("seed", "Incubators", "Incubator programmes that support new and growing businesses."),
]
areas_html = "\n".join(f'      <li><span class="ico">{ico(i)}</span><h3>{t}</h3><p>{d}</p></li>' for i, t, d in areas)
gov = f'''<section class="page-hero navy" aria-labelledby="page-title">
  {JAALI}{SPEED_BG}
  <div class="wrap hero-grid">
    <div class="hero-copy">
      <div class="hero-mark">{SPEED}</div>
      <h1 class="h-lg" id="page-title">Government support for MSMEs, <span class="accent">made simpler.</span></h1>
      <p class="lead">Indian government programmes can support MSME funding, grants and exports. Many business owners don’t know how to approach them. We help you understand what may apply and prepare your documents.</p>
      <div class="btn-row"><a class="btn btn-primary" href="contact.html?service=funding">Talk to us</a></div>
    </div>
    <div class="hero-art">{viz.viz_funding()}</div>
  </div>
</section>

<section class="section paper" aria-labelledby="areas-title">
  <div class="wrap">
    <div class="section-head reveal">
      <h2 class="h-lg title" id="areas-title">Help that many businesses never ask for.</h2>
      <p class="lead">Programmes exist to help small businesses grow. The hard part is knowing which ones may fit and what they ask for.</p>
    </div>
    <ul class="areas reveal-stagger">
{areas_html}
    </ul>
  </div>
</section>

<section class="section navy" aria-labelledby="size-title">
  {SPEED_BG}
  <div class="wrap split">
    <div class="reveal">
      <h2 class="h-lg title" id="size-title">The right route depends on your size and growth.</h2>
      <p class="lead">A small business and a fast-growing brand need different things. Our consultants help you see which programme, grant, loan or investment route may suit you, and get your papers ready for it.</p>
      <p class="lead">Consultation charges apply. We guide you; we do not guarantee any approval, funding, grant or loan.</p>
    </div>
    <ol class="how reveal-stagger">
      <li><span class="n" aria-hidden="true">1</span><div><h3>Understand your business</h3><p>We learn what you make, where you sell and what you want to do next.</p></div></li>
      <li><span class="n" aria-hidden="true">2</span><div><h3>See what may apply</h3><p>We explain the options in plain words, for your size and your plans.</p></div></li>
      <li><span class="n" aria-hidden="true">3</span><div><h3>Prepare your documents</h3><p>We help you gather and organise the papers an application may need.</p></div></li>
    </ol>
  </div>
</section>

<section class="section white" aria-labelledby="export-title">
  <div class="wrap split">
    <div class="reveal">
      <h2 class="h-lg title" id="export-title">Taking your products abroad.</h2>
      <p class="lead">Export is a big step. Our consultancy covers loans and grants that may be open to exporters, and how to sell on global marketplaces such as Amazon.</p>
      <div class="btn-row"><a class="btn btn-primary" href="services.html#global">See global expansion</a></div>
    </div>
    <div class="reveal">{viz.viz_world()}</div>
  </div>
</section>

<section class="section paper" aria-labelledby="paper-title">
  <div class="wrap split">
    <div class="reveal">
      <h2 class="h-lg title" id="paper-title">We help with the paperwork.</h2>
      <p class="lead">Forms and documents are where many applications stall. We help you prepare them, so you can focus on running your business.</p>
    </div>
    <ul class="checks reveal-stagger">
      <li>Understand what each programme may ask for</li>
      <li>Gather and organise your documents</li>
      <li>Get your registrations in order</li>
      <li>Prepare your business for grants, loans and investment rounds</li>
    </ul>
  </div>
</section>

{cta("Find out what may apply to your business.", "Share a few details. We’ll help you understand your options and what to prepare.")}

<section class="section navy fine-section" aria-label="Please note"><div class="wrap"><p class="fine-print">Please note: {DISCLAIMER}</p></div></section>'''
page("government-support.html", "Government Support for MSMEs | Zipkul Brands",
     "Zipkul helps Indian MSMEs understand which government programmes for funding, grants and exports may apply, and prepare their documents.", gov)

# ============================================================ ABOUT
values = [("We do the work with you", "We don’t just advise. We roll up our sleeves and build it alongside you."),
          ("Honest advice", "We tell you what makes sense for your business, even when it is not what you hoped to hear."),
          ("Speed with discipline", "We move fast, and we do it carefully."),
          ("We grow when you grow", "Your growth is how we measure our own.")]
values_html = "\n".join(f'      <li><span class="num" aria-hidden="true">{i:02d}</span><h3>{t}</h3><p>{d}</p></li>' for i, (t, d) in enumerate(values, 1))
journey = [("Founder", "Founded and ran Gosmartkart, and built it to ₹7 Cr. Founder first, then operator."),
           ("Agency", "Ran e-commerce for seven client brands at the same time, across D2C, quick commerce and marketplaces. One framework, applied to each category."),
           ("Brand side", "Carried the profit and loss for a brand’s category across marketplaces and its own website."),
           ("Zipkul", "Taking the same method to Indian MSMEs, as a partner that does the work with them.")]
journey_html = "\n".join(f'      <li><span class="dot" aria-hidden="true">{i}</span><h3>{t}</h3><p>{d}</p></li>' for i, (t, d) in enumerate(journey, 1))
bsr = [("#1", "Board Games", "Popcorn Games & Puzzles, 10 Classic Board Games", None), ("#2", "Eye Gels", "Indeekos, Under Eye Gel Cream", ("indeekos.png", "Indeekos")),
       ("#4", "Isabgol", "Softovac-SF, Bowel Regulator Powder", ("softovac.png", "Softovac"))]
def bsr_logo(l):
    if l: return f'<span class="bsr-plate"><img src="brands/web/{l[0]}" alt="{l[1]}" width="120" height="48" loading="lazy" decoding="async"></span>'
    return '<span class="bsr-plate"><span class="bsr-word">Popcorn Games &amp; Puzzles</span></span>'
bsr_html = "\n".join(f'      <li><p class="rank">{r}</p>{bsr_logo(l)}<h3>{c}</h3><p>{d}</p></li>' for r, c, d, l in bsr)
method = [("Audit", "Catalogue, keyword gap, competitor set, unit economics. Before any spend."),
          ("Fix the base", "Listings, imagery, A+, reviews. Conversion before traffic."),
          ("Scale the hero", "Put the budget behind the product that already converts. Rank it, then widen."),
          ("Systematise", "Dashboards, a weekly review, written SOPs.")]
method_html = "\n".join(f'      <li class="step"><span class="n" aria-hidden="true">{i}</span><h3><span class="sr-only">Step {i}: </span>{t}</h3><p>{d}</p></li>' for i, (t, d) in enumerate(method, 1))

about = f'''<section class="page-hero navy" aria-labelledby="page-title">
  {JAALI}{SPEED_BG}
  <div class="wrap">
    <div class="hero-mark">{SPEED}</div>
    <h1 class="h-lg title" id="page-title">A growth partner for <span class="accent">Indian MSMEs.</span></h1>
    <p class="lead">Zipkul Brands Pvt. Ltd. is a Lucknow-based e-commerce growth partner for Indian MSMEs, small brands and small enterprises. We help them sell online through marketplaces, their own D2C websites and quick commerce, and later in global markets.</p>
  </div>
</section>

<section class="section paper" aria-labelledby="vision-title">
  <div class="wrap">
    <h2 class="h-sm" id="vision-title">Our vision</h2>
    <p class="vision reveal"><span class="q">“</span>Help Indian MSMEs grow online, so every business can reach customers across the country.<span class="q">”</span></p>
  </div>
</section>

<section class="section white" aria-labelledby="name-title">
  <div class="wrap">
    <div class="section-head reveal">
      <h2 class="h-lg title" id="name-title">What Zipkul means.</h2>
      <p class="lead">Our tagline says it: {TAGLINE.lower()}.</p>
    </div>
    <div class="name-grid reveal-stagger">
      <div class="name-card zip"><p class="word" aria-hidden="true">Zip</p><p><strong>Zip</strong> is speed. We help businesses move fast online.</p></div>
      <div class="name-card kul"><p class="word" aria-hidden="true">Kul<span class="dev" lang="hi">कुल</span></p><p><strong>Kul</strong> (<span lang="hi">कुल</span>) means both family and all. Every business we work with joins the family, and we want growth to reach all of them.</p></div>
    </div>
  </div>
</section>

<section class="section navy" aria-labelledby="belief-title">
  {SPEED_BG}
  <div class="wrap split">
    <div class="reveal"><h2 class="h-lg title" id="belief-title">Good products deserve a fair chance online.</h2></div>
    <div class="reveal">
      <p class="lead nomargin">Many good Indian businesses make good products but struggle to expand because selling online feels complex.</p>
      <p class="lead">Now is the time for small businesses to go online, and they need a partner who does the work with them. This supports Atmanirbhar Bharat and Vocal for Local.</p>
    </div>
  </div>
</section>

<section class="section paper" id="founder" aria-labelledby="journey-title">
  <div class="wrap founder-teaser">
    <img class="portrait" src="assets/founder.jpg" width="720" height="960" alt="Sushmit Sharma, CEO of Zipkul Brands" loading="lazy" decoding="async">
    <div class="reveal">
      <h2 class="h-lg title" id="journey-title">Meet our founder.</h2>
      <p class="lead">Sushmit Sharma has worked in e-commerce for 9+ years, as a founder, in an agency and on the brand side.</p>
      <p><a class="btn btn-primary" href="founder.html">See the founder’s journey</a></p>
    </div>
  </div>
</section>

{brands_strip("white")}

<section class="section paper" aria-labelledby="note-title">
  <div class="wrap">
    <h2 class="h-sm" id="note-title">A note from our CEO</h2>
    <figure class="note reveal">
      <blockquote>
        <p>“I have spent 9+ years in e-commerce watching how businesses scale. I have also seen why many small businesses can’t: they have the product and the will, but not the right partner.</p>
        <p>Zipkul exists to be that partner, so more Indian businesses can reach customers across the country and, one day, the world.”</p>
      </blockquote>
      <figcaption><img class="avatar" src="assets/founder.jpg" width="72" height="96" alt="" loading="lazy" decoding="async"><span>Sushmit Sharma, CEO<small>Zipkul Brands Pvt. Ltd.</small></span></figcaption>
    </figure>
  </div>
</section>

<section class="section white" aria-labelledby="values-title">
  <div class="wrap">
    <div class="section-head reveal"><h2 class="h-lg title" id="values-title">How we work with you.</h2></div>
    <ol class="values reveal-stagger">
{values_html}
    </ol>
  </div>
</section>

{cta()}'''
page("about.html", "About | Zipkul Brands",
     "Zipkul Brands is a Lucknow-based e-commerce growth partner for Indian MSMEs. Read our vision, what our name means, the founder’s journey and a note from our CEO.", about)

# ============================================================ FOUNDER
founder = f'''<section class="page-hero navy" aria-labelledby="page-title">
  {JAALI}{SPEED_BG}
  <div class="wrap founder-hero">
    <img class="portrait" src="assets/founder.jpg" width="720" height="960" alt="Sushmit Sharma, CEO of Zipkul Brands">
    <div>
      <div class="hero-mark">{SPEED}</div>
      <h1 class="h-lg title" id="page-title">Sushmit Sharma, <span class="accent">founder and CEO.</span></h1>
      <p class="lead">Nine-plus years in e-commerce: as a founder, in an agency and on the brand side. Now building Zipkul to help Indian MSMEs grow online.</p>
    </div>
  </div>
</section>

'''+f'''<section class="section paper" aria-labelledby="journey-title">
  <div class="wrap">
    <div class="section-head reveal">
      <h2 class="h-lg title" id="journey-title">The founder’s journey.</h2>
      <p class="lead">Sushmit Sharma has worked in e-commerce for 9+ years, as a founder, in an agency and on the brand side.</p>
    </div>
    <ol class="journey unlock" aria-label="Founder journey">
{journey_html}
    </ol>
  </div>
</section>

<section class="section navy" aria-labelledby="record-title">
  {SPEED_BG}
  <div class="wrap">
    <div class="section-head reveal"><h2 class="h-lg title" id="record-title">The track record.</h2></div>
    <div class="reveal">{stats(FOUNDER_STATS)}</div>
    <h3 class="logos-title reveal">Best Seller Rank, three categories</h3>
    <ul class="bsr unlock">
{bsr_html}
    </ul>
    <p class="fine-note reveal">Three categories, three brands, all in the top four. Best Seller Rank changes often.</p>
  </div>
</section>

<section class="section paper" aria-labelledby="method-title">
  <div class="wrap">
    <div class="section-head reveal">
      <h2 class="h-lg title" id="method-title">How he runs a channel.</h2>
      <p class="lead">The same four steps work for a small brand and a big one. The category changes. The method does not.</p>
    </div>
    <ol class="steps steps-4 unlock">
{method_html}
    </ol>
  </div>
</section>


{brands_strip("white")}

{cta()}'''
page("founder.html", "Founder’s journey | Zipkul Brands",
     "Sushmit Sharma, founder and CEO of Zipkul Brands: his journey in e-commerce as a founder, in an agency and on the brand side, his track record and how he runs a channel.", founder)

# ============================================================ CONTACT
options = "\n".join(f'              <option value="{html.escape(s[1] + (" (" + s[3][0].lower() + s[3][1:] + ")" if s[3] else ""))}" data-key="{s[0]}">{s[1]}</option>' for s in SERVICES)
options += ('\n              <option value="Basic plan (₹15,000 a month)" data-key="plan-basic">Basic plan</option>'
            '\n              <option value="Advanced plan (₹25,000 a month)" data-key="plan-advanced">Advanced plan</option>'
            '\n              <option value="Premium plan (₹60,000 a month)" data-key="plan-premium">Premium plan</option>'
            '\n              <option value="Government support" data-key="government">Government support</option>'
            '\n              <option value="Not sure yet" data-key="unsure">Not sure yet</option>')

contact = f'''<section class="page-hero navy" aria-labelledby="page-title">
  {JAALI}{SPEED_BG}
  <div class="wrap">
    <div class="hero-mark">{SPEED}</div>
    <h1 class="h-lg title" id="page-title">Let’s talk about <span class="accent">your business.</span></h1>
    <p class="lead">Tell us what you sell and where you want to grow. We’ll reply on WhatsApp or call you back.</p>
  </div>
</section>

<section class="section paper" aria-label="Contact form and details">
  <div class="wrap contact-grid">
    <div class="form-card reveal">
      <h2 class="h-md">Send us your details</h2>
      <p class="muted">Fields marked <span class="req">*</span> are required.</p>
      <form id="contact-form" name="contact" method="POST" action="/contact.html" data-netlify="true" netlify-honeypot="bot-field" novalidate>
        <input type="hidden" name="form-name" value="contact">
        <p class="hp" aria-hidden="true"><label>Leave this empty <input name="bot-field" tabindex="-1" autocomplete="off"></label></p>
        <div class="form-row two">
          <div class="field"><label for="name">Your name <span class="req" aria-hidden="true">*</span></label><input id="name" name="name" type="text" autocomplete="name" required aria-required="true" aria-describedby="name-error"><span class="error" id="name-error" role="alert"></span></div>
          <div class="field"><label for="business">Business name <span class="opt">(optional)</span></label><input id="business" name="business" type="text" autocomplete="organization"></div>
        </div>
        <div class="form-row two">
          <div class="field"><label for="phone">Phone <span class="req" aria-hidden="true">*</span></label><input id="phone" name="phone" type="tel" inputmode="tel" autocomplete="tel" required aria-required="true" aria-describedby="phone-error"><span class="error" id="phone-error" role="alert"></span></div>
          <div class="field"><label for="email">Email <span class="opt">(optional)</span></label><input id="email" name="email" type="email" autocomplete="email" aria-describedby="email-error"><span class="error" id="email-error" role="alert"></span></div>
        </div>
        <div class="field"><label for="service">Service needed <span class="opt">(optional)</span></label>
          <select id="service" name="service"><option value="">Choose a service</option>
{options}
          </select></div>
        <div class="field"><label for="message">Message <span class="opt">(optional)</span></label><textarea id="message" name="message" rows="5" placeholder="What do you sell, and where would you like to sell it?"></textarea></div>
        <button class="btn btn-primary" type="submit">Send my details</button>
        <p class="form-hint">We receive your details by email. WhatsApp then opens with them filled in, so you can send them there too. By sending, you agree to our <a href="privacy.html">privacy policy</a>.</p>
        <div class="form-status" id="form-status" tabindex="-1" role="status"><strong>Thank you. We have your details.</strong> WhatsApp is opening with them filled in. You can press <b>send</b> there to reach us faster. If WhatsApp did not open, <a id="wa-fallback" href="{WA}" target="_blank" rel="noopener">tap here to open it</a>.</div>
      </form>
    </div>
    <aside class="info-card reveal" aria-labelledby="reach-title">
      {SPEED_BG}
      <h2 id="reach-title">Reach us directly</h2>
      <div class="info-list">
        <div><span class="label">Call or WhatsApp</span><a href="tel:{PHONE[1]}">{PHONE[0]}</a></div>
        <div><span class="label">Email</span><a href="mailto:{EMAIL}">{EMAIL}</a></div>
        <div><span class="label">Registered office</span><address>Zipkul Brands Pvt. Ltd.<br>{ADDRESS}</address></div>
      </div>
    </aside>
  </div>
</section>

{faq_section("white")}'''
page("contact.html", "Contact | Zipkul Brands",
     f"Talk to Zipkul Brands in Lucknow. Call {PHONE[0]}, email {EMAIL}, or send us your details.", contact, consult=False)

# ============================================================ TOOLS
def num(id_, label, hint=""):
    return f'<div class="field"><label for="{id_}">{label}</label><input id="{id_}" type="text" inputmode="decimal" autocomplete="off"{f" placeholder=\"{hint}\"" if hint else ""}></div>'

margin_fields = "".join([num("m-price", "Selling price (₹)"), num("m-cost", "Landed cost per unit (₹)"), num("m-pack", "Packaging per order (₹)"),
    num("m-fee", "Marketplace fee (% of price)"), num("m-fixed", "Fixed fee per order (₹)"), num("m-ship", "Shipping per order (₹)"),
    num("m-ad", "Ad cost per order (₹)"), num("m-ret", "Return rate (%)"), num("m-retship", "Return shipping per return (₹)"),
    num("m-unrec", "Share of returned cost you cannot recover (%)"), num("m-units", "Orders a month")])
ads_fields = "".join([num("a-spend", "Ad spend (₹)"), num("a-orders", "Orders from ads"), num("a-price", "Selling price (₹)"),
    num("a-cost", "Product cost per unit (₹)"), num("a-fee", "Marketplace fee (% of price)"), num("a-ship", "Shipping per order (₹)")])
ready_qs = ["I have a GST number, or I know what I need to register.", "My brand and product names are final.",
            "I have clear photos of every product.", "I know my landed cost and the lowest price I can sell at.",
            "I have stock ready to fulfil orders.", "I have packaging that protects products in transit.",
            "Someone can answer customer messages and returns.", "I have set a monthly budget for ads."]
ready_html = "\n".join(f'<fieldset class="q"><legend>{i}. {q}</legend><label><input type="radio" name="q{i}" value="1"> Yes</label><label><input type="radio" name="q{i}" value="0"> Not yet</label></fieldset>' for i, q in enumerate(ready_qs, 1))
import json as _j
ready_js = _j.dumps(ready_qs, ensure_ascii=False)

tools_body = f'''<section class="page-hero navy" aria-labelledby="page-title">
  {JAALI}{SPEED_BG}
  <div class="wrap">
    <h1 class="h-lg title" id="page-title">Free tools for <span class="accent">sellers.</span></h1>
    <p class="lead">Check your numbers before you list or spend. Everything runs in your browser, and nothing you type is sent to us.</p>
  </div>
</section>

<section class="section paper" aria-label="Free tools">
  <div class="wrap">
    <div class="tabs" role="tablist" aria-label="Free tools">
      <button role="tab" id="t-margin" aria-controls="margin" aria-selected="true" type="button">Margin calculator</button>
      <button role="tab" id="t-ads" aria-controls="ads" aria-selected="false" type="button" tabindex="-1">Ad profit calculator</button>
      <button role="tab" id="t-ready" aria-controls="ready" aria-selected="false" type="button" tabindex="-1">Readiness check</button>
    </div>

    <div class="panel" id="margin" role="tabpanel" aria-labelledby="t-margin">
      <h2 class="h-md">Check your margin before you list.</h2>
      <p class="muted">Type your own numbers from your seller panel. We do not assume any marketplace rate. This is an estimate, not advice or a promise.</p>
      <form class="calc" data-calc="margin" novalidate>
        <div class="calc-grid">{margin_fields}</div>
        <div class="btn-row"><button class="btn btn-primary" type="submit">Work it out</button><button class="btn btn-ghost" type="button" data-sample>Load sample numbers</button><button class="btn btn-ghost" type="reset">Clear</button></div>
      </form>
      <div class="result" id="margin-out" role="status" aria-live="polite" hidden></div>
    </div>

    <div class="panel" id="ads" role="tabpanel" aria-labelledby="t-ads" hidden>
      <h2 class="h-md">Does your ad spend pay back?</h2>
      <p class="muted">Use figures from your own ads report. A higher ROAS is not always a profit. This shows both.</p>
      <form class="calc" data-calc="ads" novalidate>
        <div class="calc-grid">{ads_fields}</div>
        <div class="btn-row"><button class="btn btn-primary" type="submit">Work it out</button><button class="btn btn-ghost" type="button" data-sample>Load sample numbers</button><button class="btn btn-ghost" type="reset">Clear</button></div>
      </form>
      <div class="result" id="ads-out" role="status" aria-live="polite" hidden></div>
    </div>

    <div class="panel" id="ready" role="tabpanel" aria-labelledby="t-ready" hidden>
      <h2 class="h-md">Are you ready to sell online?</h2>
      <p class="muted">Eight quick questions. This is a self-check, not a verdict. Your answers stay in your browser.</p>
      <form class="calc" data-calc="ready" novalidate>
        {ready_html}
        <div class="btn-row"><button class="btn btn-primary" type="submit">See my result</button><button class="btn btn-ghost" type="reset">Clear</button></div>
      </form>
      <div class="result" id="ready-out" role="status" aria-live="polite" hidden></div>
    </div>

    <p class="fine-note">Figures are estimates based only on what you enter. Marketplace fees and rules change, so check your current rate card. We do not promise sales, rankings, funding or delivery times.</p>
  </div>
</section>

{cta("Want a second pair of eyes on your numbers?", "Send us what you found. We’ll tell you, honestly, where to start.")}'''
page("tools.html", "Free tools for sellers | Zipkul Brands",
     "Free margin calculator, ad profit calculator and marketplace readiness check for Indian sellers. Everything runs in your browser.",
     tools_body, f'<script>window.READY_QS = {ready_js};</script>\n', )

# ============================================================ LEGAL, 404, SITEMAP
def legal(filename, title, desc, heading, intro, sections):
    body = "\n".join(f'      <h2 class="h-sm">{h}</h2>\n' + "\n".join(f"      <p>{x}</p>" for x in ps) for h, ps in sections)
    page(filename, f"{title} | Zipkul Brands", desc, f'''<section class="page-hero navy" aria-labelledby="page-title">
  {JAALI}{SPEED_BG}
  <div class="wrap"><h1 class="h-lg title" id="page-title">{heading}</h1><p class="lead">{intro}</p></div>
</section>
<section class="section paper">
  <div class="wrap"><div class="prose">
{body}
  </div></div>
</section>''')

legal("privacy.html", "Privacy policy", "How Zipkul Brands Pvt. Ltd. collects, uses and protects the details you share with us.",
      "Privacy policy.", "Last updated 27 December 2026.",
      [("Who we are", [f"Zipkul Brands Pvt. Ltd., {ADDRESS}. You can reach us at <a href=\"mailto:{EMAIL}\">{EMAIL}</a> or {PHONE[0]}."]),
       ("What we collect", ["When you use the contact form we collect the details you type: your name, phone number, business name, email address, the service you are interested in and your message. Only your name and phone number are required.",
                            "Our website host, Netlify, may log technical data such as your IP address and browser type when you visit."]),
       ("How we use it", ["We use your details to reply to you, to talk about our services and to keep a record of the conversation. We do not sell your details."]),
       ("Who else handles it", ["Your form details are processed by Netlify, which hosts this site and receives form submissions for us. If you choose to send your details on WhatsApp, WhatsApp’s own terms and privacy policy apply to that message. The site loads fonts from Google, which means Google may receive your IP address."]),
       ("How long we keep it", ["We keep your details only as long as we need them to respond to you and to keep our business records."]),
       ("Your choices", [f"You can ask us to show, correct or delete the details you gave us by writing to <a href=\"mailto:{EMAIL}\">{EMAIL}</a>."]),
       ("Children", ["This site is for business owners. It is not meant for anyone under 18."]),
       ("Changes", ["If we change this policy we will update the date at the top of this page."])])

legal("terms.html", "Terms of use", "The terms for using the Zipkul Brands website and its information.",
      "Terms of use.", "Last updated 27 December 2026.",
      [("About this website", ["This site gives general information about the services of Zipkul Brands Pvt. Ltd. It is not a contract. Services are agreed with you separately, in writing, after a conversation."]),
       ("No guarantees", ["We do not guarantee sales, rankings, funding, grants, loans or delivery times. Results described on this site relate to past work and do not predict results for your business."]),
       ("Fees", ["Subscription prices shown are starting prices. Consultation charges apply. Final scope and fees are shared with you before you decide."]),
       ("Government schemes", [DISCLAIMER]),
       ("Names and logos", ["Platform, marketplace and brand names and logos on this site belong to their owners. They are shown only to say which platforms or brands we have worked with or help with. Zipkul is not affiliated with them unless we say so."]),
       ("Using this site", ["Please do not misuse the site or try to disrupt it. Content on this site belongs to Zipkul Brands Pvt. Ltd. unless it belongs to a third party named above."]),
       ("Law", ["These terms are governed by the laws of India."]),
       ("Contact", [f"Questions about these terms: <a href=\"mailto:{EMAIL}\">{EMAIL}</a>."])])

page("404.html", "Page not found | Zipkul Brands", "This page could not be found.", f'''<section class="page-hero navy" aria-labelledby="page-title">
  {JAALI}{SPEED_BG}
  <div class="wrap">
    <h1 class="h-lg title" id="page-title">We could not find <span class="accent">that page.</span></h1>
    <p class="lead">The link may be old or mistyped. Start from the home page, or tell us what you were looking for.</p>
    <div class="btn-row"><a class="btn btn-primary" href="index.html">Go to home</a><a class="btn btn-ghost" href="{WA}" target="_blank" rel="noopener">WhatsApp us</a></div>
  </div>
</section>''', consult=False, base=True, noindex=True)

PAGES = ["index.html", "tools.html", "services.html", "government-support.html", "about.html", "founder.html", "contact.html", "privacy.html", "terms.html"]
with open(os.path.join(OUT, "sitemap.xml"), "w", encoding="utf-8") as fh:
    fh.write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
             + "".join(f"  <url><loc>{SITE_URL}{'/' if f == 'index.html' else '/' + f}</loc></url>\n" for f in PAGES) + "</urlset>\n")
with open(os.path.join(OUT, "robots.txt"), "w", encoding="utf-8") as fh:
    fh.write(f"User-agent: *\nAllow: /\n\nSitemap: {SITE_URL}/sitemap.xml\n")

print("built", OUT)
