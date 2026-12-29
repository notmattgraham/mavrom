#!/usr/bin/env python3
"""Builds index.html, learn.html and about.html. Run: python3 build.py"""
import re, html, pathlib
from lessons import LESSONS
from jobs import DAYS, PAYOFF, SHORT
ROOT = pathlib.Path(__file__).parent
esc = html.escape
WEDGE = '<svg class="wedge" viewBox="0 0 657 22" preserveAspectRatio="none" aria-hidden="true"><path d="M0 22 23 0H657z"/></svg>'

def marks(s):
    n = [0]
    def f(m):
        n[0] += 1
        return '<mark>%s<sup>%d</sup></mark>' % (m.group(1), n[0])
    return re.sub(r'\[\[(.+?)\]\]', f, s)

def desk(l, h='h3'):
    raw = '\n'.join(esc(x, quote=False) for x in l['raw'])
    checks = ''.join('<li>%s</li>' % c for c in l['checks'])
    return f'''<div class="desk">
<section class="raw"><{h}>{l["raw_label"]}</{h}><p class="notes">{raw}</p></section>
<section class="sheet"><{h}>{l["out_label"]}</{h}><div class="doc">{marks(l["out"])}</div></section>
<section class="checks"><{h}>Before you send it</{h}><ol>{checks}</ol></section>
</div>'''

def curly(doc):
    # Typographic quotes in visible text only, never inside tags
    def text(t):
        t = re.sub(r"(?<=\w)'(?=\w)", '\u2019', t)
        t = re.sub(r'(^|[\s(])"', '\\1\u201c', t)
        return t.replace('"', '\u201d')
    return ''.join(p if p.startswith('<') else text(p) for p in re.split(r'(<[^>]+>)', doc))

def page(name, title, desc, search, main):
    cur = lambda n: ' aria-current="page"' if n == name else ''
    out = f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>{title}</title>
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="description" content="{desc}">
<meta name="theme-color" content="#000000">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:type" content="website">
<link rel="icon" href="assets/favicon.svg" type="image/svg+xml">
<link rel="stylesheet" href="css/style.css">
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header class="band top">
<a class="logo" href="index.html"><img src="assets/mavrom-logo.png" width="912" height="209" alt="MAVROM home"></a>
<nav aria-label="Main"><a href="learn.html"{cur("learn")}>Get ahead</a><a href="about.html"{cur("about")}>About</a><a class="btn" href="#signup">Get started</a></nav>
</header>
<main id="main">
{main}
{SIGNUP}
</main>
<footer class="band foot">
<img src="assets/mavrom-logo.png" width="912" height="209" alt="MAVROM">
<p class="tag">A future that still values you.</p>
<nav aria-label="Footer"><a href="index.html">Home</a><a href="learn.html">Get ahead</a><a href="about.html">About</a></nav>
<p>&copy; 2026 MAVROM</p>
</footer>
<script src="js/site.js"></script>
</body>
</html>
'''
    (ROOT / (name + '.html')).write_text(curly(out), encoding='utf-8')

SIGNUP = f'''<section class="band signup" id="signup">
<div><h2>Get ahead of it</h2>
<p>Send us a few lines about your job. We'll reply with where we'd start.</p></div>
<form id="signup-form" novalidate>
<label for="su-email">Email</label><input id="su-email" name="email" type="email" autocomplete="email" required>
<label for="su-work">What do you do?</label><textarea id="su-work" name="work" rows="3" maxlength="600" required></textarea>
<button class="btn dark" type="submit">Get started</button>
<p id="su-status" role="status"></p>
</form>
</section>'''

days = ''.join(f'<div><dt>"{a}"</dt><dd>{b}</dd></div>' for a, b in DAYS)

page('index', 'MAVROM', "A future that still values you. We teach you to use AI in the job you have, so you stay the one your company can't do without.",
 'Home page of a company that helps working people stay valuable as AI changes jobs. Visitors describe their own work in a sentence or two, and see examples of first steps for very different jobs. Black, white and electric blue. Landing page, marketing website.',
f'''<section class="band hero">
<h1>A future that still values you.</h1>
<div><p>AI is changing what people get paid for. We teach you to use it in the job you already have, so you're the person your company can't do without.</p>
<a class="btn" href="#day">Find your starting point</a></div>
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
<p>That last part is why we're here. The tools will be different next year. We'll be watching, so you always know your next move.</p>
<a class="btn" href="learn.html">Make your first move</a></div>
</section>''')

idx = ''.join(f'<a href="#{l["id"]}">{SHORT[l["id"]]}</a>' for l in LESSONS)
arts = ''.join(f'''<article id="{l["id"]}">
<h2>{l["title"]}</h2><p class="payoff">{PAYOFF[l["id"]]}</p>
{desk(l)}
<div class="more2"><section class="brief"><div><h3>What to tell the AI</h3><button type="button" class="copy" data-copy="b-{l["id"]}">Copy</button></div><pre id="b-{l["id"]}">{esc(l["brief"], quote=False)}</pre></section>
<section class="keep"><h3>Why they need you</h3><p>{l["keep"]}</p></section></div>
</article>''' for l in LESSONS)
page('learn', 'Get ahead | MAVROM', 'Practical moves that make you harder to replace, worked through from start to finish.',
 'Practical moves for staying valuable at work as AI changes jobs. Each shows rough notes, the AI result with risky parts marked, instructions to copy and the judgment left to the person. Guide, how-to library.',
f'''<section class="band lede">
<h1>Become harder to replace</h1>
<div><p>Here are eight everyday jobs, done start to finish. Yours may look nothing like these. The approach carries over: AI does the routine part, and you own the part it can't.</p>
<p>Any AI assistant will do. Take out private details first, and find out what your employer allows.</p></div>
</section>
{WEDGE}
<nav class="band jump" aria-label="On this page">{idx}</nav>
<div class="band lessons">{arts}<p class="fine">People and figures in these samples are made up. AI answers vary, so yours will read differently.</p></div>''')

page('about', 'About | MAVROM', 'A future that still values you. Why MAVROM exists, and what you can count on from us.',
 'About page of a company that helps working people stay valuable as AI changes jobs. Explains why it exists and what it promises. Black, white and electric blue, large plain type. Company story, mission page.',
f'''<section class="band lede">
<h1>You belong in what comes next</h1>
<div><p>You spent years getting good at something. A new piece of software shouldn't be able to take that from you overnight.</p></div>
</section>
{WEDGE}
<section class="band light story">
<p class="big">The real worry isn't the job. It's whether you can still provide.</p>
<div><p>Every week there's another story about AI and jobs, and almost none of them say what it means for yours. So you lie awake doing the math: the mortgage, the kids, retirement, how long you'd last if the work dried up.</p>
<p>AI isn't going back in the box. Fighting it won't work, and ignoring it is how people fall behind, passed by the coworker who learned it first or the competitor who moved faster.</p>
<p>The safest place to be is out in front. We cut through the noise and teach you to use AI in the job you already have, so you're the one leading the change at work, not the one it leaves behind.</p></div>
</section>
<section class="band how">
<h2>What you can count on</h2>
<dl>
<div><dt>The truth</dt><dd>If part of your job is in trouble, we'll tell you while there's time to act.</dd></div>
<div><dt>A next step</dt><dd>We won't hand you bad news without something you can do about it.</dd></div>
<div><dt>Respect for what you know</dt><dd>Your experience is the advantage. We build on it.</dd></div>
<div><dt>The long view</dt><dd>This won't settle down in a year. We'll still be working on it with you.</dd></div>
</dl>
</section>''')
print('built')
