"""Copy for mavrom.com/brandbuddy (the old /dash and /social-dash redirect here). BrandBuddy is in early access: never say it is live or open a checkout.
Prices are Matt's planned prices, shown as planned. Every screenshot is a real screen of the app. Laptop shots use
demo data (Northside Fitness, Joe's Coffee). Phone shots are the iPhone app with demo data (30 Dec 2026): Matt's face and
clips are real, every number, handle (@thecreatorlab) and commenter is made up. Raw PNGs live, untracked, in
assets/brandbuddy/source/screens-demo/. Never use the older assets/brandbuddy/source/screens/phone-community.png: it
carries real commenters' names."""

IMG = 'assets/social-dash/'


# Each image link carries a short hash of the file, so a retaken screenshot under the same name shows at once
def v(name):
    import hashlib, pathlib
    return f"{IMG}{name}?v={hashlib.sha1((pathlib.Path(__file__).parent / IMG / name).read_bytes()).hexdigest()[:8]}"
# The agency owner view (toggle, agency sections, Agency plan) is off for now: the page shows the creator view only.
# Set True to bring back the toggle and ?for=agency.
AGENCY = False
# Apple's official "Download on the App Store" badge (black, US English), as downloaded from Apple's marketing tools.
# Never redraw or alter it. BrandBuddy went live in the App Store on 2027-01-02: with APP_STORE_URL set, the badge shows
# in the hero and every other button (header, menu, pricing) is Download the app, linking to the App Store page.
# With APP_STORE_URL empty, the page goes back to Join the waitlist buttons and the waitlist pop-up (build.py NOTIFY).
APP_STORE_URL = 'https://apps.apple.com/us/app/brandbuddy-content-automated/id6854719158'
CTA = 'Download the app' if APP_STORE_URL else 'Join the waitlist'
_badge = '<img class="sd-store" src="assets/brandbuddy/app-store-badge.svg" width="120" height="40" alt="Download on the App Store">'
STORE = f'<a class="sd-store-link" href="{APP_STORE_URL}">{_badge}</a>' if APP_STORE_URL else None
WAIT_BTN = lambda where: f'<a class="btn sd-wait" href="#pricing" data-book="brandbuddy-{where}">{CTA}</a>'


def browser(name, alt, sizes, lazy=True):
    load = ' loading="lazy"' if lazy else ' fetchpriority="high"'
    return (f'<div class="sd-browser"><div class="sd-bar" aria-hidden="true"><i></i><i></i><i></i></div>'
            f'<img src="{v(f"sd-{name}-1000.webp")}" srcset="{v(f"sd-{name}-1000.webp")} 1000w, {v(f"sd-{name}-2000.webp")} 2000w" '
            f'sizes="{sizes}" width="2000" height="1250" alt="{alt}"{load} decoding="async"></div>')


# An iPhone: the full 19.5:9 screen, edge to edge, with the Dynamic Island drawn on top (css .sd-screen::after)
def phone(name, alt, lazy=True):
    load = ' loading="lazy"' if lazy else ''
    return (f'<div class="sd-phone"><div class="sd-screen"><img src="{v(f"sd-p-{name}.webp")}" width="600" height="1304" '
            f'alt="{alt}"{load} decoding="async"></div></div>')


