"""Builds the XeroSoft Labs site (static HTML, Material 3 look) from the APPS data below.

  python3 -I build.py

Writes index.html, apps/<slug>/index.html, apps/<slug>/privacy/index.html (only for apps whose privacy facts are filled in),
privacy/index.html, 404.html, sitemap.xml and robots.txt. Edit APPS, run it, commit, push.
Rules: an app shows "Coming soon" until it has a play_url; nothing is claimed that the game doesn't do.
"""
import html
import json
import os

BASE = "https://xerosoftlabs.github.io"
EMAIL = "streetstostadium.official@gmail.com"
UPDATED = "2026-12-19"
UPDATED_TEXT = "19 December 2026"
ROOT = os.path.dirname(os.path.abspath(__file__))

APPS = [
    {
        "slug": "street-to-stadium",
        "name": "Street to Stadium: Football",
        "short_name": "Street to Stadium",
        "package": "com.s2stadium.game",
        "genre": "Sports", "genre_icon": "sports_soccer", "subgenre": "Idle football career",
        "tagline": "Juggle, train and go from street kid to football star.",
        "description": [
            "From a torn ball on the street to the biggest stadium in the world. Street to Stadium is an idle football game about one kid with a big dream.",
            "Juggle for coins and fans, train every skill, and climb the football career ladder: School Tournament, Youth Academy, Lower League, Top League, the Continental Giants and finally the National Team.",
            "Upgrade your gear, unlock kits, boots and balls, move out of Mum's sofa into your own place, and keep earning while you're away.",
        ],
        "features": [
            ("touch_app", "Juggle on the street", "Tap to keep the ball up. Long combos earn cash and fans."),
            ("fitness_center", "Train every skill", "Pace, Shooting, Passing, Dribbling, Defending and Stamina, with new tricks as you level up."),
            ("emoji_events", "Build your career", "Sign for bigger clubs all the way to the National Team."),
            ("checkroom", "Collect the gear", "12 balls, 12 kits and boots from Worn Sneakers to Champion Boots."),
        ],
        "links": [
            ("language", "Official website", "https://s2stadium.github.io"),
            ("photo_camera", "Instagram", "https://www.instagram.com/s2stadium"),
            ("music_note", "TikTok", "https://www.tiktok.com/@s2stadium"),
            ("smart_display", "YouTube", "https://www.youtube.com/@s2stadium"),
            ("groups", "Facebook", "https://www.facebook.com/s2stadium"),
            ("alternate_email", "X", "https://x.com/s2stadium"),
            ("forum", "Threads", "https://www.threads.net/@s2stadium"),
        ],
        "shots": 5,
        "play_url": None,
        "keywords": "football game, soccer game, idle football, football career game, juggling game",
        # privacy facts, written only from what the build really does (checked against the game repo)
        "privacy": {
            "collect": "The current version of the game does not collect, store on our servers or share any personal information. It has no account, no sign-in, no ads, no analytics and no in-app purchases.",
            "storage": "Your progress (money, skills, items and settings) is saved only on your device. It never leaves your phone, and uninstalling the game deletes it.",
            "permissions": "The game does not ask for access to your contacts, camera, microphone, location, photos or files.",
        },
    },
    {
        "slug": "bus-croud",
        "name": "Bus Croud: Crowd Bus Puzzle",
        "short_name": "Bus Croud",
        "package": "com.bus.croud",
        "genre": "Puzzle", "genre_icon": "extension", "subgenre": "Crowd bus puzzle",
        "tagline": "Tap buses out of the jam and board the crowd by colour. A relaxing bus puzzle!",
        "description": [
            "The bus station is packed. A crowd of passengers is waiting in line, and the parking lot is stuck in a traffic jam.",
            "Tap a bus to drive it out the way its arrow points, send it to the stop, and board the passengers that match its colour. Clear the queue, free every bus and solve the jam.",
            "Each level is a new parking puzzle: watch the arrows, find the right order and untangle the bus jam one move at a time.",
        ],
        "features": [
            ("touch_app", "One-tap controls", "Tap a bus to move it in the direction of its arrow."),
            ("psychology", "Plan your moves", "A blocked bus can't get out, so think before you tap."),
            ("palette", "Match the colours", "Board passengers onto the bus of the same colour."),
            ("self_improvement", "No time pressure", "Relaxing puzzles, perfect for short breaks."),
        ],
        "links": [],
        "shots": 3,
        "play_url": None,
        "keywords": "bus puzzle, crowd bus puzzle, bus jam puzzle, parking jam, color sort game",
        "privacy": None,  # to be filled from the game's real data use before publishing its policy
    },
    {
        "slug": "ludo-royale",
        "name": "Ludo Royale: Board & Dice",
        "short_name": "Ludo Royale",
        "package": "com.ludo.royale",
        "genre": "Board", "genre_icon": "casino", "subgenre": "Classic board game",
        "tagline": "Roll the dice, race your tokens home and claim the crown.",
        "description": [
            "The classic board game you grew up with, dressed up for royalty.",
            "Roll the dice, move your tokens around the board, knock rivals back to the start and race to the crown.",
        ],
        "features": [
            ("groups", "Play with friends", "Gather friends and family around the board."),
            ("casino", "Roll the dice", "Simple, fast turns that anyone can pick up."),
            ("military_tech", "Race to the crown", "Get all your tokens home first to win."),
        ],
        "links": [],
        "shots": 3,
        "play_url": None,
        "keywords": "ludo, ludo game, board game, dice game, ludo royale",
        "privacy": None,
    },
]

