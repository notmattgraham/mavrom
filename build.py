#!/usr/bin/env python3
"""Builds index.html, about.html, quiz.html, start.html and brandbuddy.html (BrandBuddy; dash.html and social-dash.html redirect to it). Run: python3 build.py"""
import re, html, pathlib, hashlib
import start, social_dash, brandbuddy_legal, sunnyside, sunnyside_legal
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

# Each CSS/JS link carries a short hash of the file, so a push never mixes new pages with cached old files
def ver(path):
    return hashlib.sha1((pathlib.Path(__file__).parent / path).read_bytes()).hexdigest()[:10]

# /quiz?start=1 opens straight on question 1: hide the start screen before the first paint
QUIZ_GO = '<script>if(/[?&]start=1/.test(location.search))document.documentElement.classList.add(/qz-go/.source)</script>'

def page(name, title, desc, search, main, band=None, cta=None, noindex=False, book=None, image=None):
    cur = lambda n: ' aria-current="page"' if n == name.removesuffix('/index') else ''
    robots = '<meta name="robots" content="noindex">\n' if noindex else ''
    # book=(label, source): this page's booking buttons in the header and menu, e.g. BrandBuddy early access
    label, src = book or ('Book a free call', '')
    ss = name.startswith('sunnyside')  # SunnySide's page and its privacy and support pages: its own brand kit, fonts and icon; no sign-up button
    header_btn = '' if ss else f'<a class="btn" href="{cta[0]}">{cta[1]}</a>' if cta else f'<a class="btn" href="{"#pricing" if book else "#book"}" data-book="{src + "-" if src else ""}header">{label}</a>'
    menu_btn = '' if ss else f'<a class="btn n-book" href="#pricing" data-book="{src}-menu">{label}</a>' if book else '<a class="btn n-book" href="#book" data-book="menu">Book a free discovery call</a>'
    # BrandBuddy is in the App Store: its header and menu buttons go there (social_dash.APP_STORE_URL)
    if name.startswith('brandbuddy') and social_dash.APP_STORE_URL:
        header_btn = f'<a class="btn" href="{social_dash.APP_STORE_URL}">{social_dash.CTA}</a>'
        menu_btn = f'<a class="btn n-book" href="{social_dash.APP_STORE_URL}">{social_dash.CTA}</a>'
    # image: a 1200x630 link preview for this page (absolute URL, as social sites need)
    og_img = (f'<meta property="og:image" content="https://mavrom.com/{image}">\n<meta property="og:image:width" content="1200">\n<meta property="og:image:height" content="630">\n<meta name="twitter:card" content="summary_large_image">\n<meta name="twitter:image" content="https://mavrom.com/{image}">\n') if image else ''
    # The tab icon: the Mavrom mark everywhere, the BrandBuddy B (from the brand kit) on its own page
    bb = name.startswith('brandbuddy')  # the BrandBuddy page and its privacy, terms and support pages
    icon = ('<link rel="icon" href="assets/brandbuddy/favicon.svg" type="image/svg+xml">\n<link rel="apple-touch-icon" href="assets/brandbuddy/apple-touch-icon.png">'
            if bb else '<link rel="icon" href="assets/sunnyside/favicon.png" type="image/png">\n<link rel="apple-touch-icon" href="assets/sunnyside/apple-touch-icon.png">'
            if ss else '<link rel="icon" href="assets/favicon.svg" type="image/svg+xml">')
    out = f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>{title}</title>
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="description" content="{desc}">
{robots}<meta name="theme-color" content="#000000">
{QUIZ_GO if name == "quiz" else social_dash.INTRO_HEAD if name == "brandbuddy" else ""}
<meta property="og:title" content="{title}">
<meta name="twitter:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:type" content="website">
{og_img}{icon}
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;700{"&family=Nunito:wght@700;800" if ss else ""}&display=swap">
<link rel="stylesheet" href="css/style.css?v={ver("css/style.css")}">
</head>
<body{' class="bb"' if bb else ' class="ss"' if ss else ''}>
{social_dash.INTRO + chr(10) if name == 'brandbuddy' else ''}<a class="skip" href="#main">Skip to content</a>
<header class="band top">
<a class="logo" href="/"><img src="assets/mavrom-logo.png" width="912" height="209" alt="Mavrom home"></a>
<button class="menu-btn" type="button" aria-expanded="false" aria-controls="site-menu" aria-label="Open menu">{MENU}</button>
<nav id="site-menu" aria-label="Main"><button class="menu-x" type="button" aria-label="Close menu">{CLOSE}</button><span class="n-left"><a href="/about"{cur("about")}>About</a><span class="dd"><button class="dd-btn" type="button" aria-expanded="false" aria-controls="dd-software">Software{CHEVRON}</button><span class="dd-label">Software</span><span class="dd-panel" id="dd-software"><a href="/brandbuddy"{cur("brandbuddy")}><strong>BrandBuddy</strong></a><a href="/sunnyside"{cur("sunnyside")}><strong>SunnySide</strong></a></span></span></span><span class="n-right"><a href="/quiz"{cur("quiz")}>Quiz</a>{header_btn}{menu_btn}</span></nav>
<div class="menu-scrim" aria-hidden="true"></div>
</header>
<main id="main">
{main}
{BOOK if band is None else band}
</main>
<footer class="band foot">
<img src="assets/mavrom-logo.png" width="912" height="209" alt="Mavrom">
<p class="tag">A future that still values you.</p>
<nav aria-label="Footer"><a href="/">Home</a><a href="/quiz">AI risk assessment</a><a href="/about">About</a><a href="/brandbuddy">BrandBuddy</a>{BB_LEGAL if bb else ""}<a href="/sunnyside">SunnySide</a>{SS_LEGAL if ss else ""}</nav>
<p>&copy; 2026 Mavrom</p>
</footer>
{DIALOG}
{CAL}
{NOTIFY if bb and not social_dash.APP_STORE_URL else ""}
{"" if name == "quiz" or bb or ss else INVITE}
<script src="js/site.js?v={ver("js/site.js")}"></script>{chr(10) + f'<script src="js/sunny.js?v={ver("js/sunny.js")}"></script>' if name in ('sunnyside', 'sunnyside/index') else ""}
</body>
</html>
'''
    # A page in a folder (sunnyside/privacy) reaches the site's files one level up
    if '/' in name:
        out = re.sub(r'((?:src|href|poster)=")((?:assets|css|js)/)', r'\1../\2', out)
        (ROOT / name).parent.mkdir(exist_ok=True)
    (ROOT / (name + '.html')).write_text(curly(out), encoding='utf-8')

BB_LEGAL = ''.join(f'<a href="/brandbuddy-{k}">{v[1]}</a>' for k, v in brandbuddy_legal.PAGES.items())
SS_LEGAL = ''.join(f'<a href="/sunnyside/{k}">{v[1]}</a>' for k, v in sunnyside_legal.PAGES.items())
MENU = '<svg viewBox="0 0 24 24" width="28" height="28" aria-hidden="true"><path class="m-open" d="M3 6h18M3 12h18M3 18h18" stroke="currentColor" stroke-width="2"/><path class="m-close" d="M5 5l14 14M19 5L5 19" stroke="currentColor" stroke-width="2.2"/></svg>'
CHEVRON = '<svg viewBox="0 0 12 12" width="10" height="10" aria-hidden="true"><path d="M2.5 4.5 6 8l3.5-3.5" fill="none" stroke="currentColor" stroke-width="1.3"/></svg>'
CLOSE = '<svg viewBox="0 0 24 24" width="24" height="24" aria-hidden="true"><path d="M5 5l14 14M19 5L5 19" stroke="currentColor" stroke-width="2.5"/></svg>'

def quiz(h, source):
    return f'''<div class="qz" data-quiz="{source}">