# The Buddy of the logo, drawn on its own (the wordmark file has no icon) so it can hop off: js/site.js lifts a copy
# of it and zig-zags it down the page's section dividers as it scrolls. Same shape as the splash Buddy (INTRO).
BUDDY = ('<svg class="sd-buddy" viewBox="0 0 90 104" aria-hidden="true"><g class="bb-rig">'
         '<path class="bb-body" fill="#79C4FD" transform="translate(1 1)" d="M3 20A18 18 0 0 1 21 2H59C72.255 2 83 12.745 83 26C83 33.167 79.858 39.6 74.88 44C79.858 48.4 83 54.833 83 62C83 75.255 72.255 86 59 86H30Q28 86 26.4 87.2L9.4 99.95A4 4 0 0 1 3 96.75Z"/>'
         '<g class="bb-face"><rect class="bb-eye" x="26" y="23" width="10" height="21" rx="5" fill="#00102B"/><rect class="bb-eye" x="50" y="23" width="10" height="21" rx="5" fill="#00102B"/></g>'
         '<path class="bb-smile" d="M24.67 57A22 22 0 0 0 61.33 57" fill="none" stroke="#00102B" stroke-width="10" stroke-linecap="round">'
         '<animate attributeName="d" begin="indefinite" dur="0.6s" values="M24.67 57A22 22 0 0 0 61.33 57;M19.82 51.87A25 25 0 0 0 66.18 51.87;M19.82 51.87A25 25 0 0 0 66.18 51.87;M24.67 57A22 22 0 0 0 61.33 57" keyTimes="0;.3;.7;1"/></path>'
         '</g></svg>')

# The hero demo: one iPhone spins in beside the headline, then plays the app's real screens in order, from
# recording to posting to tracking (js/site.js runs it). Mobile only for now: the desktop app comes later. Each frame is a
# real screenshot; a real screen recording of the app can replace them later. Never AI-generated app footage.
# The hero phone plays one video of the whole flow (record, send, editing, review, report, schedule, home,
# comments), cut from BrandBuddy's demo-data screen recordings by tools/make_demo_video.py, on a seamless loop.
# The chips jump to a moment in it: their start times are what that script prints.
DEMO_CHIPS = [('Record', 0.0), ('Review', 10.3), ('Post', 21.9), ('Track', 23.6)]
DEMO_ALT = ("BrandBuddy in use: recording a video, sending it to BrandBuddy, the edit coming back for review with its "
            "report scores, the schedule posting it to Instagram, TikTok, YouTube and Facebook, then the stats and the comments")
_shots = (f'<video class="on" src="{v("sd-demo.mp4")}" poster="{v("sd-demo.webp")}" width="600" height="1304" muted playsinline loop '
          f'preload="auto" aria-label="{DEMO_ALT}"></video>')
_chips = ''.join(f'<button type="button" data-go="{lab}" data-t="{t}">{lab}</button>' for lab, t in DEMO_CHIPS)
DEMO = f'''<div class="sd-demo sd-v" data-for="creator">
<div class="sd-spin"><div class="sd-phone"><div class="sd-screen">{_shots}</div></div></div>
<div class="sd-steps" role="group" aria-label="App demo">{_chips}<button type="button" class="sd-pause" aria-label="Pause the demo" aria-pressed="false"><svg viewBox="0 0 24 24" width="14" height="14" aria-hidden="true"><path class="i-pause" d="M7 5h3.5v14H7zM13.5 5H17v14h-3.5z"/><path class="i-play" d="M8 5v14l11-7z"/></svg></button></div>
<div class="sd-store-low">{STORE or WAIT_BTN("hero-low")}</div>
</div>'''

# Two views of one page: ?for=creator (the default) and ?for=agency. Elements marked data-for show in one
# view only (css: html[data-sd-for]); js/site.js swaps them with a short fade and keeps the URL in step.
# Only real screens appear. Where a real screenshot doesn't exist yet, the page says it in words and shows nothing.
PICK = '''<div class="sd-pick" role="group" aria-label="Show BrandBuddy for">
<a href="?for=creator" data-sd-pick="creator">I'm a content creator</a><a href="?for=agency" data-sd-pick="agency">I'm an agency owner</a>
</div>'''
# Runs before the page paints, so a link to ?for=agency never flashes the creator view first
EARLY = "<script>if(/[?&]for=agency\\b/.test(location.search))document.documentElement.dataset.sdFor='agency'</script>"


