"""Generate the /sites/ page (Local businesses, brought online).

Usage, from client/:  python3 scripts/sites/gen_sites.py public/sites/index.html [--anon]

Reads scripts/sites/sites.json. Each row: slug, name, kind, area, signature,
generic, accent (brand colour of the site), category (food, beauty, repair, shops).
Screenshots: public/sites/img/<slug>.webp (1120x699). Full-page captures for the
"top to bottom" showcase: public/sites/img/full/<slug>.webp (first two found are used).
"""
import html, json, os, sys

ANON = "--anon" in sys.argv
OUT = sys.argv[1]
HERE = os.path.dirname(os.path.abspath(__file__))
SITES = json.load(open(os.path.join(HERE, "sites.json")))
FULL_DIR = os.path.join(HERE, "..", "..", "public", "sites", "img", "full")
SHOWCASE = [s for s in SITES if os.path.exists(os.path.join(FULL_DIR, s["slug"] + ".webp"))][:2]
DECK_SLUGS = ["lolita-flowers", "imperial-meat-market", "wireless-deal-phone-repair"]
HERO_DECK = [next(s for s in SITES if s["slug"] == k) for k in DECK_SLUGS if any(s["slug"] == k for s in SITES)]
CATEGORIES = [("all", "All"), ("food", "Food and markets"), ("beauty", "Beauty"),
              ("repair", "Repair and supply"), ("shops", "Shops")]
TRADES = ["Butchers", "Florists", "Nail salons", "Phone repair", "Bakeries", "Fish markets",
          "Barbers", "Plumbing supply", "Lingerie", "Evening wear", "Hair salons", "Donut shops"]
MAIL = "mailto:dmitriy.tyutyunik@gmail.com?subject=A%20website%20for%20my%20business"


def esc(s): return html.escape(str(s), quote=True)
def title_of(s): return f"{s['generic']} in {s['area']}" if ANON else s["name"]
def url_of(s): return f"https://dtyutyunik.github.io/preview-{s['slug']}/"


def window(inner, label, cls=""):
    return (f'<div class="win {cls}"><div class="win-bar" aria-hidden="true"><i></i><i></i><i></i>'
            f'<span class="win-url">{esc(label)}</span></div><div class="win-view">{inner}</div></div>')


def card(s, i):
    t = title_of(s)
    could = f"a {s['generic'].lower()} in {s['area']}" if ANON else s["name"]
    img = (f'<img src="/sites/img/{s["slug"]}.webp" alt="Homepage of the website design for {esc(t)}" '
           f'width="1120" height="699" loading="lazy" decoding="async" />')
    if ANON:
        open_tag = f'<button type="button" class="card-hit" data-peek="{esc(s["slug"])}" data-title="{esc(t)}">'
        close_tag = "</button>"
    else:
        open_tag = (f'<a class="card-hit" href="{url_of(s)}" target="_blank" rel="noopener" '
                    f'data-peek="{esc(s["slug"])}" data-title="{esc(t)}" data-url="{url_of(s)}">')
        close_tag = "</a>"
    cta = "Take a closer look" if ANON else "Peek inside"
    return f"""      <li class="card reveal" data-cat="{s['category']}" style="--accent:{s['accent']};--i:{i % 3}">
        {open_tag}
          {window(img + '<span class="glare" aria-hidden="true"></span>', t)}
          <span class="card-body">
            <span class="card-meta">{esc(s['kind'])} · {esc(s['area'])}</span>
            <span class="card-title">{esc(t)}</span>
            <span class="card-could">What a site for {esc(could)} could look like.</span>
            <span class="card-sig">{esc(s['signature'])}</span>
            <span class="card-cta">{cta} <span aria-hidden="true">→</span></span>
          </span>
        {close_tag}
      </li>"""


cards = "\n".join(card(s, i) for i, s in enumerate(SITES))
deck_items = []
for n, s in enumerate(HERO_DECK):
    load = 'fetchpriority="high"' if n == 0 else 'loading="lazy"'
    deck_items.append(f'<div class="deck-item d{n}">' + window(
        f'<img src="/sites/img/{s["slug"]}.webp" alt="" width="1120" height="699" {load} />', title_of(s)) + "</div>")