E = html.escape
FONTS = ('<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>\n'
         '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Outfit:wght@500;600;700&family=Inter:wght@400;500;600&'
         'family=Material+Symbols+Rounded:opsz,wght,FILL,GRAD@24,500,1,0&display=swap">')


def head(title, desc, path, image=None, extra=""):
    url = BASE + path
    img = BASE + (image or "/assets/og.png")
    up = "../" * (path.count("/") - 1)
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{E(title)}</title>
<meta name="description" content="{E(desc)}">
<link rel="canonical" href="{url}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="XeroSoft Labs">
<meta property="og:title" content="{E(title)}">
<meta property="og:description" content="{E(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{img}">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#fbfaff">
<link rel="icon" href="{up}assets/mark.svg" type="image/svg+xml">
{FONTS}
<link rel="stylesheet" href="{up}assets/m3.css">
{extra}</head>
<body>
<header class="bar">
  <a class="brand" href="{up or './'}"><img src="{up}assets/mark.svg" alt="" width="34" height="34">XeroSoft Labs</a>
  <nav><a href="{up}#games">Games</a><a class="hide-sm" href="{up}#studio">Studio</a><a href="{up}#contact">Contact</a></nav>
</header>
"""


def foot(up):
    return f"""<footer><div class="in">
  <a class="brand" href="{up or './'}"><img src="{up}assets/mark.svg" alt="" width="28" height="28">XeroSoft Labs</a>
  <span>&copy; 2026</span>
  <a class="sp" href="{up}#games">Games</a>
  <a href="{up}privacy/">Privacy</a>
  <a href="mailto:{EMAIL}">Contact</a>
</div></footer>
</body>
</html>
"""


def ld(obj):
    return f'<script type="application/ld+json">{json.dumps(obj, ensure_ascii=False)}</script>\n'


def status_tag(app):
    return ('<span class="tag live"><span class="ms">check_circle</span>On Google Play</span>' if app["play_url"]
            else '<span class="tag soon"><span class="ms">schedule</span>Coming soon</span>')


def game_card(app, up):
    a = f"{up}assets/apps/{app['slug']}/"
    return f"""      <a class="game" href="{up}apps/{app['slug']}/">
        <img class="banner" src="{a}feature.webp" alt="{E(app['name'])}" width="1024" height="500" loading="lazy">
        <div class="body"><img class="ic" src="{a}icon.png" alt="" width="72" height="72">
          <h3>{E(app['name'])}</h3><p>{E(app['tagline'])}</p>
          <div class="tags"><span class="tag"><span class="ms">{app['genre_icon']}</span>{E(app['genre'])}</span>{status_tag(app)}</div></div>
      </a>
