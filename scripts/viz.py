"""Original illustrations and infographics for the Zipkul site (no third-party artwork).
All colours come from CSS classes that point at the :root tokens in css/styles.css."""
import json, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

LOGOS = {
    "Amazon": "amazon.svg", "Amazon Now": "amazon.svg", "Amazon international marketplaces": "amazon.svg",
    "Flipkart": "flipkart.png", "Flipkart Minutes": "flipkart.png", "Meesho": "meesho.png", "Myntra": "myntra.png",
    "Nykaa": "nykaa.svg", "JioMart": "jiomart.svg", "Snapdeal": "snapdeal.svg", "Tata CLiQ": "tatacliq.png",
    "Pepperfry": "pepperfry.png", "Blinkit": "blinkit.svg", "Zepto": "zepto.svg", "Swiggy Instamart": "swiggy.png",
    "BigBasket": "bigbasket.png", "Shopify": "shopify.png", "WooCommerce": "woocommerce.png",
    "Walmart": "walmart.png", "eBay": "ebay.svg", "Etsy": "etsy.svg",
}

def plate(name, cls=""):
    """A white rounded plate holding a platform logo (or its name in type when no logo file exists)."""
    f = LOGOS.get(name)
    inner = (f'<img src="assets/platforms/{f}" alt="{name}" loading="lazy" decoding="async">' if f
             else f'<span class="plate-text">{name}</span>')
    return f'<span class="plate {cls}">{inner}</span>'

def svg(vb, body, label, cls="viz-svg"):
    return (f'<svg class="{cls}" viewBox="{vb}" role="img" aria-label="{label}" '
            f'xmlns="http://www.w3.org/2000/svg">{body}</svg>')

# ---------------------------------------------------------------- hero catalogue panel (home)
def hero_catalogue():
    cons = ["Marketplace set-up", "Listings and SEO", "Creatives", "Advertising", "Account management"]
    gov = ["Funding", "Grants", "Exports", "Paperwork"]
    chips = lambda xs, c: "".join(f'<li class="{c}">{x}</li>' for x in xs)
    logos = "".join(plate(n) for n in ["Amazon", "Flipkart", "Myntra", "Blinkit", "Zepto", "Shopify"])
    return f'''<figure class="hero-cat" aria-label="What Zipkul does for your brand">
  <div class="hc-rail" aria-hidden="true"><span></span></div>
  <div class="hc-band hc-consult">
    <h2>Grow with consultancy</h2>
    <ul class="chips">{chips(cons, "chip")}</ul>
  </div>
  <div class="hc-band hc-gov">
    <h2>Grow with government support</h2>
    <ul class="chips">{chips(gov, "chip chip-line")}</ul>
  </div>
  <div class="hc-band hc-sell">
    <h2>Sell across India and beyond</h2>
    <div class="plates">{logos}</div>
  </div>
</figure>'''

# ---------------------------------------------------------------- 01 onboarding
def viz_onboarding():
    steps = ["Pick the platforms", "Open seller accounts", "Set up your store", "Ready to list"]
    li = "".join(f'<li><span class="n">{i}</span><span>{s}</span></li>' for i, s in enumerate(steps, 1))
    logos = "".join(plate(n) for n in ["Amazon", "Flipkart", "Myntra", "Meesho", "Nykaa", "JioMart"])
    return f'<div class="viz viz-onb"><div class="plates">{logos}</div><ol class="track">{li}</ol></div>'

# ---------------------------------------------------------------- 02 sourcing
def viz_sourcing():
    ico = {
        "search": '<circle cx="11" cy="11" r="6.5"/><path d="M20 20l-4.2-4.2"/>',
        "scale": '<path d="M12 4v16M5 20h14M5 8h14M5 8l-2.5 6a3 3 0 0 0 5 0zM19 8l-2.5 6a3 3 0 0 0 5 0z"/>',
        "box": '<path d="M3.5 7.5L12 3l8.5 4.5v9L12 21l-8.5-4.5zM3.5 7.5L12 12l8.5-4.5M12 12v9"/>',
        "ok": '<path d="M5 12.5l4.5 4.5L19 7.5"/>',
    }
    items = [("search", "Find products buyers look for"), ("scale", "Compare dependable suppliers"),
             ("box", "Place the order"), ("ok", "Stock ready to sell")]
    li = "".join(f'<li><span class="ico"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" '
                 f'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{ico[k]}</svg></span><span>{t}</span></li>'
                 for k, t in items)
    return f'<div class="viz viz-flow"><ol>{li}</ol></div>'

