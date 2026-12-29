#!/usr/bin/env python3
"""Builds index.html, about.html and start.html. Run: python3 build.py"""
import re, html, pathlib
from jobs import DAYS
import start
ROOT = pathlib.Path(__file__).parent
esc = html.escape
WEDGE = '<svg class="wedge" viewBox="0 0 657 22" preserveAspectRatio="none" aria-hidden="true"><path d="M0 22 23 0H657z"/></svg>'

# The /start video. Paste a link between the quotes and run build.py. Accepts a YouTube, Vimeo or
# Wistia page or embed link, or a self-hosted .mp4/.webm/.mov file. Empty shows the placeholder.
VSL_URL = ''

def vsl(url):
    url = url.strip()
    frame = lambda inner: f'<div class="vsl">{inner}</div>'
    if not url:
        return frame('<div class="vsl-ph"><svg viewBox="0 0 80 80" aria-hidden="true"><circle cx="40" cy="40" r="39"/><path d="M32 25v30l24-15z"/></svg><span>[VSL PLACEHOLDER]</span></div>')
    if re.search(r'\.(mp4|webm|mov)(\?|$)', url, re.I):
        return frame(f'<video src="{esc(url)}" controls playsinline preload="metadata"></video>')
    m = re.search(r'(?:youtu\.be/|youtube(?:-nocookie)?\.com/(?:watch\?(?:.*&)?v=|embed/|shorts/|live/))([\w-]{11})', url)
    if m:
        src = f'https://www.youtube-nocookie.com/embed/{m[1]}?rel=0'
    elif m := re.search(r'vimeo\.com/(?:video/)?(\d+)(?:/(\w+))?(?:.*[?&]h=(\w+))?', url):
        h = m[2] or m[3]
        src = f'https://player.vimeo.com/video/{m[1]}' + (f'?h={h}' if h else '')
    elif m := re.search(r'(?:wistia\.(?:com|net)/(?:medias|embed/iframe)/|wi\.st/medias/)(\w+)', url):
        src = f'https://fast.wistia.net/embed/iframe/{m[1]}'
    else:
        raise SystemExit(f'VSL_URL not recognised: {url}')
    return frame(f'<iframe src="{esc(src)}" title="Video" allow="fullscreen; picture-in-picture; encrypted-media" allowfullscreen></iframe>')

def curly(doc):
    # Typographic quotes in visible text only, never inside tags
    def text(t):
        t = re.sub(r"(?<=\w)'(?=\w)", '\u2019', t)
        t = re.sub(r'(^|[\s(])"', '\\1\u201c', t)
        return t.replace('"', '\u201d')
    return ''.join(p if p.startswith('<') else text(p) for p in re.split(r'(<[^>]+>)', doc))