"""


def write(path, text):
    full = os.path.join(ROOT, path.lstrip("/"), "index.html") if path.endswith("/") else os.path.join(ROOT, path.lstrip("/"))
    os.makedirs(os.path.dirname(full), exist_ok=True)
    open(full, "w").write(text)


def home():
    org = {"@context": "https://schema.org", "@type": "Organization", "name": "XeroSoft Labs", "url": BASE + "/",
           "logo": BASE + "/assets/mark.png", "email": EMAIL}
    t = head("XeroSoft Labs: casual and idle mobile games", "XeroSoft Labs is an independent studio making casual, puzzle and idle games for Android, including Street to Stadium, Bus Croud and Ludo Royale.", "/", extra=ld(org))
    icons = "".join(f'<img src="assets/apps/{a["slug"]}/icon.png" alt="{E(a["short_name"])}" width="200" height="200">' for a in APPS[:3])
    t += f"""<main>
  <section class="hero">
    <div>
      <span class="eyebrow"><span class="ms">auto_awesome</span>Independent game studio</span>
      <h1>Playful games for <em>every pocket.</em></h1>
      <p>We make casual, puzzle and idle games for Android: easy to pick up, hard to put down, and full of original characters.</p>
      <div class="actions">
        <a class="btn filled" href="#games"><span class="ms">sports_esports</span>See our games</a>
        <a class="btn outlined" href="#contact"><span class="ms">mail</span>Get in touch</a>
      </div>
    </div>
    <div class="float" aria-hidden="true">{icons}</div>
  </section>

  <section class="sec" id="games">
    <div class="sec-head"><h2>Our games</h2><p>{len(APPS)} titles, launching on Google Play</p></div>
    <div class="games">
{''.join(game_card(a, '') for a in APPS)}    </div>
  </section>

  <section class="sec" id="studio">
    <div class="sec-head"><h2>The studio</h2></div>
    <div class="cards">
      <div class="card"><div class="bub"><span class="ms">bolt</span></div><h3>Small team, fast ideas</h3><p>We prototype quickly, test with real players and only ship what feels fun.</p></div>
      <div class="card"><div class="bub"><span class="ms">palette</span></div><h3>Our own characters</h3><p>Every game has original art and its own personality.</p></div>
      <div class="card"><div class="bub"><span class="ms">shield</span></div><h3>Respect for players</h3><p>Plain-language privacy policies and fair, optional monetisation.</p></div>
    </div>
  </section>

  <section class="sec" id="contact">
    <div class="contact"><div><h2>Let's talk</h2><p>Questions, feedback or partnerships: we read every email.</p></div>
      <a class="btn" href="mailto:{EMAIL}"><span class="ms">send</span>Email us</a></div>
  </section>
