"""Copy for mavrom.com/social-dash. Social Dash is in early access: never say it is live, list a price,
or claim the AI edit works today. Laptop screenshots use made-up demo data. Phone screenshots are real:
Matt's own white-labeled instance (The Matt Graham Podcast), with the iOS status bar cleaned off."""

IMG = 'assets/social-dash/'
CTA = 'Request early access'


def browser(name, alt, sizes, lazy=True):
    load = ' loading="lazy"' if lazy else ' fetchpriority="high"'
    return (f'<div class="sd-browser"><div class="sd-bar" aria-hidden="true"><i></i><i></i><i></i></div>'
            f'<img src="{IMG}sd-{name}-1000.webp" srcset="{IMG}sd-{name}-1000.webp 1000w, {IMG}sd-{name}-2000.webp 2000w" '
            f'sizes="{sizes}" width="2000" height="1250" alt="{alt}"{load} decoding="async"></div>')


# An iPhone: the full 19.5:9 screen, edge to edge, with the Dynamic Island drawn on top (css .sd-screen::after)
def phone(name, alt, lazy=True):
    load = ' loading="lazy"' if lazy else ''
    return (f'<div class="sd-phone"><div class="sd-screen"><img src="{IMG}sd-p-{name}.webp" width="600" height="1304" '
            f'alt="{alt}"{load} decoding="async"></div></div>')


FLOW = [
    ('Drop', 'Your client drops raw videos into their portal, with a note for the editor.'),
    ('AI edit', 'An AI editor cuts each video to the note.'),
    ('Team review', 'Your team approves the cut, or sends it back with a note.'),
    ('Client approval', 'Your client watches it, then approves it or asks for changes.'),
    ('Post', 'Approved videos post to each social account at the times you set.'),
    ('Chat', 'Each client has one thread with your team, start to finish.'),
]

FEATURES = [
    ('Client portal', 'Clients drop in several videos at once, each with its own notes.'),
    ('Review player', 'Clients watch each cut, approve it or ask for changes, and see every version.'),
    ('Team Review', 'Approve, reject or revise each cut, trim it or fix its captions, one video after the next.'),
    ('Clients tab', "Every client's pipeline at a glance, with unread messages counted."),
    ('Chat per client', 'One thread per client, shared by your whole team.'),
    ('Posting and scheduling', 'Approved videos post to Instagram, TikTok, YouTube and Facebook on a schedule, including trial reels.'),
    ('Analytics', 'Views and followers gained on each account, month by month.'),
    ('Your branding', 'Six looks, your own accent color, light or dark, with a live preview.'),
    ('Works on phones', 'Use it on any phone, and add it to the home screen like an app.'),
    ('Private by client', 'Each client sees only their own videos.'),
]

ALSO = ['Monthly branded PDF reports', 'Team roles']

flow = ''.join(f'<li><h3>{t}</h3><p>{d}</p></li>' for t, d in FLOW)
features = ''.join(f'<div><dt>{t}</dt><dd>{d}</dd></div>' for t, d in FEATURES)
also = ''.join(f'<li>{a}</li>' for a in ALSO)