# ---------------------------------------------------------------- 03 listings and SEO
def viz_listing():
    return '''<div class="viz viz-listing" role="img" aria-label="A listing with a clear title, bullet points, description and search keywords">
  <div class="vl-search"><span>Search: </span><b>keywords buyers type</b></div>
  <div class="vl-card">
    <svg class="vl-pic" viewBox="0 0 120 120" aria-hidden="true"><rect width="120" height="120" rx="14" class="s-mist"/><rect x="40" y="26" width="40" height="68" rx="10" class="s-navy"/><rect x="40" y="52" width="40" height="14" class="s-orange"/><rect x="50" y="14" width="20" height="14" rx="4" class="s-slate"/></svg>
    <div class="vl-text">
      <p class="vl-title"><span class="tag">Title</span> Product name, main benefit, size</p>
      <ul>
        <li><span class="tag">Bullets</span><i></i><i class="short"></i></li>
        <li><span class="tag">Description</span><i></i><i></i><i class="short"></i></li>
        <li><span class="tag tag-hot">Keywords</span><em>keyword</em><em>keyword</em><em>keyword</em></li>
      </ul>
    </div>
  </div>
</div>'''

# ---------------------------------------------------------------- 04 creatives
def viz_creatives():
    prod = '<rect x="62" y="26" width="36" height="62" rx="9" class="s-navy"/><rect x="62" y="50" width="36" height="12" class="s-orange"/><rect x="71" y="16" width="18" height="12" rx="4" class="s-slate"/>'
    tiles = [
        ("Main image", f'<rect width="160" height="110" class="s-white"/>{prod}<ellipse cx="80" cy="96" rx="30" ry="5" class="s-mist"/>'),
        ("Lifestyle", f'<rect width="160" height="110" class="s-mist"/><circle cx="130" cy="26" r="14" class="s-orange"/><path d="M0 92c30-18 70-18 160 0v18H0z" class="s-slate"/>{prod}'),
        ("Feature callouts", f'<rect width="160" height="110" class="s-white"/>{prod}<path d="M98 40h34M98 58h34M62 72H30" class="k-orange"/><circle cx="132" cy="40" r="3" class="s-orange"/><circle cx="132" cy="58" r="3" class="s-orange"/><circle cx="30" cy="72" r="3" class="s-orange"/>'),
        ("Comparison", '<rect width="160" height="110" class="s-white"/><path d="M80 14v82" class="k-mist"/><path d="M24 34l6 6 10-12M24 58l6 6 10-12M24 82l6 6 10-12" class="k-orange"/><path d="M104 32l12 12M116 32l-12 12M104 56l12 12M116 56l-12 12M104 80l12 12M116 80l-12 12" class="k-slate"/>'),
        ("Brand story banner", f'<rect width="160" height="110" class="s-navy"/><rect x="14" y="30" width="62" height="8" rx="4" class="s-white"/><rect x="14" y="48" width="46" height="6" rx="3" class="s-mist"/><rect x="14" y="62" width="54" height="6" rx="3" class="s-mist"/><g transform="translate(60 8) scale(.9)">{prod}</g>'),
    ]
    out = "".join(f'<li><svg viewBox="0 0 160 110" aria-hidden="true">{b}</svg><span>{n}</span></li>' for n, b in tiles)
    return f'<div class="viz viz-creatives"><ul>{out}</ul><p class="price-tag">From <b>₹3,999</b> per SKU</p></div>'

# ---------------------------------------------------------------- 05 advertising
def viz_ads():
    cards = "".join(f'<li>{plate(n)}<span>{n} ads</span></li>' for n in ["Amazon", "Flipkart", "Nykaa", "Blinkit"])
    flow = "".join(f'<li><span class="n">{i}</span>{t}</li>' for i, t in
                   enumerate(["Set the goal and the budget", "Build the campaigns", "Watch results daily", "Review and adjust"], 1))
    return (f'<div class="viz viz-ads"><ul class="ad-cards">{cards}</ul>'
            f'<p class="viz-note">and more marketplaces</p><ol class="track">{flow}</ol></div>')

# ---------------------------------------------------------------- 06 social + performance
def viz_social():
    body = ('<path d="M20 20h400l-60 80H80z" class="s-mist"/><path d="M80 108h280l-50 80H130z" class="s-navy"/>'
            '<path d="M130 196h180l-36 80H166z" class="s-orange"/>'
            '<text x="220" y="66" class="t-navy t-md" text-anchor="middle">People see your brand</text>'
            '<text x="220" y="154" class="t-white t-md" text-anchor="middle">They visit your store</text>'
            '<text x="220" y="243" class="t-white t-md" text-anchor="middle">They buy</text>')
    return f'<div class="viz viz-social">{svg("0 0 440 290", body, "A funnel from people seeing your brand, to visiting your store, to buying")}</div>'