# Line icons for the feature list, one per item (24px grid, drawn with the stroke in css)
FICON = {
    'record': '<rect x="2.5" y="6" width="13" height="12" rx="2.5"/><path d="M15.5 10.5 21.5 7v10l-6-3.5z"/>',
    'edit': '<circle cx="6" cy="6" r="2.75"/><circle cx="6" cy="18" r="2.75"/><path d="M8.2 7.7 20 18M8.2 16.3 20 6"/>',
    'approve': '<circle cx="12" cy="12" r="9.5"/><path d="m7.75 12.5 2.75 2.75 5.75-6"/>',
    'every': '<circle cx="18" cy="5.5" r="2.75"/><circle cx="6" cy="12" r="2.75"/><circle cx="18" cy="18.5" r="2.75"/><path d="m8.4 13.3 7.2 3.9M15.6 6.8l-7.2 3.9"/>',
    'stats': '<path d="M3 20.5h18M6.5 20.5V13M12 20.5V5M17.5 20.5v-10"/>',
    'comments': '<path d="M20.5 11.5a8.5 8.5 0 0 1-12.4 7.55L3.5 20.5l1.45-4.4A8.5 8.5 0 1 1 20.5 11.5z"/>',
}


def feats(items):
    def ico(k):
        return (f'<svg class="sd-fi" viewBox="0 0 24 24" width="24" height="24" aria-hidden="true">{FICON[k]}</svg>' if k else '')
    return '<dl>' + ''.join(f'<div>{ico(k)}<dt>{t}</dt><dd>{d}</dd></div>' for t, d, *rest in items for k in [rest[0] if rest else '']) + '</dl>'