<div class="qz-step">
<{h} class="qz-q">Is your job at risk?</{h}>
<p class="qz-sub">Get your free AI risk assessment.</p>
<button class="btn" type="button" data-qz-start>Start the assessment</button>
</div>
</div>'''

BOOK = '''<section class="band book" id="book">
<div><h2>Book a free discovery call</h2>
<p>A short call about your work. You'll leave knowing where to start.</p></div>
<div><a class="btn dark" href="#book" data-book="footer-cta">Book a free discovery call</a></div>
</section>'''

ABOUT_START = '''<section class="band book" id="book">
<div><h2>How to get started</h2>
<p>It starts with a free discovery call about your work and your week.</p>
<p>You'll leave knowing what to hand to AI first, and what to build your name on.</p></div>
<div><a class="btn dark" href="#book" data-book="about-start">Book a free discovery call</a></div>
</section>'''

DIALOG = f'''<dialog id="book-dialog" aria-labelledby="bk-title">
<button class="x" type="button" data-close aria-label="Close">{CLOSE}</button>
<div id="bk-body">
<h2 id="bk-title">Book a free discovery call</h2>
<p>Leave your details. We'll reach out to set a time.</p>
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
<div id="bk-done" hidden><h2 tabindex="-1">Thanks, <span id="bk-who"></span>.</h2><p>We'll reach out soon to set a time.</p><button class="btn" type="button" data-close>Close</button></div>
</dialog>'''

# BrandBuddy's buttons open this instead of Calendly: name and email for a launch note, sent to the same sheet as
# bookings (js/site.js), marked with the button it came from (brandbuddy-header, -menu, -creator) and the plan
NOTIFY = f'''<dialog id="notify-dialog" aria-labelledby="nt-title">
<button class="x" type="button" data-close aria-label="Close">{CLOSE}</button>
<span class="nt-lock"><img class="nt-logo" src="assets/brandbuddy/brandbuddy-wordmark-on-navy.svg" width="640" height="106" alt="BrandBuddy">{social_dash.BUDDY.replace('class="sd-buddy"', 'class="nt-buddy"')}</span>
<div id="nt-body">
<h2 id="nt-title">Join the waitlist.</h2>
<p>We'll email you the day BrandBuddy launches.</p>
<form id="notify-form" novalidate>
<label for="nt-name">Name</label><input id="nt-name" name="name" autocomplete="name" autocapitalize="words" autocorrect="off" spellcheck="false" enterkeyhint="next" maxlength="120" required>
<label for="nt-email">Email</label><input id="nt-email" name="email" type="email" inputmode="email" autocomplete="email" autocapitalize="off" autocorrect="off" spellcheck="false" enterkeyhint="send" maxlength="200" required>
<div class="hp" aria-hidden="true"><label for="nt-co">Company</label><input id="nt-co" name="company" tabindex="-1" autocomplete="off"></div>
<button class="btn" type="submit">Join the waitlist</button>
<p id="nt-status" role="status"></p>
</form>
</div>
<div id="nt-done" hidden><h2 tabindex="-1">Thanks, <span id="nt-who"></span>.</h2><p>You're on the waitlist. We'll email you the day BrandBuddy launches.</p><button class="btn" type="button" data-close>Close</button></div>
</dialog>'''

# Calendly scheduling, opened by every booking button (js/site.js loads the page inside on open)
CAL = f'''<dialog id="cal-dialog" aria-labelledby="cal-title">
<div class="cal-bar"><h2 id="cal-title">Book a free discovery call</h2><button class="x" type="button" data-close aria-label="Close">{CLOSE}</button></div>
<div class="cal-frame"><p class="cal-wait">Loading times</p></div>
</dialog>'''

# Invitation to the risk assessment, shown once per visit after 10 seconds (js/site.js)
INVITE = f'''<dialog id="quiz-invite" aria-labelledby="qi-title">
<button class="x" type="button" data-close aria-label="Close">{CLOSE}</button>
<h2 id="qi-title">Is your job at risk?</h2>
<p>Get your free AI risk assessment.</p>
<div class="qi-row"><a class="btn" href="/quiz?start=1&amp;from=invite" data-qz-link>Take the assessment</a><button class="qz-back" type="button" data-close>Not now</button></div>
</dialog>'''

page('index', 'Mavrom', "A future that still values you. Learn to use AI in the job you have.",
 'Home page of a company that helps working people stay valuable as AI changes jobs. Visitors take a short AI risk assessment about their work and get a risk score with first steps. Black, white and electric blue. Landing page, marketing website.',
f'''<section class="band hero" data-field>
<h1>A future that still values you.</h1>
<div><p>We work to build a world where technological advancement expands, rather than diminishes, humanity's ability to create value, provide for their families, and live a purposeful life.</p>
<a class="btn" href="#book" data-book="hero">Find your starting point</a></div>
</section>
{WEDGE}
<section class="band light what">
<h2>Make AI work for you, not instead of you.</h2>
<div><p>We look at your week and teach you to hand AI the routine work: drafts, notes, schedules, follow-ups.</p>
<p>What took an afternoon takes twenty minutes. You spend the time you save on the work you enjoy.</p>
<p>You do more and better work, and your team comes to you. Nobody replaces that person with software.</p></div>
</section>
<section class="band score-band" id="score" data-field>
<div><h2>Is your job at risk?</h2>
<p>Get your free AI risk assessment.</p></div>
<a class="btn" href="/quiz?start=1&amp;from=home" data-qz-link>Start the assessment</a>
</section>
<section class="band light how">
<h2>What it's like to be ready</h2>
<dl>
<div><dt>The next release is good news</dt><dd>A new AI announcement lands. Instead of dread, you ask what it lets you do next.</dd></div>
<div><dt>You're the one they ask</dt><dd>When your company decides what to do about AI, you help decide.</dd></div>
<div><dt>You have options</dt><dd>If things change where you are, your skills are wanted elsewhere.</dd></div>
<div><dt>You can make plans</dt><dd>The house, the kids, the next ten years. You can plan again.</dd></div>
</dl>
</section>
<section class="band story">
<p class="big">No one can promise a job for life. You can still be hard to lose.</p>
<div><p>Companies cut tasks first, then look at who only does those tasks. They fight to keep people with judgment, who get more done with new tools and whom everyone trusts.</p>
<p>You can become that person without starting over. Know which parts of your job are exposed, move your time to the parts that aren't, and keep doing it as things change.</p>
<p>That last part is why we're here. The tools will change next year. We'll be watching, so you always know your next move.</p></div>
</section>''')

page('about', 'About | Mavrom', 'A future that still values you. Our mission, our vision, what we do, and how to get started.',
 'About page of a company that helps working people stay valuable as AI changes jobs. Mission, vision, what it does, and how to start. Black, white and electric blue, large plain type.',
f'''<section class="band mission" data-field>
<h2 class="kicker">Our mission</h2>
<h1>Mavrom exists to protect people's ability to create value, find opportunity and shape their own future as technology changes the world.</h1>
</section>
{WEDGE}
<section class="band light believe">
<h2>Our vision</h2>
<div><p>We work to build a world where technological advancement expands, rather than diminishes, humanity's ability to create value, provide for their families, and live a purposeful life.</p>
<p>Technology should never cost people their agency, dignity or opportunity. Progress isn't measured by what technology can do, but by what people can do because of it.</p></div>
</section>
<section class="band how do">
<div><h2>What we do</h2>
<p class="lead">We teach working people to use AI in the job they have.</p></div>
<dl>
<div><dt>We start with your week</dt><dd>We sort your work: what AI can take off your plate, and what only you can do or want to keep.</dd></div>
<div><dt>We build it with you</dt><dd>Step by step, on your own tasks. No tech background needed.</dd></div>
<div><dt>You keep what we make</dt><dd>Every prompt and template we build is yours, plus a simple way to check AI's work.</dd></div>
<div><dt>We tell you the truth</dt><dd>If part of your job is exposed, we tell you while there's time to act, with a next step.</dd></div>
<div><dt>We stay with you</dt><dd>The tools keep changing. We keep watching, so you always know your next move.</dd></div>
</dl>
</section>''', band=ABOUT_START)
page('quiz', "Is your job at risk? | Mavrom", "A free two-minute AI risk assessment. Eight quick questions about your work, then your risk score and what to do about it.",
 'AI risk assessment landing page: answer eight short questions about your work, one at a time, and get a 0 to 100 score for how exposed the job is to AI, the hours of work AI could already do, and three first moves.',
f'''<section class="band qz-hero" data-field>
{quiz("h1", "quiz-page")}
</section>
{WEDGE}''')
page('start', 'Building a future that values you', "Worried AI is coming for your job? Learn to hand AI the routine parts of the job you already have, and keep the work only you can do.",
 'Landing page for a done-with-you program that helps working people add AI to the job they already have.',
 start.MAIN.replace('{WEDGE}', WEDGE).replace('{VSL}', vsl(VSL_URL)), band=start.BAND, cta=('#join', 'Get started'), noindex=True)
page('brandbuddy', 'BrandBuddy by Mavrom', "A fully automated content agency in your pocket.",
 'Product page for BrandBuddy, a video editing and posting hub by Mavrom, in early access, shown to content creators: their screens, features and the Creator plan. (social_dash.AGENCY turns on a second view for agency owners.)',
 social_dash.MAIN, band=social_dash.BAND, book=(social_dash.CTA, 'brandbuddy'), image='assets/brandbuddy/link-preview.jpg')
page('sunnyside', 'SunnySide: weather with personality | Mavrom', "Meet Sunny, the weather app's sun who dresses for the sky. SunnySide is Mavrom's iPhone weather app. Coming soon to iPhone.",
 'Product page for SunnySide, an iPhone weather app by Mavrom in early testing: Sunny the mascot, real screens, and coming soon to iPhone.',
 sunnyside.MAIN, band=sunnyside.BAND, image='assets/sunnyside/link-preview.jpg')
# The same page again at sunnyside/index.html: the privacy and support pages live in a sunnyside/ folder, and this way
# /sunnyside shows the page whether the host serves sunnyside.html or the folder's index for it
page('sunnyside/index', 'SunnySide: weather with personality | Mavrom', "Meet Sunny, the weather app's sun who dresses for the sky. SunnySide is Mavrom's iPhone weather app. Coming soon to iPhone.",
 'Product page for SunnySide, an iPhone weather app by Mavrom in early testing: Sunny the mascot, real screens, and coming soon to iPhone.',
 sunnyside.MAIN, band=sunnyside.BAND, image='assets/sunnyside/link-preview.jpg')
# SunnySide's Privacy Policy and Support page, word for word (sunnyside_legal.py), at mavrom.com/sunnyside/privacy and /support
for k, (t, _, d) in sunnyside_legal.PAGES.items():
    page(f'sunnyside/{k}', t, d, f'SunnySide {k} page: the text as written, nothing else.',
         f'<section class="band lg"><div class="lg-in">\n{sunnyside_legal.render(k)}\n</div></section>', band='')
# The app was called LookUp until January 2027: its old address forwards to the new one, keeping anything after the path.
pathlib.Path('lookup.html').write_text('''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>SunnySide | Mavrom</title>
<meta name="robots" content="noindex">
<link rel="canonical" href="https://mavrom.com/sunnyside">
<meta http-equiv="refresh" content="0; url=/sunnyside">
<script>location.replace("/sunnyside" + location.search + location.hash)</script>
</head>
<body><p>LookUp is now SunnySide: <a href="/sunnyside">mavrom.com/sunnyside</a></p></body>
</html>
''')
# BrandBuddy's Privacy Policy, Terms of Service and Support, word for word (brandbuddy_legal.py), at /brandbuddy-privacy, -terms and -support
for k, (t, _, d) in brandbuddy_legal.PAGES.items():
    page(f'brandbuddy-{k}', t, d, f'BrandBuddy {k} page: the text as written, nothing else.',
         f'<section class="band lg"><div class="lg-in">\n{brandbuddy_legal.render(k)}\n</div></section>', band='', book=(social_dash.CTA, 'brandbuddy'))
# Old addresses: /dash and /social-dash forward to /brandbuddy and keep ?for= (and any #anchor)
for old in ('dash', 'social-dash'):
    (ROOT / f'{old}.html').write_text('''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>BrandBuddy by Mavrom</title>
<meta name="robots" content="noindex">
<link rel="canonical" href="https://mavrom.com/brandbuddy">
<script>location.replace("/brandbuddy" + location.search + location.hash)</script>
<meta http-equiv="refresh" content="0; url=/brandbuddy">
</head>
<body>
<p><a href="/brandbuddy">BrandBuddy is now at mavrom.com/brandbuddy</a></p>
</body>
</html>
''', encoding='utf-8')
print('built')
