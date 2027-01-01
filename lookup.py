"""The LookUp page (mavrom.com/lookup): Mavrom's iPhone weather app, where Sunny shows the weather.

LookUp is in early testing (not in the App Store), so the page collects waitlist sign-ups and names no price.
It uses the LookUp brand kit (better-weather/Design/LookUp Brand Kit.pdf): Deep Teal, Sun Cream, Sun Gold, Nunito
and Inter. Sunny and the wordmark are drawn from the app's own shapes (Mascot.swift, Wordmark.swift).
Every phone shows a real screen of the app from the iOS Simulator (cities chosen for their weather that day).
Leave Sunny's outfits off this page: some (Mickey ears) are other companies' marks."""
import hashlib, pathlib

ROOT = pathlib.Path(__file__).parent
CTA = 'Join the waitlist'  # opens the LookUp waitlist pop-up (NOTIFY below), never Calendly

def v(name):
    p = ROOT / 'assets/lookup' / name
    return f'assets/lookup/{name}?v={hashlib.sha1(p.read_bytes()).hexdigest()[:10]}'

# Sunny, smiling, in the app's geometry: a 1254-point square measured from his center (MascotArt in Mascot.swift)
_RAY = ('M0-451C26-451 43-434 62-406C77.3-383.5 95.5-346 95.5-322C95.5-302 80-291.3 60-294.5Q0-304-60-294.5'
        'C-80-291.3-95.5-302-95.5-322C-95.5-346-77.3-383.5-62-406C-43-434-26-451 0-451Z')
def sunny(cls='lu-sunny', label=None):
    a = f'role="img" aria-label="{label}"' if label else 'aria-hidden="true"'
    rays = ''.join(f'<path d="{_RAY}" transform="rotate({i * 45})"/>' for i in range(8))
    return (f'<svg class="{cls}" viewBox="-460 -460 920 920" {a}><g fill="#FFA72B">{rays}</g>'
            '<circle r="269" fill="#FFE19B"/><g transform="translate(0 -25)">'
            '<circle cx="-136" cy="24" r="55" fill="#003845"/><circle cx="136" cy="24" r="55" fill="#003845"/>'
            '<circle cx="-117" cy="0" r="13" fill="#fff"/><circle cx="155" cy="0" r="13" fill="#fff"/>'
            '<path d="M-51 90C-25.5 125.4 25.5 125.4 51 90" fill="none" stroke="#003845" stroke-width="27" stroke-linecap="round"/>'
            '</g></svg>')

# The LookUp lettering, from the app's Wordmark.swift: white Look, Sun Cream Up
def _ring(x0, x1, h0, h1):
    cx, rx, hx, hr = (x0 + x1) / 2, (x1 - x0) / 2, (h0 + h1) / 2, (h1 - h0) / 2
    return (f'M{cx - rx} 347.5a{rx} 93.5 0 1 0 {2 * rx} 0a{rx} 93.5 0 1 0 {-2 * rx} 0Z'
            f'M{hx - hr} 347.5a{hr} 43.5 0 1 0 {2 * hr} 0a{hr} 43.5 0 1 0 {-2 * hr} 0Z')
WORDMARK = ('<svg class="lu-word" viewBox="669 168 1202 360" role="img" aria-label="LookUp"><g fill="#fff">'
            '<rect x="699" y="201" width="62" height="234" rx="25"/><rect x="699" y="380" width="153" height="55" rx="25"/>'
            f'<path fill-rule="evenodd" d="{_ring(853, 1043, 906, 992)}{_ring(1050, 1240, 1102, 1188)}"/>'
            '<rect x="1254" y="198" width="57" height="239" rx="25"/>'
            '<path d="M1306 360L1383 285M1326 330L1390 409" stroke="#fff" stroke-width="56" stroke-linecap="round"/></g>'
            '<g fill="#FFE3AA"><path d="M1461 231V342C1461 387 1491 412.5 1531.5 412.5S1602 387 1602 342V231" fill="none" '
            'stroke="#FFE3AA" stroke-width="62" stroke-linecap="round" stroke-linejoin="round"/>'
            '<rect x="1651" y="257" width="57" height="241" rx="25"/>'
            f'<path fill-rule="evenodd" d="{_ring(1654, 1841, 1705, 1787)}"/></g></svg>')
LOCKUP = f'<span class="lu-lock">{sunny()}{WORDMARK}</span>'

def phone(name, alt, cls=''):
    return (f'<div class="sd-phone lu-phone {cls}"><div class="sd-screen"><img src="{v(name)}" width="600" height="1304" '
            f'alt="{alt}" loading="lazy" decoding="async"></div></div>')

HERO_ALT = ("LookUp open on an iPhone in San Diego: Sunny holding an umbrella in the rain, bobbing, hopping and laughing "
            "when tapped, above 61 degrees, Rain, and Rain for the next several hours")

# Little line icons in the app's style: rounded ends, one stroke weight
ICON = {
    'pin': '<path d="M12 21s-6.5-5.6-6.5-11a6.5 6.5 0 0 1 13 0c0 5.4-6.5 11-6.5 11z"/><circle cx="12" cy="10" r="2.4"/>',
    'star': '<path d="M12 3.5l2.6 5.3 5.9.9-4.3 4.1 1 5.8-5.2-2.7-5.2 2.7 1-5.8-4.3-4.1 5.9-.9z"/>',
    'clock': '<circle cx="12" cy="12" r="8.5"/><path d="M12 7.5V12l3 2"/>',
    'phone': '<rect x="6.5" y="2.5" width="11" height="19" rx="3"/><path d="M10.5 18.5h3"/>',
}
def icon(k):
    return f'<span class="lu-ic"><svg viewBox="0 0 24 24" aria-hidden="true">{ICON[k]}</svg></span>'