MAIN = f'''<section class="band sd-hero">
<div class="sd-intro">
<p class="sd-pill">Early access</p>
<div class="sd-lock"><img src="{IMG}sd-wordmark.webp" width="720" height="205" alt="Social Dash"><span class="sd-byline">by <img class="sd-mark" src="assets/mavrom-logo-white.webp" width="480" height="76" alt="Mavrom"></span></div>
<h1>Client videos, edited and approved under your name.</h1>
<p>A white-label video editing hub for agencies. Clients send raw videos to your own branded portal, an AI editor cuts them, your team and your client approve, and they post on schedule.</p>
<div class="sd-go"><a class="btn" href="#access" data-book="social-dash-hero">{CTA}</a><a class="sd-more" href="#how">See how it works</a></div>
</div>
<div class="sd-stage">
{browser("review-matt", "Social Dash on a laptop: the team Review screen playing Matt Graham's video, with his notes and Approve and Revise buttons", "(max-width: 760px) 92vw, (max-width: 1240px) 52vw, 640px", lazy=False)}
{phone("review", "Social Dash on a phone, white-labeled for The Matt Graham Podcast: Review, with Matt's video full screen, its captions, and Approve, Reject, Revise, Trim and Caption", lazy=False)}
</div>
</section>
<section class="band sd-brand" id="white-label">
<div>
<p class="kicker">White label</p>
<h2>Your name on everything. Clients never see ours.</h2>
<p>Add your agency's name, logo, app icon and colors. Your portal, review player, chat and reports all carry your brand.</p>
<ul class="sd-list">
<li>Six ready-made looks, or your own accent color</li>
<li>Light, dark, or follow the phone</li>
<li>A live preview before you save</li>
<li>Clients add your portal to their home screen, with your icon</li>
</ul>
</div>
<figure>{browser("branding", "Settings, Branding: a demo agency called Joe's Agency, with its own logo, an orange look and the live preview applied to the whole app", "(max-width: 760px) 92vw, (max-width: 1240px) 54vw, 680px")}
<figcaption>Settings, Branding. The whole app takes on the agency's look as you choose it.</figcaption></figure>
</section>
<section class="band sd-how" id="how">
<h2>How a video moves</h2>
<ol class="sd-flow">{flow}</ol>
</section>
<section class="band sd-screens" id="screens">
<div class="sd-head"><h2>On the desk and on the phone</h2>
<p>Your team works from a browser. Clients can use any device.</p></div>
<div class="sd-desk">
<figure class="wide">{browser("portal", "The client portal on a laptop: a drop zone for videos, a notes field, and the client's videos grouped by stage", "(max-width: 960px) 92vw, (max-width: 1240px) 56vw, 740px")}
<figcaption><strong>Client portal.</strong> Drop in videos and notes, and follow each one.</figcaption></figure>
<figure>{browser("player", "The client review player on a laptop: a cut playing, with its notes, version history, Approve and Request changes", "(max-width: 760px) 92vw, (max-width: 960px) 45vw, (max-width: 1240px) 36vw, 470px")}
<figcaption><strong>Client review.</strong> Approve, or request changes with a note.</figcaption></figure>
<figure>{browser("clients", "The Clients tab on a laptop: each client with videos to review, in editing and approved, and unread messages", "(max-width: 760px) 92vw, (max-width: 960px) 45vw, (max-width: 1240px) 36vw, 470px")}
<figcaption><strong>Clients.</strong> Every client's pipeline and unread messages.</figcaption></figure>
</div>
<div class="sd-phones">
<figure>{phone("review", "Review on a phone: Matt's video full screen, its captions, and Approve, Reject, Revise, Trim and Caption")}<figcaption><strong>Review</strong></figcaption></figure>
<figure>{phone("schedule", "Schedule on a phone: posting on, with trial reels set for Instagram, TikTok, YouTube and Facebook at set times")}<figcaption><strong>Schedule</strong></figcaption></figure>
<figure>{phone("accounts", "Accounts on a phone: each social account with its stats and settings, and views and followers gained this month")}<figcaption><strong>Accounts</strong></figcaption></figure>
</div>
<p class="sd-note">White-labeled for The Matt Graham Podcast.</p>
</section>
<section class="band sd-feat" id="features">
<h2>What's in it</h2>
<dl>{features}</dl>
<div class="sd-also"><h3>Also in the hub</h3><ul>{also}</ul></div>
</section>'''

BAND = f'''<section class="band sd-cta" id="access">
<div><p class="kicker">Early access</p>
<h2>Want it for your agency?</h2>
<p>Social Dash isn't open to the public yet. Tell us about your agency and we'll walk you through it.</p></div>
<div><a class="btn" href="#access" data-book="social-dash">{CTA}</a></div>
<p class="sd-by">Powered by <img class="sd-mark" src="assets/mavrom-logo-navy.webp" width="480" height="76" alt="Mavrom"></p>
</section>'''