</main>
"""
    write("/", t + foot(""))


def app_page(app):
    s = app["slug"]
    path = f"/apps/{s}/"
    up = "../../"
    a = f"{up}assets/apps/{s}/"
    soft = {"@context": "https://schema.org", "@type": "MobileApplication", "name": app["name"], "operatingSystem": "ANDROID",
            "applicationCategory": "GameApplication", "genre": app["genre"], "description": " ".join(app["description"]),
            "image": f"{BASE}/assets/apps/{s}/feature.jpg", "url": BASE + path,
            "author": {"@type": "Organization", "name": "XeroSoft Labs", "url": BASE + "/"}}
    crumbs = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "XeroSoft Labs", "item": BASE + "/"},
        {"@type": "ListItem", "position": 2, "name": "Games", "item": BASE + "/#games"},
        {"@type": "ListItem", "position": 3, "name": app["short_name"], "item": BASE + path}]}
    desc = f"{app['short_name']} by XeroSoft Labs: {app['tagline']} Coming soon to Android."
    t = head(f"{app['name']} | XeroSoft Labs", desc, path, f"/assets/apps/{s}/feature.jpg",
             extra=f'<meta name="keywords" content="{E(app["keywords"])}">\n' + ld(soft) + ld(crumbs))
    play = (f'<a class="btn filled" href="{app["play_url"]}"><span class="ms">shop</span>Get it on Google Play</a>' if app["play_url"]
            else '<span class="btn tonal static"><span class="ms">schedule</span>Coming soon to Google Play</span>')
    site = next((l for l in app["links"] if l[1] == "Official website"), None)
    site_btn = f'<a class="btn outlined" href="{site[2]}"><span class="ms">language</span>Official website</a>' if site else ""
    shots = "".join(f'<img src="{a}shot{i}.webp" alt="{E(app["short_name"])} screenshot {i}" width="270" height="480" loading="lazy">' for i in range(1, app["shots"] + 1))
    feats = "".join(f'<div class="card"><div class="bub"><span class="ms">{ic}</span></div><h3>{E(h)}</h3><p>{E(p)}</p></div>' for ic, h, p in app["features"])
    links = "".join(f'<a class="chip-link" href="{u}" rel="noopener"><span class="ms">{ic}</span>{E(n)}</a>' for ic, n, u in app["links"])
    support = (f'<a class="chip-link" href="privacy/"><span class="ms">policy</span>Privacy policy</a>' if app["privacy"] else "") + \
              f'<a class="chip-link" href="mailto:{EMAIL}?subject={E(app["short_name"])}"><span class="ms">mail</span>Email support</a>'
    t += f"""<main>
  <nav class="crumbs" aria-label="Breadcrumb"><a href="{up}">XeroSoft Labs</a><span class="ms">chevron_right</span><a href="{up}#games">Games</a><span class="ms">chevron_right</span><span>{E(app['short_name'])}</span></nav>
  <div class="showcase"><img src="{a}feature.webp" alt="{E(app['name'])}" width="1024" height="500"></div>
  <section class="app-head">
    <img class="app-icon" src="{a}icon.png" alt="{E(app['short_name'])} icon" width="128" height="128">
    <div><h1>{E(app['name'])}</h1><div class="dev">by XeroSoft Labs</div></div>
  </section>
  <div class="app-meta">
    <div class="tags"><span class="tag"><span class="ms">{app['genre_icon']}</span>{E(app['genre'])}</span><span class="tag"><span class="ms">android</span>Android</span>{status_tag(app)}</div>
    <p class="lead-text">{E(app['tagline'])}</p>
    <div class="actions">{play}{site_btn}</div>
  </div>
  <section class="sec"><div class="sec-head"><h2>Screenshots</h2></div><div class="shots">{shots}</div></section>
  <section class="sec"><div class="sec-head"><h2>About this game</h2></div><div class="card prose">{''.join(f'<p>{E(p)}</p>' for p in app['description'])}</div></section>
  <section class="sec"><div class="sec-head"><h2>Highlights</h2></div><div class="cards">{feats}</div></section>
  {f'<section class="sec"><div class="sec-head"><h2>Follow {E(app["short_name"])}</h2></div><div class="chips">{links}</div></section>' if links else ''}
  <section class="sec"><div class="sec-head"><h2>Privacy and support</h2></div><div class="chips">{support}</div></section>
