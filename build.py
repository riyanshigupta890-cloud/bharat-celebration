import json, os
# ---- EDIT THESE ----
DOMAIN   = "https://thebharatcelebrations.com"   # client's GoDaddy domain
PHONE    = "+916390004595"
WHATSAPP = "916390004595"                          # country code + number, no +
EMAIL    = "thebharatcelebrations@gmail.com"
ADDRESS  = "Hariharpur Ring Road Phase-1, Hariharpur Chouraha, Varanasi, Uttar Pradesh"
MAPS     = "https://www.google.com/maps/search/?api=1&query=The+Bharat+Celebrations+Hariharpur+Chouraha+Varanasi"
FACEBOOK = "https://www.facebook.com/share/1F4sANkxxi/"
INSTAGRAM = "https://www.instagram.com/thebharatcelebrations?stkn=Z3ZlcDF3OHJydHc4"
LASTMOD  = "2026-09-24"
# --------------------
NAME = "The Bharat Celebrations"
WA = f"https://wa.me/{WHATSAPP}?text=Hello%2C%20I%20want%20to%20enquire%20about%20booking%20The%20Bharat%20Celebrations"
OUT = os.path.dirname(os.path.abspath(__file__))
FLOWER = '<svg viewBox="0 0 26 26" fill="none" stroke="currentColor" stroke-width="1.2" aria-hidden="true"><circle cx="13" cy="13" r="3"/><ellipse cx="13" cy="6" rx="2.6" ry="4.2"/><ellipse cx="13" cy="20" rx="2.6" ry="4.2"/><ellipse cx="6" cy="13" rx="4.2" ry="2.6"/><ellipse cx="20" cy="13" rx="4.2" ry="2.6"/></svg>'
ORN = f'<div class="orn">{FLOWER}</div>'
NAV = [("/", "Home"), ("/about", "About us"), ("/events", "Events"), ("/gallery", "Gallery"), ("/blog", "Blog")]

def page(path, title, desc, body, schema=None, og="/images/og-image.jpg"):
    canon = DOMAIN + (path if path != "/" else "/")
    nav = "".join(f'<li><a href="{h}"{" aria-current=\"page\"" if h == path else ""}>{t}</a></li>' for h, t in NAV)
    ld = f'<script type="application/ld+json">{json.dumps(schema)}</script>' if schema else ""
    return f'''<!DOCTYPE html>
<html lang="en-IN"><head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta name="theme-color" content="#0d0806">
<link rel="canonical" href="{canon}">
<meta property="og:type" content="website"><meta property="og:site_name" content="{NAME}">
<meta property="og:title" content="{title}"><meta property="og:description" content="{desc}">
<meta property="og:url" content="{canon}"><meta property="og:image" content="{DOMAIN}{og}">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" type="image/png" href="/images/favicon.png"><link rel="apple-touch-icon" href="/images/favicon.png">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:wght@500;600;700&family=Montserrat:wght@400;500;600&display=swap">
<link rel="stylesheet" href="/style.css">
{ld}
</head><body>
<a class="skip" href="#main">Skip to content</a>
<header><div class="wrap bar">
<a class="brand" href="/"><img src="/images/emblem.png" alt="" width="46" height="46"><span>{NAME}</span></a>
<button class="menu" aria-expanded="false" aria-controls="nav">Menu</button>
<nav id="nav" aria-label="Main"><ul>{nav}</ul></nav>
</div></header>
<main id="main">{body}</main>
<footer><div class="wrap grid">
<div><h3>{NAME}</h3><p>Resort, banquet and lawn for weddings and celebrations.</p></div>
<div><h3>Pages</h3><ul>{"".join(f'<li><a href="{h}">{t}</a></li>' for h, t in NAV)}</ul></div>
<div><h3>Contact</h3><ul><li><a href="{MAPS}" target="_blank" rel="noopener">{ADDRESS}</a></li><li><a href="tel:{PHONE}">{PHONE}</a></li><li><a href="mailto:{EMAIL}">{EMAIL}</a></li><li><a href="{FACEBOOK}" target="_blank" rel="noopener">Facebook</a></li><li><a href="{INSTAGRAM}" target="_blank" rel="noopener">Instagram</a></li></ul></div>
</div><p class="wrap" style="margin-top:2rem;font-size:.8rem">&copy; 2026 {NAME}. All rights reserved.</p></footer>
<div class="fbar"><a href="tel:{PHONE}">Call now</a><a href="{WA}">WhatsApp</a></div>
<script src="/script.js" defer></script>
</body></html>'''