def page(name, title, desc, search, main, band=None, cta=None, noindex=False):
    cur = lambda n: ' aria-current="page"' if n == name else ''
    robots = '<meta name="robots" content="noindex">\n' if noindex else ''
    header_btn = f'<a class="btn" href="{cta[0]}">{cta[1]}</a>' if cta else '<a class="btn" href="#book" data-book="header">Book your free discovery call</a>'
    out = f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>{title}</title>
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="description" content="{desc}">
{robots}<meta name="theme-color" content="#000000">
<meta property="og:title" content="{title}">
<meta name="twitter:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:type" content="website">
<link rel="icon" href="assets/favicon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;700&display=swap">
<link rel="stylesheet" href="css/style.css">
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header class="band top">
<a class="logo" href="/"><img src="assets/mavrom-logo.png" width="912" height="209" alt="MAVROM home"></a>
<nav aria-label="Main"><a href="/about"{cur("about")}>About</a>{header_btn}</nav>
</header>
<main id="main">
{main}
{BOOK if band is None else band}
</main>
<footer class="band foot">
<img src="assets/mavrom-logo.png" width="912" height="209" alt="MAVROM">
<p class="tag">A future that still values you.</p>
<nav aria-label="Footer"><a href="/">Home</a><a href="/about">About</a></nav>
<p>&copy; 2026 MAVROM</p>
</footer>
{DIALOG}
<script src="js/site.js"></script>
</body>
</html>
'''
    (ROOT / (name + '.html')).write_text(curly(out), encoding='utf-8')

CLOSE = '<svg viewBox="0 0 24 24" width="24" height="24" aria-hidden="true"><path d="M5 5l14 14M19 5L5 19" stroke="currentColor" stroke-width="2.5"/></svg>'

BOOK = '''<section class="band book" id="book">
<div><h2>Book your free discovery call</h2>
<p>A short call about the work you do now. You'll come away knowing where to start.</p></div>
<div><a class="btn dark" href="#book" data-book="footer-cta">Book your free discovery call</a></div>
</section>'''

ABOUT_START = '''<section class="band book" id="book">
<div><h2>How to get started</h2>
<p>It starts with a free discovery call. Tell us about the work you do now and where your week goes.</p>
<p>You'll leave knowing which parts of your job to hand to AI first, and what to build your name on.</p></div>
<div><a class="btn dark" href="#book" data-book="about-start">Book your free discovery call</a></div>
</section>'''

DIALOG = f'''<dialog id="book-dialog" aria-labelledby="bk-title">
<button class="x" type="button" data-close aria-label="Close">{CLOSE}</button>
<div id="bk-body">
<h2 id="bk-title">Book your free discovery call</h2>
<p>Leave your details and we'll be in touch to set a time.</p>
<form id="book-form" novalidate>
<label for="bk-msg">About your work <span>(optional)</span></label><textarea id="bk-msg" name="message" rows="3" maxlength="1000"></textarea>
<label for="bk-name">Name</label><input id="bk-name" name="name" autocomplete="name" maxlength="120" required>
<label for="bk-email">Email</label><input id="bk-email" name="email" type="email" autocomplete="email" maxlength="200" required>
<label for="bk-phone">Phone</label><input id="bk-phone" name="phone" type="tel" autocomplete="tel" maxlength="40" required>
<div class="hp" aria-hidden="true"><label for="bk-co">Company</label><input id="bk-co" name="company" tabindex="-1" autocomplete="off"></div>
<input type="hidden" name="source" id="bk-source">
<button class="btn" type="submit">Book my call</button>
<p id="bk-status" role="status"></p>
</form>
</div>
<div id="bk-done" hidden><h2 tabindex="-1">Thanks, <span id="bk-who"></span>.</h2><p>We'll be in touch soon to set a time.</p><button class="btn" type="button" data-close>Close</button></div>
</dialog>'''

days = ''.join(f'<div><dt>"{a}"</dt><dd>{b}</dd></div>' for a, b in DAYS)

page('index', 'MAVROM', "A future that still values you. We teach you to use AI in the job you have, so you stay the one your company can't do without.",
 'Home page of a company that helps working people stay valuable as AI changes jobs. Visitors describe their own work in a sentence or two, and see examples of first steps for very different jobs. Black, white and electric blue. Landing page, marketing website.',
f'''<section class="band hero" data-field>
<h1>A future that still values you.</h1>
<div><p>We work to build a world where technological advancement expands, rather than diminishes, humanity's ability to create value, provide for their families, and live a purposeful life.</p>
<a class="btn" href="#book" data-book="hero">Find your starting point</a></div>
</section>
{WEDGE}
<section class="band light what">
<h2>Learn how to make AI work for you, not instead of you.</h2>
<div><p>We look at what fills your week and teach you to hand the routine parts to AI: the drafts, notes, schedules and follow-ups.</p>
<p>What took an afternoon takes twenty minutes. The time you win back goes to the parts of the job you actually enjoy.</p>
<p>You get more done, your work gets better, and your team starts coming to you. Nobody swaps that person for software.</p></div>
</section>
<section class="band day" id="day">
<h2>What does your day look like?</h2>
<p>Say it the way you'd tell a friend. We'll show you what you can hand to AI, and what to build your name on.</p>
<form id="day-form">
<label class="vh" for="day-text">Describe your day at work</label>
<textarea id="day-text" rows="3" maxlength="600" placeholder="I run the front desk at a dental office. Half my morning goes to insurance calls."></textarea>
<button class="btn" type="submit">Find my starting point</button>
</form>
<h3>Where we'd start if you said</h3>
<dl>{days}</dl>
<p class="fine">Examples of our thinking, not customer stories.</p>
</section>
<section class="band light how">
<h2>What it's like to be ready</h2>
<dl>
<div><dt>The next release is good news</dt><dd>Another AI announcement lands. Instead of a knot in your stomach, you're asking what it lets you take on next.</dd></div>
<div><dt>You're the one they ask</dt><dd>When your company works out what to do about AI, you're helping decide.</dd></div>
<div><dt>You have options</dt><dd>If things change where you are, what you can do is wanted somewhere else.</dd></div>
<div><dt>You can make plans</dt><dd>The house, the kids, the next ten years. You can think about them again.</dd></div>
</dl>
</section>
<section class="band story">
<p class="big">Nobody can promise you a job for life. You can still be very hard to lose.</p>
<div><p>Companies tend to cut tasks first. Then they look at who's left doing only those tasks. The people they fight to keep are the ones who bring judgment, get more done with the new tools, and are trusted by everyone around them.</p>
<p>That's a position you can put yourself in, and you don't have to start over to get there. You need to know which parts of your job are exposed, move your time to the parts that aren't, and keep doing it as things change.</p>
<p>That last part is why we're here. The tools will be different next year. We'll be watching, so you always know your next move.</p></div>
</section>''')

page('about', 'About | MAVROM', 'A future that still values you. Our mission, our vision, what we do, and how to get started.',
 'About page of a company that helps working people stay valuable as AI changes jobs. Mission, vision, what it does, and how to start. Black, white and electric blue, large plain type.',
f'''<section class="band mission" data-field>
<h2 class="kicker">Our mission</h2>
<h1>MAVROM exists to preserve and expand humanity's ability to create value, pursue opportunity, and determine its own future in a world increasingly shaped by technology.</h1>
<p>Our mission is to ensure that technological progress strengthens, rather than diminishes, the ability of human beings to earn a living, provide for their families, and build meaningful lives.</p>
</section>
{WEDGE}
<section class="band light believe">
<h2>Our vision</h2>
<div><p>We work to build a world where technological advancement expands, rather than diminishes, humanity's ability to create value, provide for their families, and live a purposeful life.</p>
<p>The advancement of technology should never come at the expense of human agency, dignity, or opportunity. We believe the true measure of progress is not simply what technology becomes capable of doing, but what humanity becomes capable of achieving because of it.</p></div>
</section>
<section class="band how do">
<div><h2>What we do</h2>
<p class="lead">We teach working people to use AI in the job they already have.</p></div>
<dl>
<div><dt>We start with your real week</dt><dd>We go through the work you actually do and sort it: what AI can take off your plate, and what only you can do or would rather keep.</dd></div>
<div><dt>We build it with you</dt><dd>Step by step, on your own tasks. No tech background needed.</dd></div>
<div><dt>You keep what we make</dt><dd>Every prompt and template we build together is yours, along with a simple way to check what AI hands you.</dd></div>
<div><dt>We tell you the truth</dt><dd>If part of your job is exposed, you'll hear it from us while there's time to act, with a next step attached.</dd></div>
<div><dt>We stay with you</dt><dd>The tools will keep changing. We keep watching them, so you always know your next move.</dd></div>
</dl>
</section>''', band=ABOUT_START)
page('start', 'Building a future that values you', "Worried AI is coming for your job? Learn to hand AI the routine parts of the job you already have, and keep the work only you can do.",
 'Landing page for a done-with-you program that helps working people add AI to the job they already have.',
 start.MAIN.replace('{WEDGE}', WEDGE).replace('{VSL}', vsl(VSL_URL)), band=start.BAND, cta=('#join', 'Get started'), noindex=True)
print('built')
