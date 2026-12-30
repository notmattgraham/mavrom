"""Copy for mavrom.com/social-dash. Social Dash is in early access: never say it is live or open a checkout.
Prices are Matt's planned prices, shown as planned. Laptop screenshots use made-up demo data. Phone screenshots are real:
Matt's own white-labeled instance (The Matt Graham Podcast), with the iOS status bar cleaned off. The record
shots (sd-p-record-*) are the real in-app recorder, built but not yet deployed: fine under Early access."""

IMG = 'assets/social-dash/'
CTA = 'Request early access'
TAGLINE = 'A fully automated content agency in your pocket.'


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


# Two views of one page: ?for=creator (the default) and ?for=agency. Elements marked data-for show in one
# view only (css: html[data-sd-for]); js/site.js swaps them with a short fade and keeps the URL in step.
# Only real screens appear. Where a real screenshot doesn't exist yet, the page says it in words and shows nothing.
PICK = '''<div class="sd-pick" role="group" aria-label="Show Social Dash for">
<a href="?for=creator" data-sd-pick="creator">I'm a content creator</a><a href="?for=agency" data-sd-pick="agency">I'm an agency owner</a>
</div>'''
# Runs before the page paints, so a link to ?for=agency never flashes the creator view first
EARLY = "<script>if(/[?&]for=agency\\b/.test(location.search))document.documentElement.dataset.sdFor='agency'</script>"


def rail(steps):
    return '<ol class="sd-flow">' + ''.join(f'<li><h3>{t}</h3><p>{d}</p></li>' for t, d in steps) + '</ol>'


def feats(items, also):
    return ('<dl>' + ''.join(f'<div><dt>{t}</dt><dd>{d}</dd></div>' for t, d in items) + '</dl>'
            '<div class="sd-also"><h3>Also in the hub</h3><ul>' + ''.join(f'<li>{a}</li>' for a in also) + '</ul></div>')


C_FLOW = [
    ('Record it', 'Record right in the app. Or upload from your camera roll.'),
    ('Edit', 'Tap Use video and it goes to editing. Social Dash edits it for you.'),
    ('Approve', 'Watch the cut. Approve it, or send it back with a note.'),
    ('Post', 'Approved videos post to each account at the times you set.'),
    ('Track', 'See the views and followers each account gains.'),
]
A_FLOW = [
    ('Send', 'Your client records or uploads raw footage in their portal, with a note.'),
    ('Edit', 'Each video is edited to the note.'),
    ('Team review', 'Your team approves the cut, or sends it back.'),
    ('Client approval', 'Your client approves it, or asks for changes.'),
    ('Post', 'Approved videos post to the client\'s accounts on schedule.'),
]
C_FEAT = [
    ('Record in the app', 'Record right in the app, or upload from your camera roll.'),
    ('Edited for you', 'Each video comes back edited, ready for you to review.'),
    ('Nothing posts without you', 'Approve, reject or revise each cut. Trim it or fix its captions first.'),
    ('Scheduling', 'Approved videos post to Instagram, TikTok, YouTube and Facebook on a schedule, including trial reels.'),
    ('Analytics', 'Views and followers gained on each account, month by month.'),
    ('Accounts', 'Every social account in one place, with its stats and settings.'),
]
A_FEAT = [
    ('Your own branded app', 'Your name, logo, icon and colors. Clients never see ours.'),
    ('A portal for each client', 'Each client gets a private portal and sees only their own videos.'),
    ('One client list', "Every client's videos and unread messages, in one place."),
    ('Clients send you everything', 'Clients record or upload raw footage from their phone, right in their portal, with notes for your editor.'),
    ('Chat in the app', 'Each client talks to your team in their portal, not over email.'),
    ('Two approvals', 'Your team signs off first. Then your client approves.'),
    ('Posting and scheduling', "Approved videos post to each client's Instagram, TikTok, YouTube and Facebook on schedule."),
    ('Analytics', "Views and followers gained on each client's accounts, month by month."),
]
PLANS = [
    ('creator', 'Creator', '49', 'For one creator.',
     ['Record in the app', 'Edited for you', 'You approve every post', 'Scheduling to every account', 'Analytics']),
    ('agency', 'Agency', '399', 'For an agency and its clients.',
     ['Your own white-labeled app', 'A portal for each client', 'Client recording, uploads and chat', 'Team review and client approval',
      'Scheduling and analytics per client']),
]
plans = ''.join(
    f'<div class="sd-plan" data-plan="{k}"><h3>{n}</h3><p class="sd-for">{who}</p>'
    f'<p class="sd-price"><span>${p}</span>/month</p><ul>' + ''.join(f'<li>{i}</li>' for i in items) + '</ul>'
    f'<a class="btn" href="#access" data-book="social-dash-plan-{k}">{CTA}</a></div>'
    for k, n, p, who, items in PLANS)

