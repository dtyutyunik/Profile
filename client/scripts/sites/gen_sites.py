"""Generate the /sites/ concept portfolio page. Usage: gen_sites.py OUT_HTML [--anon]"""
import sys, html

ANON = "--anon" in sys.argv
OUT = sys.argv[1]

import json, os
_json = os.path.join(os.path.dirname(os.path.abspath(__file__)), "sites.json")
SITES_DEFAULT = [
  ("imperial-meat-market", "Imperial Meat Market", "Butcher shop", "Brighton Beach",
   "Interactive beef cut chart: tap a section to see the cut, its Russian name and a call button.", "Butcher shop"),
  ("wireless-deal-phone-repair", "Wireless Deal Phone Repair", "Phone repair", "Sheepshead Bay",
   "A phone comes apart on the repair bench as you scroll, one problem per step.", "Phone repair shop"),
  ("jr-island-meat-market", "JR Island Meat Market", "Butcher and grocery", "Coney Island",
   "Opens on a steel roll-up gate with a live open or closed plate, then rolls up to the counter.", "Butcher and grocery"),
  ("lolita-flowers", "Lolita Flowers", "Florist", "Brighton Beach",
   "Build-a-bouquet: tap flowers and they fly into a kraft-paper wrap, ready to read out on the phone.", "Florist"),
  ("berikoni-georgian-bakery", "Berikoni Georgian Bakery", "Bakery", "Brighton Beach",
   "Photos framed in a brick oven arch, plus a scroll scene of how a khachapuri comes together.", "Georgian bakery"),
  ("terra-plumbing-supply", "Terra Plumbing and Electrical Supply", "Trade supply", "Sheepshead Bay",
   "A copper pipe run built in three.js that you can take apart and send water through.", "Plumbing and electrical supply"),
  ("shaikhs-place", "Shaikh's Place", "Donut shop", "Avenue U",
   "Fill a box of a dozen from a donut case, with an order summary to read out when you call.", "24-hour donut shop"),
  ("barbers-shoppe", "Barbers Shoppe", "Barber supply", "Sheepshead Bay",
   "A pegboard tool wall: tap a tool and it lifts off its hook into an ask-if-it's-in-stock card.", "Barber supply shop"),
  ("zenisha-nails-spa", "Zenisha Nails Spa", "Nail salon", "Sheepshead Bay",
   "Try a shade: the nails in a real photo repaint in the color and finish you pick.", "Nail salon"),
  ("royal-seafood", "Royal Seafood", "Fish market", "Brighton Beach",
   "A seafood counter on crushed ice where each item lifts and shows a chalk tag.", "Fish market"),
  ("sheepshead-bay-wireless", "Sheepshead Bay Wireless", "Phone repair", "Sheepshead Bay",
   "A 3D phone that opens toward the screen, battery or port, plus a before and after slider.", "Phone and tablet repair"),
  ("vladimirs-hair-salon", "Vladimir's Hair Salon", "Hair salon", "Brighton Beach",
   "A before and after hair slider in an arched frame, with an English and Russian switch.", "Hair salon"),
  ("nuki-salon-spa", "Nuki Salon & Spa", "Salon and spa", "Sheepshead Bay",
   "Choose your moment: the full-screen photo cross-fades to the treatment you pick.", "Salon and spa"),
  ("magic-corsets-lingerie", "Magic Corsets & Lingerie", "Lingerie boutique", "Brighton Beach",
   "A fan of fabric swatches that changes the whole page backdrop.", "Lingerie boutique"),
  ("marina-clothing", "Marina Clothing", "Evening wear", "Sheepshead Bay",
   "A clothing rack you can slide through, dress by dress.", "Evening wear boutique"),
]

SITES = ([tuple(d[k] for k in ("slug","name","kind","area","signature","generic")) for d in json.load(open(_json))]
         if os.path.exists(_json) else SITES_DEFAULT)

def esc(s): return html.escape(s, quote=True)

cards = []
for slug, name, kind, area, signature, generic in SITES:
    title = f"{generic} in {area}" if ANON else name
    could = f"a {generic.lower()} in {area}" if ANON else name
    alt = (f"Homepage of a website design for a {generic.lower()} in {area}, Brooklyn" if ANON
           else f"Homepage of the website design for {name}")
    link = "" if ANON else (
        f'<a class="card-link" href="https://dtyutyunik.github.io/preview-{slug}/" target="_blank" rel="noreferrer noopener">'
        f'View site<span class="sr-only"> for {esc(name)} (opens in a new tab)</span> <span aria-hidden="true">↗</span></a>')
    meta = f"{esc(kind)} · {esc(area)}"
    cards.append(f"""      <li class="card">
        <figure class="shot"><img src="/sites/img/{slug}.webp" alt="{esc(alt)}" width="1120" height="699" loading="lazy" decoding="async" /></figure>
        <div class="card-body">
          <p class="card-meta">{meta}</p>
          <h3>{esc(title)}</h3>
          <p class="card-could">What a site for {esc(could)} could look like.</p>
          <p class="card-sig">{esc(signature)}</p>
          {link}
        </div>
      </li>""")

count = len(SITES)
intro_names = ("Each one is designed around a real shop in my part of Brooklyn"
               if not ANON else "Each one is designed around a real shop in my part of Brooklyn, shown here without its name")

