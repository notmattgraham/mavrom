"""The SunnySide page (mavrom.com/sunnyside): Mavrom's iPhone weather app, where Sunny shows the weather.
The app was called LookUp until January 2027; mavrom.com/lookup forwards here (build.py).

SunnySide is in early testing (not in the App Store): the page says it's coming soon to iPhone, with no sign-up and no price.
It uses the SunnySide brand kit (v1.2, January 2027): Deep Teal, Sun Cream, Sun Gold, Nunito
and Inter. Sunny and the wordmark are drawn from the app's own shapes (Mascot.swift, Wordmark.swift), and js/sunny.js
brings Sunny to life the way the app does (SunnyBrain.swift): he breathes, blinks, watches you and does tricks when tapped.
Every phone shows a real screen of the app from the iOS Simulator (cities chosen for their weather that day).
Leave Sunny's outfits off this page: some (Mickey ears) are other companies' marks."""
import hashlib, pathlib

ROOT = pathlib.Path(__file__).parent
SOON = 'Coming soon to iPhone.'

def v(name):
    p = ROOT / 'assets/sunnyside' / name
    return f'assets/sunnyside/{name}?v={hashlib.sha1(p.read_bytes()).hexdigest()[:10]}'

# Sunny, smiling, in the app's geometry: a 1254-point square measured from his center (MascotArt in Mascot.swift).
# js/sunny.js moves the parts marked sn-: the body, each ray, the face (redrawn for each expression) and the sparks.
_RAY = ('M0-451C26-451 43-434 62-406C77.3-383.5 95.5-346 95.5-322C95.5-302 80-291.3 60-294.5Q0-304-60-294.5'
        'C-80-291.3-95.5-302-95.5-322C-95.5-346-77.3-383.5-62-406C-43-434-26-451 0-451Z')
def sunny(uid, transform=''):
    rays = ''.join(f'<path class="sn-ray" d="{_RAY}" transform="rotate({i * 45})"/>' for i in range(8))
    at = f' transform="{transform}"' if transform else ''
    return (f'<g class="sn" data-sunny{at} tabindex="0" role="button" '
            f'aria-label="Sunny. Tap him for a trick."><circle class="sn-hit" r="460" fill="transparent"/>'
            f'<clipPath id="sn-clip-{uid}"><circle r="269"/></clipPath>'
            f'<g class="sn-body"><g fill="#FFA72B">{rays}</g><circle r="269" fill="#FFE19B"/>'
            f'<g clip-path="url(#sn-clip-{uid})"><g class="sn-face" transform="translate(0 -25)">'
            '<circle cx="-136" cy="24" r="55" fill="#003845"/><circle cx="136" cy="24" r="55" fill="#003845"/>'
            '<circle cx="-117" cy="0" r="13" fill="#fff"/><circle cx="155" cy="0" r="13" fill="#fff"/>'
            '<path d="M-51 90C-25.5 125.4 25.5 125.4 51 90" fill="none" stroke="#003845" stroke-width="27" stroke-linecap="round"/>'
            '</g></g></g><g class="sn-sparks"/></g>')

# The logo as in the brand kit's primary lockup: Sunny beside "Sunny" in white and "Side" in Sun Cream.
# The lettering is the brand kit's own artwork (assets/sunnyside/wordmark.webp, cut from its background); Sunny is drawn
# live in its place. In the kit's 2172 x 724 lockup, Sunny's rays span x 176-660, y 110-590, and the lettering
# x 688-2030, y 216-522. Under it, the Mavrom mark sits close by, as under the BrandBuddy logo.
LOCKUP = (f'<div class="ss-brand"><div class="ss-lock"><svg viewBox="160 100 1880 500" role="img" aria-label="SunnySide">'
          f'<image href="{v("wordmark.webp")}" x="688" y="216" width="1342" height="306"/>'
          f'{sunny("logo", "translate(418 350) scale(.5366)")}</svg></div>'
          '<p class="ss-by">by <img src="assets/mavrom-logo-white.webp" width="480" height="76" alt="Mavrom"></p></div>')

def phone(name, alt, cls=''):
    return (f'<div class="sd-phone ss-phone {cls}"><div class="sd-screen"><img src="{v(name)}" width="600" height="1304" '
            f'alt="{alt}" loading="lazy" decoding="async"></div></div>')

HERO_ALT = ("The app open on an iPhone in San Diego: Sunny holding an umbrella in the rain, bobbing, hopping and laughing "
            "when tapped, above 61 degrees, Rain, and Rain for the next several hours")