# ---------------------------------------------------------------- 07 management tree
def viz_tree():
    groups = [
        ("Marketplaces", ["Amazon", "Flipkart", "Myntra", "Meesho", "AJIO", "Nykaa", "JioMart", "Snapdeal", "Tata CLiQ", "FirstCry", "Pepperfry"]),
        ("Quick commerce", ["Blinkit", "Zepto", "Swiggy Instamart", "BigBasket", "Flipkart Minutes", "Amazon Now"]),
        ("Your own website", ["Shopify", "WooCommerce"]),
        ("Global", ["Walmart", "eBay", "Etsy"]),
    ]
    br = ""
    for name, items in groups:
        leaves = "".join(f'<li>{plate(n, "plate-sm")}</li>' for n in items)
        br += f'<li class="branch"><span class="b-label">{name}</span><ul class="leaves">{leaves}</ul></li>'
    return ('<div class="viz viz-tree"><div class="t-root"><img src="assets/apple-touch-icon.png" alt="" width="56" height="56">'
            '<span>Your brand</span></div><ul class="branches">' + br + '</ul></div>')

# ---------------------------------------------------------------- 08 VPOB / APOB: person writing a document
def viz_vpob():
    body = '''
<rect width="560" height="380" rx="26" class="s-paper2"/>
<path d="M40 70h70M40 86h46" class="k-orange k-thick"/>
<rect x="60" y="296" width="440" height="14" rx="7" class="s-navy"/>
<rect x="96" y="310" width="12" height="58" rx="5" class="s-navy"/><rect x="452" y="310" width="12" height="58" rx="5" class="s-navy"/>
<g transform="rotate(-4 380 250)">
  <rect x="300" y="206" width="170" height="92" rx="8" class="s-mist"/>
  <rect x="290" y="196" width="170" height="92" rx="8" class="s-white"/>
  <rect x="304" y="210" width="44" height="20" rx="6" class="s-orange"/>
  <text x="326" y="225" class="t-white t-sm" text-anchor="middle">GST</text>
  <rect x="358" y="214" width="84" height="7" rx="3.5" class="s-mist"/>
  <rect x="304" y="242" width="138" height="6" rx="3" class="s-mist"/>
  <rect x="304" y="256" width="120" height="6" rx="3" class="s-mist"/>
  <rect x="304" y="270" width="92" height="6" rx="3" class="s-mist"/>
  <path d="M410 276l10 9 20-24" class="k-orange k-thick" fill="none"/>
</g>
<rect x="132" y="170" width="96" height="124" rx="34" class="s-navy"/>
<rect x="118" y="214" width="60" height="84" rx="18" class="s-slate" opacity=".5"/>
<circle cx="184" cy="120" r="34" class="s-skin"/>
<path d="M150 118c0-30 22-44 46-40 18 3 30 18 26 34-10-14-30-20-52-16-8 2-14 10-20 22z" class="s-navy"/>
<path d="M205 196c34 6 56 24 86 58" class="k-navy k-arm" fill="none"/>
<circle cx="294" cy="258" r="12" class="s-skin"/>
<path d="M296 256l30-22" class="k-orange k-pen" fill="none"/>
<g class="chip-float">
  <rect x="380" y="70" width="86" height="34" rx="17" class="s-navy"/><text x="423" y="92" class="t-white t-md" text-anchor="middle">VPOB</text>
  <rect x="408" y="116" width="86" height="34" rx="17" class="s-orange"/><text x="451" y="138" class="t-white t-md" text-anchor="middle">APOB</text>
</g>
<g transform="translate(470 262)"><rect x="-18" y="-4" width="36" height="34" rx="6" class="s-orange" opacity="0"/></g>
'''
    return f'<div class="viz viz-ill">{svg("0 0 560 380", body, "A person writing on a GST document at a desk, with VPOB and APOB tags")}</div>'