def head(h1, p):
    return f'<section class="page-head"><div class="wrap"><h1>{h1}</h1>{ORN}<p>{p}</p></div></section>'

CTA = f'<section class="alt center"><div class="wrap"><h2>Planning a celebration?</h2>{ORN}<p>Tell us your date and guest count. We will get back to you with availability.</p><p style="margin-top:1.5rem"><a class="btn fill" href="{WA}">Enquire on WhatsApp</a><a class="btn" href="tel:{PHONE}">Call us</a></p></div></section>'

venue_ld = {"@context": "https://schema.org", "@type": "EventVenue", "name": NAME, "url": DOMAIN,
            "logo": DOMAIN + "/images/logo.png", "image": DOMAIN + "/images/hero.jpg",
            "description": "Resort, banquet and lawn for weddings and family celebrations.",
            "telephone": PHONE, "email": EMAIL, "address": {"@type": "PostalAddress", "streetAddress": ADDRESS, "addressLocality": "Varanasi", "addressRegion": "Uttar Pradesh", "addressCountry": "IN"}}

home = f'''<section class="hero"><div class="wrap"><div class="card">
<img class="emblem" src="/images/emblem.png" alt="The Bharat Celebrations logo" width="190" height="190">
<h1>{NAME} — Marriage Lawn in Varanasi</h1>{ORN}
<p>A resort, banquet and lawn in Varanasi made for weddings and family celebrations.</p>
<a class="btn fill" href="{WA}">Enquire on WhatsApp</a><a class="btn" href="/gallery">See the venue</a>
</div></div></section>
<section><div class="wrap center"><h2>Three spaces, one venue</h2>{ORN}<p>Choose the setting that fits your function, or use them together.</p>
<div class="grid" style="text-align:left">
<div class="box"><h3>Banquet hall</h3><p>A large hall with a decorated stage, draped ceiling and chandeliers, seated for your guests.</p></div>
<div class="box"><h3>Lawn</h3><p>Open lawn for outdoor ceremonies, receptions and evening functions.</p></div>
<div class="box"><h3>Resort</h3><p>Comfortable stay and hospitality for families and guests who travel for the occasion.</p></div>
</div></div></section>
<section class="alt"><div class="wrap split">
<div class="framed"><img src="/images/hero.jpg" alt="Banquet hall with stage, chandeliers and seating at The Bharat Celebrations" width="1280" height="720" loading="lazy"></div>
<div><h2>Inside the banquet</h2>{ORN}<p>A red draped ceiling, warm lighting and a full stage set the scene. Your decorator can dress it to your theme.</p>
<p style="margin-top:1rem"><a class="btn" href="/gallery">Open the gallery</a></p></div></div></section>
<section><div class="wrap center"><h2>Events we host</h2>{ORN}<p>Weddings, engagements, receptions, sangeet, birthdays and corporate events.</p>
<p style="margin-top:1.5rem"><a class="btn" href="/events">View events</a></p></div></section>{CTA}'''

about = head("About us", f"{NAME} is a wedding and celebration venue in Varanasi with a banquet hall, lawn and resort.") + f'''
<section><div class="wrap split"><div><h2>Our venue</h2>{ORN}
<p>{NAME} brings a banquet hall, an open lawn and resort facilities together in one place, so a family can host every function of an occasion at one address.</p>
<p style="margin-top:1rem">Add the story of the venue here: who started it, when it opened and what the family wants every guest to feel.</p></div>
<div class="framed"><img src="/images/hero.jpg" alt="Main banquet hall at The Bharat Celebrations" width="1280" height="720" loading="lazy"></div></div></section>
<section class="alt"><div class="wrap"><h2>Why families book with us</h2>{ORN}
<ul class="list"><li>Banquet hall, lawn and resort at one venue</li><li>Stage, lighting and seating ready for your decorator</li><li>Space for both large and intimate functions</li><li>Direct conversation with the venue team on dates and needs</li></ul></div></section>{CTA}'''

ev = [("Weddings", "Ceremony, pheras, reception and guest stay at one venue."),
      ("Engagement and roka", "An elegant setting for the first celebration of the season."),
      ("Sangeet and mehendi", "Lawn and hall for music, dance and rituals."),
      ("Reception", "A staged hall with seating for every guest."),
      ("Birthdays and anniversaries", "Family milestones in a space that suits the crowd."),
      ("Corporate events", "Conferences, dinners and annual meets.")]
