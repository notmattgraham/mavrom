"""SunnySide's Privacy Policy and Support page, word for word from the app's App Store drafts
(better-weather/AppStore/App Store drafts.md, sections "Privacy policy" and "Support page", January 2027).
Change the wording only on Matt's say-so: the facts match what the app does. build.py renders each one at
mavrom.com/sunnyside/<key>; the app's Settings screen and the App Store listing link to these addresses."""
import html, re

TEXTS = {
    'privacy': """**SunnySide Privacy Policy** (effective January 1, 2027)

SunnySide has no accounts, no ads and no analytics. We don't run a server and we don't receive your information.

**Location.** If you allow it, the app uses your location to show your weather. It is rounded to about a kilometer (half a mile) before it is used to request a forecast. If you allow widgets to use your location, they do the same. You can turn location off at any time in iPhone Settings and add cities by hand.

**Who the app talks to.** To show weather, the app sends requests directly to these services. Like any website, they can see your IP address.

- Open-Meteo receives the rounded location and saved places, to return forecasts. It says it deletes its logs after 90 days.
- Iowa State University and RainViewer receive the area of the radar map you are viewing.
- Apple provides the map, city search and city names.

**What stays on your phone.** Your saved places, settings and latest forecast. Deleting the app deletes them.

**Children.** The app does not knowingly collect personal information from children.

**Contact.** support@mavrom.com""",
    'support': """**SunnySide Support.** Questions or problems? Email support@mavrom.com.

- **It shows the wrong place, or says location is off:** iPhone Settings > Apps > SunnySide > Location > While Using the App.
- **The widget is out of date:** Open the app once to refresh it.
- **Change to Celsius or km/h:** Settings, the gear at the bottom right.""",
}

PAGES = {  # key: (browser title, link text in the footer, search description)
    'privacy': ('Privacy Policy | SunnySide', 'Privacy', "SunnySide's privacy policy: no accounts, no ads, no analytics, and what the app sends to show your weather."),
    'support': ('Support | SunnySide', 'Support', 'SunnySide support: contact, location, widgets and units.'),
}

def _inline(t):
    t = html.escape(t, quote=False)
    t = re.sub(r'\*\*(.+?)\*\*', r'<strong>\1</strong>', t)
    return re.sub(r'\b([\w.+-]+@[\w-]+\.[\w.]+\w)', r'<a href="mailto:\1">\1</a>', t)

def render(key):
    """The text as HTML. The bold start of the first line is the page's h1; what follows it on that line is the date
    when it is in brackets, else the first paragraph. - lines are a list; every other line is a paragraph."""
    lines = [l.strip() for l in TEXTS[key].splitlines()]
    first = re.match(r'\*\*(.+?)\*\*\s*(.*)', lines[0])
    out = [f'<h1>{html.escape(first.group(1), quote=False)}</h1>']
    rest = first.group(2)
    if rest:
        out.append(f'<p class="lg-date">{_inline(rest)}</p>' if rest.startswith('(') else f'<p>{_inline(rest)}</p>')
    lst = False
    for s in lines[1:]:
        if s.startswith('- '):
            if not lst: out.append('<ul>'); lst = True
            out.append(f'<li>{_inline(s[2:])}</li>')
            continue
        if lst: out.append('</ul>'); lst = False
        if s: out.append(f'<p>{_inline(s)}</p>')
    if lst: out.append('</ul>')
    return '\n'.join(out)