C_FEAT = [
    ('Record in the app', 'Film right in the app, or upload your raw footage from your camera roll. No editing on your end.', 'record'),
    ('Edited for you', 'Each video comes back edited and captioned, ready for one tap.', 'edit'),
    ('Nothing posts without you', 'Approve, reject or revise each cut. Trim it or fix its captions first.', 'approve'),
    ('Every platform at once', 'Approved videos go out to all the platforms you use at the same time, on the schedule you want, <strong>trial reels included</strong>.', 'every'),
    ('Analytics', 'Views, followers and engagement on every account, in one place.', 'stats'),
    ('Comments', 'See comments from every platform on one page. Reply, hide, or delete them without opening each app.', 'comments'),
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
# Platform marks, the same glyphs the BrandBuddy app uses (hub/index.html ICON). The app posts to these four only.
PLATFORMS = [
    ('Facebook', 'M9.101 23.691v-7.98H6.627v-3.667h2.474v-1.58c0-4.085 1.848-5.978 5.858-5.978.401 0 .955.042 1.468.103a8.68 8.68 0 0 1 1.141.195v3.325a8.623 8.623 0 0 0-.653-.036 26.805 26.805 0 0 0-.733-.009c-.707 0-1.259.096-1.675.309a1.686 1.686 0 0 0-.679.622c-.258.42-.374.995-.374 1.752v1.297h3.919l-.386 2.103-.287 1.564h-3.246v8.245C19.396 23.238 24 18.179 24 12.044c0-6.627-5.373-12-12-12s-12 5.373-12 12c0 5.628 3.874 10.35 9.101 11.647Z'),
    ('Instagram', 'M7.0301.084c-1.2768.0602-2.1487.264-2.911.5634-.7888.3075-1.4575.72-2.1228 1.3877-.6652.6677-1.075 1.3368-1.3802 2.127-.2954.7638-.4956 1.6365-.552 2.914-.0564 1.2775-.0689 1.6882-.0626 4.947.0062 3.2586.0206 3.6671.0825 4.9473.061 1.2765.264 2.1482.5635 2.9107.308.7889.72 1.4573 1.388 2.1228.6679.6655 1.3365 1.0743 2.1285 1.38.7632.295 1.6361.4961 2.9134.552 1.2773.056 1.6884.069 4.9462.0627 3.2578-.0062 3.668-.0207 4.9478-.0814 1.28-.0607 2.147-.2652 2.9098-.5633.7889-.3086 1.4578-.72 2.1228-1.3881.665-.6682 1.0745-1.3378 1.3795-2.1284.2957-.7632.4966-1.636.552-2.9124.056-1.2809.0692-1.6898.063-4.948-.0063-3.2583-.021-3.6668-.0817-4.9465-.0607-1.2797-.264-2.1487-.5633-2.9117-.3084-.7889-.72-1.4568-1.3876-2.1228C21.2982 1.33 20.628.9208 19.8378.6165 19.074.321 18.2017.1197 16.9244.0645 15.6471.0093 15.236-.005 11.977.0014 8.718.0076 8.31.0215 7.0301.0839m.1402 21.6932c-1.17-.0509-1.8053-.2453-2.2287-.408-.5606-.216-.96-.4771-1.3819-.895-.422-.4178-.6811-.8186-.9-1.378-.1644-.4234-.3624-1.058-.4171-2.228-.0595-1.2645-.072-1.6442-.079-4.848-.007-3.2037.0053-3.583.0607-4.848.05-1.169.2456-1.805.408-2.2282.216-.5613.4762-.96.895-1.3816.4188-.4217.8184-.6814 1.3783-.9003.423-.1651 1.0575-.3614 2.227-.4171 1.2655-.06 1.6447-.072 4.848-.079 3.2033-.007 3.5835.005 4.8495.0608 1.169.0508 1.8053.2445 2.228.408.5608.216.96.4754 1.3816.895.4217.4194.6816.8176.9005 1.3787.1653.4217.3617 1.056.4169 2.2263.0602 1.2655.0739 1.645.0796 4.848.0058 3.203-.0055 3.5834-.061 4.848-.051 1.17-.245 1.8055-.408 2.2294-.216.5604-.4763.96-.8954 1.3814-.419.4215-.8181.6811-1.3783.9-.4224.1649-1.0577.3617-2.2262.4174-1.2656.0595-1.6448.072-4.8493.079-3.2045.007-3.5825-.006-4.848-.0608M16.953 5.5864A1.44 1.44 0 1 0 18.39 4.144a1.44 1.44 0 0 0-1.437 1.4424M5.8385 12.012c.0067 3.4032 2.7706 6.1557 6.173 6.1493 3.4026-.0065 6.157-2.7701 6.1506-6.1733-.0065-3.4032-2.771-6.1565-6.174-6.1498-3.403.0067-6.156 2.771-6.1496 6.1738M8 12.0077a4 4 0 1 1 4.008 3.9921A3.9996 3.9996 0 0 1 8 12.0077'),
    ('TikTok', 'M12.525.02c1.31-.02 2.61-.01 3.91-.02.08 1.53.63 3.09 1.75 4.17 1.12 1.11 2.7 1.62 4.24 1.79v4.03c-1.44-.05-2.89-.35-4.2-.97-.57-.26-1.1-.59-1.62-.93-.01 2.92.01 5.84-.02 8.75-.08 1.4-.54 2.79-1.35 3.94-1.31 1.92-3.58 3.17-5.91 3.21-1.43.08-2.86-.31-4.08-1.03-2.02-1.19-3.44-3.37-3.65-5.71-.02-.5-.03-1-.01-1.49.18-1.9 1.12-3.72 2.58-4.96 1.66-1.44 3.98-2.13 6.15-1.72.02 1.48-.04 2.96-.04 4.44-.99-.32-2.15-.23-3.02.37-.63.41-1.11 1.04-1.36 1.75-.21.51-.15 1.07-.14 1.61.24 1.64 1.82 3.02 3.5 2.87 1.12-.01 2.19-.66 2.77-1.61.19-.33.4-.67.41-1.06.1-1.79.06-3.57.07-5.36.01-4.03-.01-8.05.02-12.07z'),
    ('YouTube', 'M23.498 6.186a3.016 3.016 0 0 0-2.122-2.136C19.505 3.545 12 3.545 12 3.545s-7.505 0-9.377.505A3.017 3.017 0 0 0 .502 6.186C0 8.07 0 12 0 12s0 3.93.502 5.814a3.016 3.016 0 0 0 2.122 2.136c1.871.505 9.376.505 9.376.505s7.505 0 9.377-.505a3.015 3.015 0 0 0 2.122-2.136C24 15.93 24 12 24 12s0-3.93-.502-5.814zM9.545 15.568V8.432L15.818 12l-6.273 3.568z'),
]
PF_ROW = ('<p class="sd-plan-label">Plan limits</p><ul class="sd-pfs">' + ''.join(
    f'<li><svg viewBox="0 0 24 24" width="24" height="24" fill="currentColor" role="img" aria-label="{n}"><title>{n}</title><path d="{d}"/></svg></li>'
    for n, d in PLATFORMS) + '</ul>')
# Each plan: key, name, monthly price, who it's for, platforms row or '', then (label or '', items) groups
PLANS = [
    ('creator', 'Creator', '39', 'For one creator. Billed monthly, cancel anytime.', PF_ROW, [
        ('', ['1 video a day, on the days and time you pick, posted to every platform', '1 account per platform']),
        ('Features', ['Automated video editing', 'Cross-platform analytics', 'Monthly reports', 'All your comments in one inbox'])]),
    ('agency', 'Agency', '399', 'For an agency and its clients.', '', [
        ('', ['Your own white-labeled app', 'A portal for each client', 'Client recording, uploads and chat', 'Team review and client approval',
              'Scheduling and analytics per client'])]),
]
def plan_lists(groups):
    return ''.join((f'<p class="sd-plan-label">{lab}</p>' if lab else '') + '<ul class="sd-list">' + ''.join(f'<li>{i}</li>' for i in items) + '</ul>'
                   for lab, items in groups)
plans = ''.join(
    f'<div class="sd-plan" data-plan="{k}"><h3>{n}</h3><p class="sd-for">{who}</p>'
    f'<p class="sd-price"><span>${p}</span>/month</p>{pfs}<div class="sd-plan-body">{plan_lists(groups)}</div>'
    + (f'<a class="btn" href="{APP_STORE_URL}">{CTA}</a></div>' if APP_STORE_URL else f'<a class="btn" href="#pricing" data-book="brandbuddy-{k}">{CTA}</a></div>')
    for k, n, p, who, pfs, groups in PLANS if AGENCY or k == 'creator')

# Agency-only parts of the page, shown only while AGENCY is on
AG_STAGE = f'''<div class="sd-stage sd-v" data-for="agency">
{browser("clients", "BrandBuddy on a laptop: the Clients list, each client with videos to review, in editing and approved, and unread messages", "(max-width: 760px) 92vw, (max-width: 1240px) 52vw, 640px")}
{phone("review", "Review on a phone: a cut playing full screen, with Approve, Reject, Revise, Trim and Caption")}
</div>
''' if AGENCY else ''
AG_BRAND = f'''<section class="band sd-brand sd-v" data-for="agency" id="white-label">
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
<figure>{browser("branding", "Settings, Branding: the app's name, logo and app icon, six looks, an accent color, and light, dark or auto mode", "(max-width: 760px) 92vw, (max-width: 1240px) 54vw, 680px")}
<figcaption>Settings, Branding. The whole app takes on your look as you choose it.</figcaption></figure>
</section>
''' if AGENCY else ''
AG_BACKEND = f'''<section class="band sd-screens sd-v" data-for="agency" id="backend">
<div class="sd-head"><h2>Your agency's backend</h2>
<p>Every client in one list. Open one to see their videos, chat and setup.</p></div>
<div class="sd-desk two">
<figure>{browser("client", "One client, Northside Fitness, open on a laptop: Videos, Chat and Setup tabs, a drop zone, and each video by stage", "(max-width: 760px) 92vw, (max-width: 1240px) 46vw, 600px")}
<figcaption><strong>One client.</strong> Their videos, chat and setup.</figcaption></figure>
<figure>{browser("review-matt", "Review on a laptop: a cut playing, with the client's notes and Approve and Revise buttons", "(max-width: 760px) 92vw, (max-width: 1240px) 46vw, 600px")}
<figcaption><strong>Team review.</strong> Approve or revise each cut before your client sees it.</figcaption></figure>
</div>
</section>
''' if AGENCY else ''
AG_CLIENT = f'''<section class="band sd-side sd-client sd-v" data-for="agency" id="client">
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
''' if AGENCY else ''
AG_FEAT = f'''<div class="sd-v" data-for="agency">{feats(A_FEAT)}</div>
''' if AGENCY else ''

# Section two: the whole job, from record to comments, as one row of real phone screens joined by a line (no step numbers)
FLOW = [
    ('camera', 'Record', 'Film in the app, or upload raw footage from your camera roll.', "The app's camera recording Matt, 4 seconds into a 30 second take"),
    ('review', 'Edited for you', 'It comes back fully edited and captioned. Approve it, or ask for changes.', "Review: the same take back edited, with its hook, Your excuses are costing you money, word-by-word captions, and Approve, Reject, Revise, Caption and Share"),
    ('schedule', 'Posted everywhere', 'Every platform at once, or scheduled ahead.', 'Schedule: approved videos going out at 8 AM and 8 PM to Instagram, TikTok, YouTube and Facebook'),
    ('home', 'Tracked', 'Views, followers and likes from every account, in one place.', "Home: followers across platforms, the week's views, likes, reach and comments, and the hottest videos"),
    ('comments', 'Interact with your community', 'Read and answer comments from every platform in one place.', 'Community: comments from Instagram, TikTok, YouTube and Facebook in one inbox, with Reply, Hide and Delete'),
]
# The comments tab shows only once its demo-data screenshot (sd-p-comments.webp) is in place: the real one has real people's names
import pathlib as _pl
FLOW = [f for f in FLOW if (_pl.Path(__file__).parent / IMG / f"sd-p-{f[0]}.webp").exists()]
FLOW_ITEMS = ''.join(f'<li><figure>{phone(n, alt)}<figcaption><strong>{t}</strong>{d}</figcaption></figure></li>' for n, t, d, alt in FLOW)
EVERY = ('Instagram', 'TikTok', 'YouTube', 'Facebook')
EVERY_PF = ''.join(f'<li><svg viewBox="0 0 24 24" width="40" height="40" fill="currentColor" aria-hidden="true"><path d="{d}"/></svg><span>{n}</span></li>'
                   for name in EVERY for n, d in PLATFORMS if n == name)

MAIN = f'''<section class="band sd-hero">{EARLY if AGENCY else ""}
<div class="sd-intro">
<div class="sd-lock"><span class="sd-logo-box"><img class="sd-logo" src="assets/brandbuddy/brandbuddy-wordmark-on-navy.svg" width="640" height="106" alt="BrandBuddy">{BUDDY}</span><span class="sd-byline">by <img class="sd-mark" src="assets/mavrom-logo-white.webp" width="480" height="76" alt="Mavrom"></span></div>
<h1>A fully automated content agency <span class="bb-key">in your pocket.</span></h1>
<p class="sd-sub sd-v" data-for="creator">You record and review. BrandBuddy edits, posts and tracks.</p>
<div class="sd-store-top">{STORE or WAIT_BTN("hero-top")}</div>
{PICK if AGENCY else ""}
</div>
{DEMO}
{AG_STAGE}</section>
{AG_BRAND}<section class="band sd-flow sd-v" data-for="creator" id="record">
<div class="sd-head"><h2>You hit record. That's it.</h2>
<p>No more jumping between apps to edit videos, check numbers on every platform, and keep up with comments.<br class="sd-br"> BrandBuddy edits your videos and puts everything else in <strong>one place</strong>.</p></div>
<ol class="sd-path">{FLOW_ITEMS}</ol>
<p class="sd-note">Shown with demo data.</p>
</section>
<section class="band sd-every sd-v" data-for="creator" id="post">
<div class="sd-every-copy"><h2>One video. Every platform. Same time.</h2>
<p>Approve a video once and it goes out to Instagram, TikTok, YouTube and Facebook together. Or schedule your videos days and weeks ahead, and they post on their own.</p></div>
<ul class="sd-every-pf">{EVERY_PF}</ul>
</section>
{AG_BACKEND}{AG_CLIENT}<section class="band sd-feat" id="features">
<h2>What's in it</h2>
<div class="sd-v" data-for="creator">{feats(C_FEAT)}</div>
{AG_FEAT}</section>
<section class="band sd-pricing" id="pricing">
<div class="sd-head"><h2>Pricing</h2></div>
<div class="sd-plans">{plans}</div>
</section>'''

# No closing band: the page ends on pricing
BAND = ''


# Every load of /brandbuddy, refreshes included: the BrandBuddy buddy hops, grins and blinks, then winks and pops away. A web
# copy of the app's own opening screen (BuddySplash in the iOS app's WebSheet.swift): same shape, colors, sizes and timings.
# INTRO_HEAD runs in <head>, before anything paints: no splash with reduced motion.
# CSS hides it after 4s whatever happens, so a script error can never leave the page covered.
INTRO_HEAD = ("<script>try{if(!matchMedia('(prefers-reduced-motion: reduce)').matches)"
              "document.documentElement.classList.add('bb-intro')}catch(e){}</script>")
# The buddy in the logo's own 90 x 104 space: the kit's B outline (Symbol.svg), with the face drawn on top to animate
INTRO = '''<div class="bb-splash" aria-hidden="true"><svg viewBox="0 0 90 104" width="112" height="129">
<g class="bb-rig"><path fill="#79C4FD" transform="translate(1 1)" d="M3 20A18 18 0 0 1 21 2H59C72.255 2 83 12.745 83 26C83 33.167 79.858 39.6 74.88 44C79.858 48.4 83 54.833 83 62C83 75.255 72.255 86 59 86H30Q28 86 26.4 87.2L9.4 99.95A4 4 0 0 1 3 96.75Z"/>
<rect class="bb-eye" x="26" y="23" width="10" height="21" rx="5" fill="#00102B"/><rect class="bb-eye" x="50" y="23" width="10" height="21" rx="5" fill="#00102B"/>
<path class="bb-smile" d="M24.67 57A22 22 0 0 0 61.33 57" fill="none" stroke="#00102B" stroke-width="10" stroke-linecap="round"><animate attributeName="d" begin="indefinite" dur="0.6s" values="M24.67 57A22 22 0 0 0 61.33 57;M19.82 51.87A25 25 0 0 0 66.18 51.87;M19.82 51.87A25 25 0 0 0 66.18 51.87;M24.67 57A22 22 0 0 0 61.33 57" keyTimes="0;.3;.7;1"/></path></g></svg></div>
<script>(function(){var h=document.documentElement;if(!h.classList.contains('bb-intro'))return;
var box=document.querySelector('.bb-splash'),rig=box.querySelector('.bb-rig'),eyes=box.querySelectorAll('.bb-eye'),grin=box.querySelector('animate');
var born=performance.now(),ready=false,leaving=false,hops=0;
addEventListener('load',function(){ready=true});setTimeout(function(){ready=true},2600);
function T(dy,sx,sy,tilt){return 'translateY('+(dy||0)+'px) rotate('+(tilt||0)+'rad) scale('+sx+','+sy+')'}
function smile(){try{grin.beginElement()}catch(e){}}
function blink(after,only,hold){hold=hold||.04;var d=(.24+hold)*1000,k=.35+hold/.24*.3;
[].forEach.call(only?[only]:eyes,function(e){e.animate([{transform:'scaleY(1)'},{transform:'scaleY(.12)',offset:.35},{transform:'scaleY(.12)',offset:k},{transform:'scaleY(1)'}],{duration:d,delay:after*1000})})}
function hop(){if(leaving)return;if(ready&&hops>0&&performance.now()-born>1000)return leave();
hops++;var tilt=(hops%2?-1:1)*.07;setTimeout(smile,120);
rig.animate([{transform:T(0,1,1)},{transform:T(0,1.12,.86),offset:.16},{transform:T(-38,.94,1.08,tilt),offset:.46},{transform:T(0,.98,1.03),offset:.74},{transform:T(0,1.1,.9),offset:.86},{transform:T(0,1,1)}],{duration:820,easing:'ease-in-out'})
.onfinish=function(){blink(.12);setTimeout(hop,ready?150:550)}}
// the way out: the navy fades while it crouches, hops and flips into the logo's Buddy, landing exactly on it
function leave(){leaving=true;smile();
var t=document.querySelector('.sd-buddy'),svg=box.querySelector('svg'),r=t&&t.getBoundingClientRect(),s=svg.getBoundingClientRect();
if(!r||!r.width||r.bottom<0||r.top>innerHeight)return pop();
var dx=r.left+r.width/2-(s.left+s.width/2),dy=r.top+r.height/2-(s.top+s.height/2),k=r.width/s.width,f=[],i,u,e;
// a real jump: straight up off the crouch, a quick full flip that finishes just before it lands, a squash on landing
for(i=0;i<=30;i++){u=i/30;e=1-Math.pow(1-Math.min(1,u/.86),1.5);
f.push({transform:'translate('+dx*u+'px,'+(dy*u-820*u*(1-u))+'px) rotate('+((dx<0?-360:360)*e)+'deg) scale('+(1+(k-1)*u)+')'})}
rig.animate([{transform:T(0,1,1)},{transform:T(0,1.22,.74)}],{duration:130,easing:'ease-in',fill:'forwards'}).onfinish=function(){
rig.animate([{transform:T(0,1.22,.74)},{transform:T(0,.84,1.2),offset:.12},{transform:T(0,1,1),offset:.45},{transform:T(0,1,1)}],{duration:560,fill:'forwards'});
box.animate([{backgroundColor:'rgba(0,16,43,1)'},{backgroundColor:'rgba(0,16,43,0)'}],{duration:480,easing:'ease-in-out',fill:'forwards'});
svg.animate(f,{duration:560,easing:'linear',fill:'forwards'}).onfinish=function(){
rig.animate([{transform:T(0,1.2,.8)},{transform:T(0,.96,1.04),offset:.6},{transform:T(0,1,1)}],{duration:240,easing:'ease-out',fill:'forwards'}).onfinish=function(){h.classList.remove('bb-intro');box.remove()}}}}
// fallback when the logo is off screen (a reload scrolled down): it pops away as before
function pop(){blink(0,eyes[0],.22);smile();
var a=rig.animate([{transform:T(0,1,1)},{transform:T(-6,1.06,1.06,-.06)}],{duration:220,easing:'ease-out',fill:'forwards'});
a.onfinish=function(){rig.animate([{transform:T(-6,1.06,1.06,-.06),opacity:1},{transform:T(-4,1.5,1.5),opacity:0}],{duration:320,delay:180,easing:'ease-in',fill:'forwards'});
box.animate([{backgroundColor:'rgba(0,16,43,1)'},{backgroundColor:'rgba(0,16,43,0)'}],{duration:320,delay:180,easing:'ease-in',fill:'forwards'})
.onfinish=function(){h.classList.remove('bb-intro');box.remove()}}}
setTimeout(hop,150)})()</script>'''