events = head("Events in Varanasi", "Wedding and celebration events hosted at our marriage lawn in Varanasi.") + \
'<section><div class="wrap"><div class="grid">' + "".join(f'<div class="box"><h3>{a}</h3><p>{b}</p></div>' for a, b in ev) + f'</div></div></section>{CTA}'

gal = "".join(f'<figure><img src="/images/gallery/gallery-{i:02d}.jpg" alt="{NAME} venue photo {i}" width="800" height="600" loading="lazy" decoding="async"></figure>' for i in range(1, 16))
gallery = head("Gallery", "Photos of the banquet hall, lawn and decor at our marriage venue in Varanasi.") + \
            f'<section style="padding-top:1rem"><div class="wrap"><div class="gal">{gal}</div></div></section><dialog id="lb"><img alt=""><button>Close</button></dialog>{CTA}'

posts = [("How to choose a wedding venue", "2026-09-10", "Start with your guest count, date and budget. Visit in the evening to see the lighting, check parking and ask what the decorator can and cannot change. Confirm what the price includes before you pay any advance."),
         ("Lawn or banquet hall: which suits your function?", "2026-09-17", "A banquet hall gives you weather-proof comfort and a ready stage. A lawn gives open space for ceremonies and evening functions. Many families use both: the lawn for rituals, the hall for the reception."),
         ("Wedding venue checklist before you book", "2026-09-24", "Ask about the booking date, guest capacity, power backup, parking, rooms for guests, vendor rules, closing time and the payment schedule. Get every answer in writing.")]
blog = head("Blog", "Wedding planning tips and venue advice from The Bharat Celebrations.") + '<section style="padding-top:1rem"><div class="wrap">' + \
    "".join(f'<article class="post"><h2>{t}</h2><time datetime="{d}">{d}</time><p>{p}</p></article>' for t, d, p in posts) + f'</div></section>{CTA}'

pages = [
 ("index.html", "/", f"{NAME} | Best Marriage Lawn and Banquet in Varanasi", "Book The Bharat Celebrations, a top wedding banquet hall, lawn and resort in Varanasi near Hariharpur Chouraha.", home, venue_ld),
 ("about.html", "/about", f"About Us | Marriage Venue in Varanasi | {NAME}", "Learn about The Bharat Celebrations, a banquet hall, lawn and resort for weddings in Varanasi, Uttar Pradesh.", about, None),
 ("events.html", "/events", f"Wedding and Party Events in Varanasi | {NAME}", "Weddings, engagements, sangeet, receptions, birthdays and corporate events at our marriage lawn in Varanasi.", events, None),
 ("gallery.html", "/gallery", f"Venue Photo Gallery | Marriage Lawn Varanasi | {NAME}", "See photos of the banquet hall, stage and lawn at our wedding venue in Varanasi.", gallery, None),
 ("blog.html", "/blog", f"Wedding Planning Blog | {NAME} Varanasi", "Tips on choosing a wedding venue in Varanasi and planning your celebration.", blog, None),
]
for f, p, t, d, b, s in pages:
    open(os.path.join(OUT, f), "w", encoding="utf-8").write(page(p, t, d, b, s))

urls = "".join(f'<url><loc>{DOMAIN}{p if p != "/" else "/"}</loc><lastmod>{LASTMOD}</lastmod><priority>{"1.0" if p == "/" else "0.8"}</priority></url>' for _, p, *_ in pages)
open(os.path.join(OUT, "sitemap.xml"), "w").write(f'<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{urls}</urlset>')
open(os.path.join(OUT, "robots.txt"), "w").write(f"User-agent: *\nAllow: /\n\nSitemap: {DOMAIN}/sitemap.xml\n")
open(os.path.join(OUT, "_headers"), "w").write("/*\n  X-Content-Type-Options: nosniff\n  Referrer-Policy: strict-origin-when-cross-origin\n  X-Frame-Options: SAMEORIGIN\n/images/*\n  Cache-Control: public, max-age=31536000, immutable\n/style.css\n  Cache-Control: public, max-age=86400\n/script.js\n  Cache-Control: public, max-age=86400\n")
open(os.path.join(OUT, "404.html"), "w", encoding="utf-8").write(page("/404", f"Page not found | {NAME}", "Page not found.", head("Page not found", "This page does not exist.") + '<section class="center"><a class="btn fill" href="/">Go to home</a></section>'))
print("built")