</main>
"""
    write(path, t + foot(up))
    if app["privacy"]:
        privacy_page(app)


def privacy_page(app):
    s, p = app["slug"], app["privacy"]
    path = f"/apps/{s}/privacy/"
    up = "../../../"
    t = head(f"Privacy policy: {app['short_name']} | XeroSoft Labs", f"How {app['short_name']} by XeroSoft Labs handles your data.", path)
    t += f"""<main>
  <nav class="crumbs" aria-label="Breadcrumb"><a href="{up}">XeroSoft Labs</a><span class="ms">chevron_right</span><a href="../">{E(app['short_name'])}</a><span class="ms">chevron_right</span><span>Privacy</span></nav>
  <article class="doc">
    <h1>Privacy policy</h1>
    <p class="updated">{E(app['name'])} &middot; Last updated: {UPDATED_TEXT}</p>
    <p><b>{E(app['name'])}</b> ("the game") is made by <b>XeroSoft Labs</b>. This policy explains what happens to your information when you play.</p>
    <h2>What we collect</h2><p>{E(p['collect'])}</p>
    <h2>Your game progress</h2><p>{E(p['storage'])}</p>
    <h2>Permissions</h2><p>{E(p['permissions'])}</p>
    <h2>Children</h2><p>The game is not directed at children under 13, and we do not knowingly collect information from anyone, including children.</p>
    <h2>Changes</h2><p>If a future update adds features that use data, such as ads, analytics, cloud saves or Google Play Games sign-in, we will update this policy before that update is released and describe what is collected, why, and who it is shared with. The date above shows the latest version.</p>
    <h2>Contact</h2><p>Questions about this policy: <a href="mailto:{EMAIL}">{EMAIL}</a></p>
  </article>
</main>
"""
    write(path, t + foot(up))


def studio_privacy():
    up = "../"
    rows = "".join(f'<a href="{up}apps/{a["slug"]}/privacy/"><img src="{up}assets/apps/{a["slug"]}/icon.png" alt="" width="44" height="44">{E(a["name"])}<span class="ms">arrow_forward</span></a>'
                   for a in APPS if a["privacy"])
    t = head("Privacy | XeroSoft Labs", "Privacy policies for XeroSoft Labs games and this website.", "/privacy/")
    t += f"""<main>
  <article class="doc">
    <h1>Privacy</h1>
    <p class="updated">Last updated: {UPDATED_TEXT}</p>
    <p>Each XeroSoft Labs game has its own privacy policy, because each game handles data differently. A game's policy is also linked from its Google Play store listing.</p>
    <h2>Game privacy policies</h2>
    <div class="doc-list">{rows}</div>
    <h2>This website</h2>
    <p>This website has no accounts, forms, cookies, ads or analytics. It is hosted on GitHub Pages; GitHub may keep standard server logs, such as IP addresses, to run and secure the service, as described in the GitHub Privacy Statement.</p>
    <h2>Contact</h2>
    <p>Questions about privacy: <a href="mailto:{EMAIL}">{EMAIL}</a></p>
  </article>
</main>
"""
    write("/privacy/", t + foot(up))


def extras():
    urls = ["/", "/privacy/"] + [f"/apps/{a['slug']}/" for a in APPS] + [f"/apps/{a['slug']}/privacy/" for a in APPS if a["privacy"]]
    sm = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
    sm += "".join(f"  <url><loc>{BASE}{u}</loc><lastmod>{UPDATED}</lastmod></url>\n" for u in urls) + "</urlset>\n"
    open(os.path.join(ROOT, "sitemap.xml"), "w").write(sm)
    open(os.path.join(ROOT, "robots.txt"), "w").write(f"User-agent: *\nAllow: /\nSitemap: {BASE}/sitemap.xml\n")
    t = head("Page not found | XeroSoft Labs", "This page doesn't exist.", "/404.html")
    t = t.replace('href="./"', 'href="/"').replace('href="assets/', 'href="/assets/').replace('src="assets/', 'src="/assets/').replace('href="#', 'href="/#')
    t += """<main><article class="doc"><h1>Page not found</h1><p>That page doesn't exist. Try the games instead.</p>
<a class="btn filled" href="/#games"><span class="ms">sports_esports</span>See our games</a></article></main>
"""
    f = foot("/").replace('href="/#', 'href="/#')
    open(os.path.join(ROOT, "404.html"), "w").write(t + f)


if __name__ == "__main__":
    home()
    for app in APPS:
        app_page(app)
    studio_privacy()
    extras()
    print("built", len(APPS), "apps")