# ---------------------------------------------------------------- 09 world map, Amazon in the middle
def viz_world():
    pins = json.load(open(os.path.join(ROOT, "assets/world-pins.json")))
    names = {"northAmerica": "North America", "southAmerica": "South America", "europe": "Europe",
             "middleEast": "Middle East", "eastAsia": "East Asia", "australia": "Australia", "india": "India"}
    cx, cy = 47.0, 50.0
    arcs, dots = "", ""
    ix, iy = pins["india"]
    for k, label in names.items():
        x, y = pins[k]
        if k != "india":
            mx, my = (ix + x) / 2, min(iy, y) - 14
            arcs += f'<path d="M{ix} {iy / 2:.2f} Q{mx:.2f} {my / 2:.2f} {x} {y / 2:.2f}" class="arc"/>'
        dots += f'<span class="pin{" pin-home" if k == "india" else ""}{" pin-up" if k in ("middleEast", "europe") else ""}" style="left:{x}%;top:{y}%"><i></i><b>{label}</b></span>'
    chips = "".join(plate(n, "plate-sm") for n in ["Amazon international marketplaces", "Walmart", "eBay", "Etsy"])
    return (f'<div class="viz viz-world"><div class="map"><img src="assets/world-dots.svg" alt="" loading="lazy" width="1000" height="500">'
            f'<svg class="arcs" viewBox="0 0 100 50" preserveAspectRatio="none" aria-hidden="true">{arcs}</svg>{dots}'
            f'<span class="map-center">{plate("Amazon", "plate-lg")}</span></div>'
            f'<div class="plates plates-center">{chips}</div></div>')

# ---------------------------------------------------------------- 10 trademark
def viz_trademark():
    body = '''
<rect width="460" height="320" rx="26" class="s-paper2"/>
<rect x="150" y="40" width="270" height="236" rx="16" class="s-white"/>
<rect x="174" y="66" width="120" height="10" rx="5" class="s-navy"/>
<rect x="174" y="88" width="190" height="6" rx="3" class="s-mist"/>
<g class="t-sm">
  <path d="M178 132l7 7 13-15" class="k-orange k-thick" fill="none"/><text x="212" y="136" class="t-navy t-sm">Brand name</text>
  <path d="M178 170l7 7 13-15" class="k-orange k-thick" fill="none"/><text x="212" y="174" class="t-navy t-sm">Logo</text>
  <path d="M178 208l7 7 13-15" class="k-orange k-thick" fill="none"/><text x="212" y="212" class="t-navy t-sm">Registrations in order</text>
</g>
<path d="M90 70l56 18v62c0 38-22 66-56 82-34-16-56-44-56-82V88z" class="s-navy"/>
<text x="90" y="156" class="t-white t-xl" text-anchor="middle">TM</text>
'''
    return f'<div class="viz viz-ill viz-ill-sm">{svg("0 0 460 320", body, "A shield marked TM beside a checklist: brand name, logo, registrations in order")}</div>'

# ---------------------------------------------------------------- 11 funding: connecting MSMEs with routes
def viz_funding(compact=False):
    left = ["Small business", "Growing brand", "Ready to scale"]
    right = ["Government schemes", "Grants", "Loans", "Investment rounds"]
    body = '<rect width="660" height="400" rx="26" class="s-paper2"/>'
    body += '<text x="40" y="44" class="t-slate t-sm">Your size and growth</text><text x="620" y="44" class="t-slate t-sm" text-anchor="end">Where funding can come from</text>'
    lys = [90, 168, 246]
    for t, y in zip(left, lys):
        body += f'<rect x="28" y="{y}" width="168" height="52" rx="14" class="s-white"/><text x="112" y="{y + 32}" class="t-navy t-md" text-anchor="middle">{t}</text>'
        body += f'<path d="M196 {y + 26} C 250 {y + 26}, 250 200, 292 200" class="flow"/>'
    rys = [70, 140, 210, 280]
    for t, y in zip(right, rys):
        body += f'<rect x="466" y="{y}" width="168" height="50" rx="14" class="s-navy"/><text x="550" y="{y + 30}" class="t-white t-sm" text-anchor="middle">{t}</text>'
        body += f'<path d="M368 200 C 420 200, 420 {y + 25}, 466 {y + 25}" class="flow"/>'
    body += '<circle cx="330" cy="200" r="52" class="s-orange"/><image href="assets/apple-touch-icon.png" x="302" y="172" width="56" height="56"/>'
    body += '<text x="330" y="282" class="t-navy t-md" text-anchor="middle">Consultants match</text><text x="330" y="302" class="t-navy t-md" text-anchor="middle">the right route</text>'
    # papers
    body += '<g transform="translate(46 330)"><rect width="34" height="42" rx="5" class="s-white"/><path d="M8 12h18M8 20h18M8 28h12" class="k-mist k-thin"/></g>'
    body += '<g transform="translate(88 338)"><rect width="34" height="42" rx="5" class="s-white"/><path d="M8 12h18M8 20h18M8 28h12" class="k-orange k-thin"/></g>'
    body += '<text x="136" y="362" class="t-slate t-sm">Papers prepared with you</text>'
    return f'<div class="viz viz-ill">{svg("0 0 660 400", body, "Businesses of different sizes are guided by Zipkul consultants towards government schemes, grants, loans or investment rounds", "viz-svg viz-funding")}</div>'