deck = "\n".join(deck_items)
show_items = []
for s in SHOWCASE:
    img = (f'<img class="scroller" src="/sites/img/full/{s["slug"]}.webp" alt="The full homepage of the website '
           f'design for {esc(title_of(s))}, top to bottom" loading="lazy" decoding="async" />')
    show_items.append(f"""        <figure class="tall reveal" style="--accent:{s['accent']}">
          {window(img, title_of(s), "win-tall")}
          <figcaption><b>{esc(title_of(s))}</b> {esc(s['signature'])}</figcaption>
        </figure>""")
showcase = "\n".join(show_items)
chips = "".join(
    f'<button type="button" class="chip" data-filter="{k}" aria-pressed="{"true" if k == "all" else "false"}">{esc(v)}'
    f'<span class="n">{len(SITES) if k == "all" else sum(1 for s in SITES if s["category"] == k)}</span></button>'
    for k, v in CATEGORIES)
ticker = "".join(f'<span>{esc(t)}</span><i aria-hidden="true">✦</i>' for t in TRADES)
areas = sorted({s["area"] for s in SITES})
peek_hint = "Tap a card for a closer look." if ANON else "Tap any card to peek inside the live site."

page = f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1" />
  <title>Local businesses, brought online — Dmitriy Tyutyunik</title>
  <meta name="description" content="What a modern one-page site could look like for Brooklyn shops: butchers, florists, salons, repair counters and more. Designed and built by Dmitriy Tyutyunik." />
  <meta name="robots" content="noindex, follow" />
  <meta name="theme-color" content="#12201b" />
  <link rel="canonical" href="https://dmitriy-tyutyunik.com/sites/" />
  <meta property="og:type" content="website" />
  <meta property="og:title" content="Local businesses, brought online" />
  <meta property="og:description" content="What a modern one-page site could look like for Brooklyn shops: butchers, florists, salons, repair counters and more. Designed and built by Dmitriy Tyutyunik." />
  <meta property="og:url" content="https://dmitriy-tyutyunik.com/sites/" />
  <meta property="og:image" content="https://dmitriy-tyutyunik.com/sites/img/{SITES[0]['slug']}.webp" />
  <meta name="twitter:card" content="summary_large_image" />
  <link rel="icon" type="image/svg+xml" href="/favicon.svg" />
  <link rel="preconnect" href="https://fonts.googleapis.com" />
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
  <link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Fraunces:ital,opsz,wght@0,9..144,600;0,9..144,800;1,9..144,600&amp;family=Inter:wght@400;600;750&amp;display=swap" />
  <link rel="stylesheet" href="/sites/site.css" />
  <script>document.documentElement.classList.add("js")</script>
