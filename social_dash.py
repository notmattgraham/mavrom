"""Copy for mavrom.com/brandbuddy (the old /dash and /social-dash redirect here). BrandBuddy is in early access: never say it is live or open a checkout.
Prices are Matt's planned prices, shown as planned. Every screenshot is a real screen of the rebranded app (retaken
30 Dec 2026), no status bar. Laptop shots and the phone Review use demo data (Northside Fitness, Joe's Coffee); phone
Schedule and Accounts are Matt's own account. sd-p-record-recording and -review are the older web camera: the app now
uses the phone's own camera, which the simulator can't show. Retake them from a real phone when possible."""

IMG = 'assets/social-dash/'


# Each image link carries a short hash of the file, so a retaken screenshot under the same name shows at once
def v(name):
    import hashlib, pathlib
    return f"{IMG}{name}?v={hashlib.sha1((pathlib.Path(__file__).parent / IMG / name).read_bytes()).hexdigest()[:8]}"
CTA = 'Request early access'
# The agency owner view (toggle, agency sections, Agency plan) is off for now: the page shows the creator view only.
# Set True to bring back the toggle and ?for=agency.
AGENCY = False
# Apple's official "Download on the App Store" badge (black, US English), as downloaded from Apple's marketing tools.
# Never redraw or alter it. It links nowhere until BrandBuddy has an App Store page: put that address in APP_STORE_URL.
APP_STORE_URL = ''
_badge = '<img class="sd-store" src="assets/brandbuddy/app-store-badge.svg" width="120" height="40" alt="Download on the App Store">'
STORE = f'<a class="sd-store-link" href="{APP_STORE_URL}">{_badge}</a>' if APP_STORE_URL else _badge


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


# Two views of one page: ?for=creator (the default) and ?for=agency. Elements marked data-for show in one
# view only (css: html[data-sd-for]); js/site.js swaps them with a short fade and keeps the URL in step.
# Only real screens appear. Where a real screenshot doesn't exist yet, the page says it in words and shows nothing.
PICK = '''<div class="sd-pick" role="group" aria-label="Show BrandBuddy for">
<a href="?for=creator" data-sd-pick="creator">I'm a content creator</a><a href="?for=agency" data-sd-pick="agency">I'm an agency owner</a>
</div>'''
# Runs before the page paints, so a link to ?for=agency never flashes the creator view first
EARLY = "<script>if(/[?&]for=agency\\b/.test(location.search))document.documentElement.dataset.sdFor='agency'</script>"


def feats(items, also):
    return ('<dl>' + ''.join(f'<div><dt>{t}</dt><dd>{d}</dd></div>' for t, d in items) + '</dl>'
            '<div class="sd-also"><h3>Also in the hub</h3><ul>' + ''.join(f'<li>{a}</li>' for a in also) + '</ul></div>')


C_FEAT = [
    ('Record in the app', 'Record right in the app, or upload from your camera roll.'),
    ('Edited for you', 'Each video comes back edited and captioned, ready for one tap.'),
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
    for k, n, p, who, items in PLANS if AGENCY or k == 'creator')