MAIN = f'''<section class="band sd-hero">{EARLY}
<div class="sd-intro">
<p class="sd-pill">Early access</p>
<div class="sd-lock"><img src="{IMG}sd-wordmark.webp" width="720" height="205" alt="Social Dash"><span class="sd-byline">by <img class="sd-mark" src="assets/mavrom-logo-white.webp" width="480" height="76" alt="Mavrom"></span></div>
<h1>{TAGLINE}</h1>
{PICK}
<div class="sd-v" data-for="creator">
<h2>Record it. Approve&nbsp;it. It&nbsp;posts.</h2>
<p>Record right in the app, or upload from your camera roll. Social Dash edits each video for you. Nothing posts until you approve it, then it goes out to every account on your schedule.</p>
<div class="sd-go"><a class="btn" href="#access" data-book="social-dash-hero-creator">{CTA}</a><a class="sd-more" href="#how">See how it works</a></div>
</div>
<div class="sd-v" data-for="agency">
<h2>Client videos, edited and approved under your name.</h2>
<p>Give each client their own branded portal. They record or upload raw footage from their phone and chat with your team there. Your team and your client approve each video, and it posts on schedule.</p>
<div class="sd-go"><a class="btn" href="#access" data-book="social-dash-hero-agency">{CTA}</a><a class="sd-more" href="#how-agency">See how it works</a></div>
</div>
</div>
<div class="sd-stage sd-v" data-for="creator">
{browser("review-matt", "Social Dash on a laptop: Review, playing Matt Graham's video, with his notes and Approve and Revise buttons", "(max-width: 760px) 92vw, (max-width: 1240px) 52vw, 640px", lazy=False)}
{phone("review", "Social Dash on a phone, white-labeled for The Matt Graham Podcast: Review, with Matt's video full screen, its captions, and Approve, Reject, Revise, Trim and Caption", lazy=False)}
</div>
<div class="sd-stage sd-v" data-for="agency">
{browser("clients", "Social Dash on a laptop: the Clients list, each client with videos to review, in editing and approved, and unread messages", "(max-width: 760px) 92vw, (max-width: 1240px) 52vw, 640px")}
{phone("record-entry", "The client portal on a phone: Record and Upload buttons, a notes field for the editor, and the client's videos by stage")}
</div>
</section>
<section class="band sd-brand sd-v" data-for="agency" id="white-label">
<div>
<p class="kicker">White label</p>
<h2>Your name on everything. Clients never see ours.</h2>
<p>Add your agency's name, logo, app icon and colors. The portal, review player, chat and reports all carry your brand.</p>
<ul class="sd-list">
<li>Six ready-made looks, or your own accent color</li>
<li>Light, dark, or follow the phone</li>
<li>A live preview before you save</li>
<li>Clients add your portal to their home screen, with your icon</li>
</ul>
</div>
<figure>{browser("branding", "Settings, Branding: a demo agency called Joe's Agency, with its own logo, an orange look and the live preview applied to the whole app", "(max-width: 760px) 92vw, (max-width: 1240px) 54vw, 680px")}
<figcaption>Settings, Branding. The whole app takes on your look as you choose it.</figcaption></figure>
</section>
<section class="band sd-side sd-rec sd-v" data-for="creator" id="record">
<div class="sd-head"><h2>Record it right in the app</h2>
<p>Tap Record, film, then tap Use video. It goes straight to editing.</p></div>
<div class="sd-phones">
<figure>{phone("record-entry", "Videos on a phone: Record and Upload buttons, a notes field for the editor, and Matt's videos by stage")}<figcaption><strong>Record or upload</strong></figcaption></figure>
<figure>{phone("record-recording", "The in-app camera on a phone, recording Matt Graham at his podcast mic, 0:05 on the timer")}<figcaption><strong>Recording</strong></figcaption></figure>
<figure>{phone("record-review", "The take on a phone after recording, with Retake and Use video buttons")}<figcaption><strong>Use video</strong></figcaption></figure>
</div>
</section>
<section class="band sd-how sd-v" data-for="creator" id="how">
<h2>How a video moves</h2>
{rail(C_FLOW)}
</section>
<section class="band sd-screens sd-v" data-for="creator">
<div class="sd-head"><h2>Your phone does the work</h2>
<p>Review, schedule and track from anywhere.</p></div>
<div class="sd-phones">
<figure>{phone("review", "Review on a phone: Matt's video full screen, its captions, and Approve, Reject, Revise, Trim and Caption")}<figcaption><strong>Review</strong></figcaption></figure>
<figure>{phone("schedule", "Schedule on a phone: posting on, with trial reels set for Instagram, TikTok, YouTube and Facebook at set times")}<figcaption><strong>Schedule</strong></figcaption></figure>
<figure>{phone("accounts", "Accounts on a phone: each social account with its stats and settings, and views and followers gained this month")}<figcaption><strong>Accounts</strong></figcaption></figure>
</div>
<p class="sd-note">Matt Graham's own Social Dash, for The Matt Graham Podcast.</p>
</section>
<section class="band sd-screens sd-v" data-for="agency" id="backend">
<div class="sd-head"><h2>Your agency's backend</h2>
<p>Every client in one list. Open one to see their videos, chat and setup.</p></div>
<div class="sd-desk two">
<figure>{browser("client", "One client, Northside Fitness, open on a laptop: Videos, Chat and Setup tabs, a drop zone, and each video by stage", "(max-width: 760px) 92vw, (max-width: 1240px) 46vw, 600px")}
<figcaption><strong>One client.</strong> Their videos, chat and setup.</figcaption></figure>
<figure>{browser("review-matt", "Review on a laptop: a cut playing, with the client's notes and Approve and Revise buttons", "(max-width: 760px) 92vw, (max-width: 1240px) 46vw, 600px")}
<figcaption><strong>Team review.</strong> Approve or revise each cut before your client sees it.</figcaption></figure>
</div>
</section>
<section class="band sd-side sd-v" data-for="agency" id="client">
<div class="sd-head"><h2>What your client sees</h2>
<p>A private portal with your name on it. Nothing else.</p></div>
<div class="sd-desk">
<figure class="wide">{browser("portal", "The client portal on a laptop: a drop zone for raw videos, a notes field, and the client's videos grouped by stage", "(max-width: 960px) 92vw, (max-width: 1240px) 56vw, 740px")}
<figcaption><strong>Send footage.</strong> Clients record or upload raw videos, with notes for your editor.</figcaption></figure>
<figure>{browser("player", "The client review player on a laptop: a cut playing, with its notes, version history, Approve and Request changes", "(max-width: 760px) 92vw, (max-width: 960px) 45vw, (max-width: 1240px) 36vw, 470px")}
<figcaption><strong>Approve.</strong> Approve each cut, or ask for changes.</figcaption></figure>
<figure>{browser("chat", "Client chat on a laptop: the client and the agency's editor talking about a video, in the client's portal", "(max-width: 760px) 92vw, (max-width: 960px) 45vw, (max-width: 1240px) 36vw, 470px")}
<figcaption><strong>Chat.</strong> One thread with your team, inside the app.</figcaption></figure>
</div>
</section>
<section class="band sd-how sd-v" data-for="agency" id="how-agency">
<h2>How a video moves</h2>
{rail(A_FLOW)}
</section>
<section class="band sd-feat" id="features">
<h2>What's in it</h2>
<div class="sd-v" data-for="creator">{feats(C_FEAT, ['Works on any phone', 'Monthly PDF reports'])}</div>
<div class="sd-v" data-for="agency">{feats(A_FEAT, ['Team roles', 'Monthly branded PDF reports', 'Works on any phone'])}</div>
</section>
<section class="band sd-pricing" id="pricing">
<div class="sd-head"><h2>Pricing</h2>
<p>Social Dash isn't open to the public yet. These are the planned prices.</p></div>
<div class="sd-plans">{plans}</div>
</section>'''

BAND = f'''<section class="band sd-cta" id="access">
<div><p class="kicker">Early access</p>
<h2 class="sd-v" data-for="creator">Want it for your channel?</h2>
<h2 class="sd-v" data-for="agency">Want it for your agency?</h2>
<p class="sd-v" data-for="creator">Social Dash isn't open to the public yet. Tell us what you make and we'll walk you through it.</p>
<p class="sd-v" data-for="agency">Social Dash isn't open to the public yet. Tell us about your agency and we'll walk you through it.</p></div>
<div><a class="btn" href="#access" data-book="social-dash">{CTA}</a></div>
<p class="sd-by">Powered by <img class="sd-mark" src="assets/mavrom-logo-navy.webp" width="480" height="76" alt="Mavrom"></p>
</section>'''