page = f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover" />
  <title>Website design for Brooklyn small businesses — Dmitriy Tyutyunik</title>
  <meta name="description" content="One-page websites designed and built by Dmitriy Tyutyunik around Brooklyn small businesses: butchers, florists, salons, repair shops and more." />
  <meta name="robots" content="noindex, follow" />
  <meta name="theme-color" content="#20332b" />
  <link rel="canonical" href="https://dmitriy-tyutyunik.com/sites/" />
  <meta property="og:type" content="website" />
  <meta property="og:title" content="Local businesses, brought online" />
  <meta property="og:description" content="What a modern one-page site could look like for Brooklyn shops: butchers, florists, salons, repair counters and more. Designed and built by Dmitriy Tyutyunik." />
  <meta property="og:url" content="https://dmitriy-tyutyunik.com/sites/" />
  <meta property="og:image" content="https://dmitriy-tyutyunik.com/sites/img/{SITES[0][0]}.webp" />
  <meta name="twitter:card" content="summary_large_image" />
  <link rel="icon" type="image/svg+xml" href="/favicon.svg" />
  <link rel="stylesheet" href="/sites/site.css" />
</head>
<body>
  <a class="skip" href="#main">Skip to content</a>
  <header class="topbar">
    <a class="brand" href="/" aria-label="Back to Dmitriy Tyutyunik's island portfolio">
      <span class="brand-mark">dt.</span>
      <span class="brand-name">Dmitriy Tyutyunik<small>WEBSITE STUDIO</small></span>
    </a>
    <nav class="topnav" aria-label="Page sections">
      <a href="#work">Work</a>
      <a href="#approach">Approach</a>
      <a href="mailto:dmitriy.tyutyunik@gmail.com?subject=A%20website%20for%20my%20business">Contact</a>
    </nav>
  </header>

  <main id="main">
    <section class="hero" aria-labelledby="hero-title">
      <div class="wrap">
        <p class="eyebrow">Website design · Brooklyn small businesses</p>
        <h1 id="hero-title">Local businesses, <em>brought online.</em></h1>
        <p class="lede">{count} neighborhood shops in Brooklyn{" (names left out)" if ANON else ""}, and what a modern one-page site for each could look like. Each one uses the shop's real hours, address and reviews, with one interactive piece that fits the business.</p>
        <div class="hero-actions">
          <a class="btn btn-dark" href="#work">See the work <span aria-hidden="true">↓</span></a>
          <a class="btn btn-ghost" href="mailto:dmitriy.tyutyunik@gmail.com?subject=A%20website%20for%20my%20business">Want one for your business? <span aria-hidden="true">↗</span></a>
        </div>
      </div>
    </section>

    <section id="work" class="work" aria-labelledby="work-title">
      <div class="wrap">
        <div class="section-head">
          <p class="section-kicker">Recent work</p>
          <h2 id="work-title">Butchers, florists, salons and repair counters.</h2>
          <p>Brighton Beach, Sheepshead Bay, Coney Island and Avenue U.{"" if ANON else " Every card opens the live site."}</p>
        </div>
        <ul class="grid" role="list">
{chr(10).join(cards)}
        </ul>
      </div>
    </section>

    <section id="approach" class="approach" aria-labelledby="approach-title">
      <div class="wrap approach-grid">
        <div>
          <p class="section-kicker">How they're made</p>
          <h2 id="approach-title">Real facts, one signature idea, built for the phone.</h2>
        </div>
        <ul class="points" role="list">
          <li><b>Only public facts.</b> Name, address, hours, phone and rating come from the shop's own listings. Nothing is invented, and prices are never guessed.</li>
          <li><b>One signature piece.</b> Each site has one interaction that fits the business, like a cut chart for a butcher or a bouquet builder for a florist.</li>
          <li><b>Call and directions first.</b> The buttons a customer needs are in the first screen, with a sticky call bar on phones and live open or closed status.</li>
          <li><b>Labeled placeholders.</b> Photos are stock and marked as placeholders until the owner swaps in their own. English and Russian switch where the neighborhood calls for it.</li>
        </ul>
      </div>
    </section>

    <section class="cta" aria-labelledby="cta-title">
      <div class="wrap">
        <h2 id="cta-title">Own a small business? Let's build yours.</h2>
        <p>I build fast, mobile-first sites with no monthly builder fees.</p>
        <a class="btn btn-gold" href="mailto:dmitriy.tyutyunik@gmail.com?subject=A%20website%20for%20my%20business">Email Dmitriy <span aria-hidden="true">↗</span></a>
      </div>
    </section>
  </main>

  <footer class="foot">
    <div class="wrap">
      <p class="fineprint">Independent designs, not affiliated with or endorsed by the businesses shown.{"" if ANON else " Business names and listing details belong to their owners."} If you own one of these businesses and want your page removed, <a href="mailto:dmitriy.tyutyunik@gmail.com?subject=Website%20design%20removal">email me</a>.</p>
      <p><a href="/">← Back to the island</a></p>
    </div>
  </footer>
</body>
</html>
"""
open(OUT, "w").write(page)
print("wrote", OUT, "anon" if ANON else "named", count)