</head>
<body{' class="anon"' if ANON else ''}>
  <a class="skip" href="#main">Skip to content</a>
  <header class="topbar">
    <a class="brand" href="/" aria-label="Back to Dmitriy Tyutyunik's island portfolio">
      <span class="brand-mark">dt.</span>
      <span class="brand-name">Dmitriy Tyutyunik<small>WEBSITE STUDIO</small></span>
    </a>
    <nav class="topnav" aria-label="Page sections">
      <a href="#work">Work</a>
      <a href="#approach">Approach</a>
      <a class="nav-cta" href="{MAIL}">Get a site</a>
    </nav>
  </header>

  <main id="main">
    <section class="hero" aria-labelledby="hero-title">
      <div class="hero-glow" aria-hidden="true"></div>
      <div class="wrap hero-grid">
        <div class="hero-copy">
          <p class="eyebrow">Website design · Brooklyn small businesses</p>
          <h1 id="hero-title">Local businesses, <em>brought online.</em></h1>
          <p class="lede">{len(SITES)} neighborhood shops in Brooklyn{' (names left out)' if ANON else ''}, and what a modern one-page site for each could look like. Real hours, real reviews, one interactive idea that fits the business.</p>
          <div class="hero-actions">
            <a class="btn btn-gold" href="#work">See the sites <span aria-hidden="true">↓</span></a>
            <a class="btn btn-line" href="{MAIL}">Want one for your business? <span aria-hidden="true">↗</span></a>
          </div>
          <ul class="stats" role="list">
            <li><b data-count="{len(SITES)}">{len(SITES)}</b><span>sites designed and built</span></li>
            <li><b data-count="{len(areas)}">{len(areas)}</b><span>Brooklyn neighborhoods</span></li>
            <li><b data-count="{len(SITES)}">{len(SITES)}</b><span>signature interactions</span></li>
          </ul>
        </div>
        <div class="deck" aria-hidden="true">
{deck}
        </div>
      </div>
    </section>

    <div class="ticker" aria-hidden="true"><div class="ticker-track">{ticker}{ticker}</div></div>

    <section class="showcase" aria-labelledby="show-title">
      <div class="wrap show-grid">
        <div class="show-copy reveal">
          <p class="section-kicker">Top to bottom</p>
          <h2 id="show-title">Every page is a whole shop, not a template.</h2>
          <p>Call and directions in the first screen. A signature piece that fits the trade. Hours that say open or closed right now. A map, the reviews, and a footer that answers the last question. Watch two of them scroll by.</p>
          <a class="btn btn-dark" href="#work">Browse all {len(SITES)} <span aria-hidden="true">↓</span></a>
        </div>
{showcase}
      </div>
    </section>

    <section id="work" class="work" aria-labelledby="work-title">
      <div class="wrap">
        <div class="work-head">
          <div class="reveal">
            <p class="section-kicker">Recent work</p>
            <h2 id="work-title">Butchers, florists, salons and repair counters.</h2>
            <p class="sub">{', '.join(areas[:-1])} and {areas[-1]}. {peek_hint}</p>
          </div>
          <div class="chips reveal" role="group" aria-label="Filter by type of business">{chips}</div>
        </div>
        <ul class="grid" role="list">
{cards}
        </ul>
      </div>
    </section>

    <section id="approach" class="approach" aria-labelledby="approach-title">
      <div class="wrap approach-grid">
        <div class="reveal">
          <p class="section-kicker">How they're made</p>
          <h2 id="approach-title">Real facts, one signature idea, built for the phone.</h2>
        </div>
        <ol class="points" role="list">
          <li class="reveal"><b>Only public facts</b><span>Name, address, hours, phone and rating come from the shop's own listings. Nothing is invented, and prices are never guessed.</span></li>
          <li class="reveal"><b>One signature piece</b><span>Each site has one interaction that fits the business, like a cut chart for a butcher or a bouquet builder for a florist.</span></li>
          <li class="reveal"><b>Call and directions first</b><span>The buttons a customer needs sit in the first screen, with a sticky call bar on phones and live open or closed status.</span></li>
          <li class="reveal"><b>Fast, light, yours</b><span>Plain, quick pages with no builder subscription. Photos are marked placeholders until the owner swaps in their own.</span></li>
        </ol>
      </div>
    </section>

    <section class="cta" aria-labelledby="cta-title">
      <div class="wrap reveal">
        <h2 id="cta-title">Own a small business? Let's build yours.</h2>
        <p>Fast, mobile-first sites with no monthly builder fees.</p>
        <a class="btn btn-dark btn-big" href="{MAIL}">Email Dmitriy <span aria-hidden="true">↗</span></a>
      </div>
    </section>
  </main>

  <footer class="foot">
    <div class="wrap">
      <p class="fineprint">Independent designs, not affiliated with or endorsed by the businesses shown.{'' if ANON else ' Business names and listing details belong to their owners.'} If you own one of these businesses and want your page removed, <a href="mailto:dmitriy.tyutyunik@gmail.com?subject=Website%20design%20removal">email me</a>.</p>
      <p><a href="/">← Back to the island</a></p>
    </div>
  </footer>

  <dialog class="peek" aria-labelledby="peek-title">
    <div class="peek-bar">
      <span class="peek-dots" aria-hidden="true"><i></i><i></i><i></i></span>
      <h2 id="peek-title">Site</h2>
      <div class="peek-tools">
        <div class="seg" role="group" aria-label="Preview size">
          <button type="button" data-size="desk" aria-pressed="true">Desktop</button>
          <button type="button" data-size="phone" aria-pressed="false">Phone</button>
        </div>
        <a class="peek-open" href="#" target="_blank" rel="noopener">Open full site <span aria-hidden="true">↗</span></a>
        <button type="button" class="peek-close" aria-label="Close preview">×</button>
      </div>
    </div>
    <div class="peek-stage">
      <div class="peek-frame">
        <iframe title="Live preview of the site" hidden></iframe>
        <img class="peek-img" alt="" hidden />
      </div>
    </div>
  </dialog>
  <script src="/sites/site.js" defer></script>
</body>
</html>
"""
open(OUT, "w").write(page)
print("wrote", OUT, "anon" if ANON else "named", len(SITES), "showcase:", [s["slug"] for s in SHOWCASE])