SIMPLE = [
    ('pin', 'Your spot first', 'Where you are is always at the top.'),
    ('star', 'Saved places', 'Add any city or zip code. Swipe left to remove one.'),
    ('clock', 'Hour by hour', 'The next hours and the days ahead, at a glance.'),
    ('phone', 'Made for iPhone', 'A real iPhone app. Fast, smooth and light.'),
]
KEY = [('Mist', '#8fb3bf'), ('Light', '#4fa8d8'), ('Moderate', '#e8b85c'), ('Heavy', '#d8573a'), ('Hail', '#a458c9')]

MAIN = f'''<section class="band lu-hero">
<div class="lu-hero-copy">
{LOCKUP}
<p class="lu-by">by <img src="assets/mavrom-logo-white.webp" width="480" height="76" alt="Mavrom"></p>
<h1>Weather with <em>personality.</em></h1>
<p class="lu-sub">Meet Sunny. One look at him and you know what the day holds.</p>
<p class="lu-go"><a class="btn lu-btn" href="#join" data-book="lookup-hero">{CTA}</a><span>Coming to iPhone.</span></p>
</div>
<div class="sd-phone lu-phone lu-hero-phone"><div class="sd-screen"><video src="{v("lu-sunny.mp4")}" poster="{v("lu-poster.webp")}" width="600" height="1304" autoplay muted loop playsinline preload="auto" aria-label="{HERO_ALT}"></video></div></div>
</section>

<section class="band lu-row lu-dress">
{phone("lu-saved.webp", "Saved places: San Juan at 85 degrees with Sunny in sunglasses, San Diego in the rain with Sunny under an umbrella, and Anchorage at 18 degrees with Sunny shivering in a scarf")}
<div class="lu-copy">
<h2>He dresses for the weather.</h2>
<p>Sunglasses when it's hot. An umbrella when it rains. A scarf when it's cold. Fast asleep once the sun goes down.</p>
<p><strong>Twelve moods</strong>, one for every kind of sky.</p>
</div>
</section>

<section class="band lu-row lu-ahead">
<div class="lu-copy">
<h2>He tells you what's coming.</h2>
<p>Rain on the way? Sunny says when, right under the temperature, so it never catches you out.</p>
<ul class="lu-says" aria-label="Things Sunny says">
<li>Rain likely around 1PM</li><li>Don't forget your umbrella.</li><li>Bundle up before you go.</li><li>Hold on to your hat.</li>
</ul>
</div>
{phone("lu-rain.webp", "Today in San Diego: Sunny holding an umbrella above 61 degrees and Rain, with Rain for the next several hours, then the hourly forecast with the chance of rain for each hour")}
</section>

<section class="band lu-row lu-radar">
{phone("lu-radar.webp", "Radar over Southern California: rain moving in from the Pacific, Sunny with his umbrella marking San Diego, a play button and the color key from Mist to Hail")}
<div class="lu-copy">
<h2>Live radar, with Sunny on your spot.</h2>
<p>See the last 45 minutes of rain, then press play to watch it move.</p>
<ul class="lu-key" aria-label="Radar color key">{"".join(f'<li><i style="background:{c}"></i>{n}</li>' for n, c in KEY)}</ul>
</div>
</section>

<section class="band lu-simple">
<h2>Simple on purpose.</h2>
<dl>{"".join(f'<div><dt>{icon(k)}{t}</dt><dd>{d}</dd></div>' for k, t, d in SIMPLE)}</dl>
</section>'''

BAND = f'''<section class="band lu-join" id="join">
{sunny("lu-join-sunny")}
<h2>Be one of the first to meet Sunny.</h2>
<p>LookUp is in early testing. Join the waitlist and we'll email you the day it's out.</p>
<a class="btn lu-btn" href="#join" data-book="lookup-join">{CTA}</a>
</section>'''

# The waitlist pop-up: the same form and sheet as BrandBuddy's (ids the script looks for), in LookUp's brand
def notify(close_icon):
    return f'''<dialog id="notify-dialog" class="lu-notify" aria-labelledby="nt-title" data-source="lookup" data-msg="LookUp waitlist.">
<button class="x" type="button" data-close aria-label="Close">{close_icon}</button>
<span class="nt-lock lu-lock">{sunny("lu-sunny nt-buddy")}{WORDMARK}</span>
<div id="nt-body">
<h2 id="nt-title">Join the waitlist.</h2>
<p>We'll email you the day LookUp is out.</p>
<form id="notify-form" novalidate>
<label for="nt-name">Name</label><input id="nt-name" name="name" autocomplete="name" autocapitalize="words" autocorrect="off" spellcheck="false" enterkeyhint="next" maxlength="120" required>
<label for="nt-email">Email</label><input id="nt-email" name="email" type="email" inputmode="email" autocomplete="email" autocapitalize="off" autocorrect="off" spellcheck="false" enterkeyhint="send" maxlength="200" required>
<div class="hp" aria-hidden="true"><label for="nt-co">Company</label><input id="nt-co" name="company" tabindex="-1" autocomplete="off"></div>
<button class="btn" type="submit">{CTA}</button>
<p id="nt-status" role="status"></p>
</form>
</div>
<div id="nt-done" hidden><h2 tabindex="-1">Thanks, <span id="nt-who"></span>.</h2><p>You're on the waitlist. We'll email you the day LookUp is out.</p><button class="btn" type="button" data-close>Close</button></div>
</dialog>'''