# Agency-only parts of the page, shown only while AGENCY is on
AG_STAGE = f'''<div class="sd-stage sd-v" data-for="agency">
{browser("clients", "BrandBuddy on a laptop: the Clients list, each client with videos to review, in editing and approved, and unread messages", "(max-width: 760px) 92vw, (max-width: 1240px) 52vw, 640px")}
{phone("review", "Review on a phone: a cut for the client Northside Fitness, a trainer intro, with Approve and Revise")}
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
AG_FEAT = f'''<div class="sd-v" data-for="agency">{feats(A_FEAT, ['Team roles', 'Monthly branded PDF reports', 'Works on any phone'])}</div>
''' if AGENCY else ''

MAIN = f'''<section class="band sd-hero">{EARLY if AGENCY else ""}
<div class="sd-intro">
<div class="sd-lock"><img class="sd-logo" src="assets/brandbuddy/brandbuddy-on-navy.svg" width="640" height="106" alt="BrandBuddy"><span class="sd-byline">by <img class="sd-mark" src="assets/mavrom-logo-white.webp" width="480" height="76" alt="Mavrom"></span></div>
<h1>A fully automated content agency <span class="bb-key">in your pocket.</span></h1>
<p class="sd-sub sd-v" data-for="creator">Film it, tap Approve, and it's edited and posted everywhere. Your personal brand, one tap at a time.</p>
{STORE}
{PICK if AGENCY else ""}
</div>
<div class="sd-stage sd-v" data-for="creator">
{browser("review-matt", "BrandBuddy on a laptop: Review, playing Matt Graham's video, with his notes and Approve and Revise buttons", "(max-width: 760px) 92vw, (max-width: 1240px) 52vw, 640px", lazy=False)}
{phone("review", "BrandBuddy on a phone: Review, playing a demo client's trainer intro full screen, with Approve and Revise", lazy=False)}
</div>
{AG_STAGE}</section>
{AG_BRAND}<section class="band sd-side sd-rec sd-v" data-for="creator" id="record">
<div class="sd-head"><h2>Hit record. That's your part.</h2>
<p>Film in the app and tap Use video. Editing, captions and posting happen from there.</p></div>
<div class="sd-phones">
<figure>{phone("record-entry", "Review on a phone with nothing left to review: You're all caught up, with View schedule, Record a video and Your style buttons, and the record button in the tab bar")}<figcaption><strong>Record a video</strong></figcaption></figure>
<figure>{phone("record-recording", "The in-app camera on a phone, recording Matt Graham at his podcast mic, 0:05 on the timer")}<figcaption><strong>Recording</strong></figcaption></figure>
<figure>{phone("record-review", "The take on a phone after recording, with Retake and Use video buttons")}<figcaption><strong>Use video</strong></figcaption></figure>
</div>
</section>
<section class="band sd-screens sd-v" data-for="creator">
<div class="sd-head"><h2>Posting takes one tap</h2>
<p>Approve a cut and it's scheduled to every account. Nothing goes out without your OK.</p></div>
<div class="sd-phones">
<figure>{phone("review", "Review on a phone: a demo client's trainer intro full screen, with Approve and Revise")}<figcaption><strong>Review</strong></figcaption></figure>
<figure>{phone("schedule", "Schedule on a phone: posting on, and Matt's approved videos set for 8 AM and 8 PM as trial reels and main feed posts on Instagram, TikTok, YouTube and Facebook")}<figcaption><strong>Schedule</strong></figcaption></figure>
<figure>{phone("accounts", "Accounts on a phone: Matt's connected Facebook, Instagram, TikTok, YouTube and X accounts, each with its stats and settings")}<figcaption><strong>Accounts</strong></figcaption></figure>
</div>
<p class="sd-note">Schedule and Accounts show Matt Graham's own account.</p>
</section>
{AG_BACKEND}{AG_CLIENT}<section class="band sd-feat" id="features">
<h2>What's in it</h2>
<div class="sd-v" data-for="creator">{feats(C_FEAT, ['Works on any phone', 'Monthly PDF reports'])}</div>
{AG_FEAT}</section>
<section class="band sd-pricing" id="pricing">
<div class="sd-head"><h2>Pricing</h2>
<p>BrandBuddy isn't open to the public yet. These are the planned prices.</p></div>
<div class="sd-plans">{plans}</div>
</section>'''

AG_CTA_H = '''<h2 class="sd-v" data-for="agency">Want it for your agency?</h2>
''' if AGENCY else ''
AG_CTA_P = '''<p class="sd-v" data-for="agency">BrandBuddy isn't open to the public yet. Tell us about your agency and we'll walk you through it.</p>''' if AGENCY else ''
BAND = f'''<section class="band sd-cta" id="access">
<div><p class="kicker">Early access</p>
<h2 class="sd-v" data-for="creator">Build your brand with one tap.</h2>
{AG_CTA_H}<p class="sd-v" data-for="creator">BrandBuddy isn't open to the public yet. Tell us what you make and we'll walk you through it.</p>
{AG_CTA_P}</div>
<div><a class="btn" href="#access" data-book="social-dash">{CTA}</a></div>
<p class="sd-by">Powered by <img class="sd-mark" src="assets/mavrom-logo-navy.webp" width="480" height="76" alt="Mavrom"></p>
</section>'''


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
function leave(){leaving=true;blink(0,eyes[0],.22);smile();
var a=rig.animate([{transform:T(0,1,1)},{transform:T(-6,1.06,1.06,-.06)}],{duration:220,easing:'ease-out',fill:'forwards'});
a.onfinish=function(){rig.animate([{transform:T(-6,1.06,1.06,-.06),opacity:1},{transform:T(-4,1.5,1.5),opacity:0}],{duration:320,delay:180,easing:'ease-in',fill:'forwards'});
box.animate([{backgroundColor:'rgba(0,16,43,1)'},{backgroundColor:'rgba(0,16,43,0)'}],{duration:320,delay:180,easing:'ease-in',fill:'forwards'})
.onfinish=function(){h.classList.remove('bb-intro');box.remove()}}}
setTimeout(hop,150)})()</script>'''