# Little line icons in the app's style: rounded ends, one stroke weight
ICON = {
    'pin': '<path d="M12 21s-6.5-5.6-6.5-11a6.5 6.5 0 0 1 13 0c0 5.4-6.5 11-6.5 11z"/><circle cx="12" cy="10" r="2.4"/>',
    'star': '<path d="M12 3.5l2.6 5.3 5.9.9-4.3 4.1 1 5.8-5.2-2.7-5.2 2.7 1-5.8-4.3-4.1 5.9-.9z"/>',
    'clock': '<circle cx="12" cy="12" r="8.5"/><path d="M12 7.5V12l3 2"/>',
    'phone': '<rect x="6.5" y="2.5" width="11" height="19" rx="3"/><path d="M10.5 18.5h3"/>',
}
def icon(k):
    return f'<span class="ss-ic"><svg viewBox="0 0 24 24" aria-hidden="true">{ICON[k]}</svg></span>'

SIMPLE = [
    ('pin', 'Your spot first', 'Where you are is always at the top.'),
    ('star', 'Saved places', 'Add any city or zip code. Swipe left to remove one.'),
    ('clock', 'Hour by hour', 'The next hours and the days ahead, at a glance.'),
    ('phone', 'Made for iPhone', 'A real iPhone app. Fast, smooth and light.'),
]
KEY = [('Mist', '#8fb3bf'), ('Light', '#4fa8d8'), ('Moderate', '#e8b85c'), ('Heavy', '#d8573a'), ('Hail', '#a458c9')]

MAIN = f'''<section class="band ss-hero">
<div class="ss-hero-copy">
{LOCKUP}
<h1>Weather with <em>personality.</em></h1>
<p class="ss-sub">Meet Sunny. One look at him and you know what the day holds.</p>
<p class="ss-soon">{SOON}</p>
</div>
<div class="sd-phone ss-phone ss-hero-phone"><div class="sd-screen"><video src="{v("sunny.mp4")}" poster="{v("poster.webp")}" width="600" height="1304" autoplay muted loop playsinline preload="auto" aria-label="{HERO_ALT}"></video></div></div>
</section>

<section class="band ss-row ss-dress">
{phone("saved.webp", "Saved places: San Juan at 85 degrees with Sunny in sunglasses, San Diego in the rain with Sunny under an umbrella, and Anchorage at 18 degrees with Sunny shivering in a scarf")}
<div class="ss-copy">
<h2>Sunny dresses for the weather.</h2>
<p>Sunglasses when it's hot. An umbrella when it rains. A scarf when it's cold. Fast asleep once the sun goes down.</p>
<p><strong>Twelve moods</strong>, one for every kind of sky.</p>
</div>
</section>

<section class="band ss-row ss-ahead">
<div class="ss-copy">
<h2>Sunny tells you what's coming.</h2>
<p>Rain on the way? Sunny says when, right under the temperature, so it never catches you out.</p>
<ul class="ss-says" aria-label="Things Sunny says">
<li>Rain likely around 1PM</li><li>Don't forget your umbrella.</li><li>Bundle up before you go.</li><li>Hold on to your hat.</li>
</ul>
</div>
{phone("rain.webp", "Today in San Diego: Sunny holding an umbrella above 61 degrees and Rain, with Rain for the next several hours, then the hourly forecast with the chance of rain for each hour")}
</section>

<section class="band ss-row ss-radar">
{phone("radar.webp", "Radar over Southern California: rain moving in from the Pacific, Sunny with his umbrella marking San Diego, a play button and the color key from Mist to Hail")}
<div class="ss-copy">
<h2>Live radar, with Sunny on your spot.</h2>
<p>See the last 45 minutes of rain, then press play to watch it move.</p>
<ul class="ss-key" aria-label="Radar color key">{"".join(f'<li><i style="background:{c}"></i>{n}</li>' for n, c in KEY)}</ul>
</div>
</section>

<section class="band ss-simple">
<h2>The simplicity is the feature.</h2>
<p>Everything you need and nothing you don't. A weather app for people who actually use weather apps.</p>
<dl>{"".join(f'<div><dt>{icon(k)}{t}</dt><dd>{d}</dd></div>' for k, t, d in SIMPLE)}</dl>
</section>'''

BAND = f'''<section class="band ss-join">
<svg class="ss-join-sunny" viewBox="-460 -460 920 920">{sunny("join")}</svg>
<h2>{SOON}</h2>
</section>'''
