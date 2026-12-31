"""BrandBuddy's Privacy Policy, Terms of Service and Support page, word for word as Matt finalized them
(socialdash/appstore/drafts.md, sections 5 to 7, 2026-12-30). Change the wording only on Matt's say-so.
build.py renders each one at mavrom.com/brandbuddy-<key>. Apple's App Review links to these pages."""
TEXTS = {
    'privacy': """**BrandBuddy Privacy Policy**
Last updated: December 30, 2026

Eleven78 LLC ("we", "us") makes BrandBuddy. This policy explains what we collect, why, and your choices.

**What we collect**
- Account details: your email, name and password (stored hashed), or your Apple ID sign-in if you use Sign in with Apple.
- Your content: videos and audio you record or upload, and what we make from them (transcripts, edited videos, captions, hooks), plus notes you send us and your posting schedule and style choices.
- Linked social accounts: when you link Instagram, TikTok, YouTube or Facebook, we receive access to post on your behalf and to read your posts' views, followers and comments.
- Payments: handled by Stripe on our website. We do not receive or store your card number.
- Technical data: device push-notification token, IP address and server logs, for security and to keep the service working.

**How we use it**
To edit your videos, post them to the accounts you linked when you approve them, show your numbers, send you notifications you turned on, provide support, keep accounts secure, and bill your subscription. We do not sell your data and do not use it for advertising.

**Who processes it for us**
- Hosting and storage: Railway
- AI editing: Anthropic (Claude) receives transcripts and still frames of your videos to decide the edit. Anthropic does not use this data to train its models.
- Posting and social account connections: Zernio and the social platforms themselves
- Payments: Stripe
- Sign-in and notifications: Apple

Each receives only what it needs to do its part.

**How long we keep it**
For as long as your account is open. Delete your account in the app (Settings > Delete account) and we delete your account, videos and data, and unlink your social accounts, within 30 days, except where the law requires us to keep records (for example, billing records).

**Your choices**
You can delete your videos, unlink social accounts, turn off notifications and delete your account at any time. Residents of California and other places with privacy laws can ask us what we hold about them and ask us to delete it: write to support@mavrom.com.

**Children**
BrandBuddy is not for children under 13, and we do not knowingly collect their data.

**Changes**
We will post any change here and tell you in the app if it is significant.

**Contact**
Eleven78 LLC, 5616 Canvasback Place, Lakeland, FL 33805, support@mavrom.com""",
    'terms': """**BrandBuddy Terms of Service**
Last updated: December 30, 2026

By using BrandBuddy you agree to these terms with Eleven78 LLC.

1. **The service.** BrandBuddy edits videos you provide using automated tools, including AI, and posts them to accounts you link, when you approve them. Edits are made by software and may contain mistakes. Review each video before you approve it.
2. **Your account.** You must be at least 13 and give accurate information. Keep your sign-in secure. You are responsible for what happens under your account.
3. **Subscription.** BrandBuddy Creator is $39 per month, billed through Stripe on getbrandbuddy.com, and renews each month until you cancel. It includes BrandBuddy editing your videos and posting up to one video a day, on the days and at the time you choose. Cancel any time in the app (Settings > Plan > Manage) or from your Stripe receipt; you keep access until the end of the month you paid for. Payments are not refunded for partial months. We may change the price with at least 30 days' notice, and the new price applies from your next renewal.
4. **Your content.** You own the videos you provide and the edited videos. You give us permission to store, process, edit and post them only to run BrandBuddy for you. You confirm you have the rights to everything in your videos (people, music, brands) and that your posts follow each platform's rules.
5. **Acceptable use.** No illegal content, no content that violates others' rights, no spam, and no attempts to break or misuse the service. We may refuse to edit or post content that breaks platform rules, and may suspend accounts that break these terms.
6. **Linked platforms.** Posting depends on Instagram, TikTok, YouTube and Facebook. We are not responsible for their decisions, outages or changes.
7. **Ending.** You can delete your account at any time in the app. We may end the service with notice.
8. **Disclaimers.** BrandBuddy is provided "as is". We do not promise any number of views, followers or results.
9. **Limitation of liability.** To the extent the law allows, our total liability is limited to what you paid us in the 12 months before the claim.
10. **Law.** These terms are governed by the laws of the State of Florida. Disputes go to the state or federal courts in Polk County, Florida.
11. **Contact.** support@mavrom.com""",
    'support': """**BrandBuddy Support**
Questions, problems or feedback: support@mavrom.com. We answer within 1 business day.
- Cancel your subscription: Settings > Plan > Manage in the app, or the link in your Stripe receipt.
- Delete your account: Settings > Delete account in the app.
- Privacy: getbrandbuddy.com/privacy""",
}

import html, re

PAGES = {  # key: (browser title, link text in the footer, search description)
    'privacy': ('Privacy Policy | BrandBuddy', 'Privacy', "BrandBuddy's privacy policy: what Eleven78 LLC collects, why, who processes it, and your choices."),
    'terms': ('Terms of Service | BrandBuddy', 'Terms', "BrandBuddy's terms of service with Eleven78 LLC."),
    'support': ('Support | BrandBuddy', 'Support', 'BrandBuddy support: contact, cancelling a subscription and deleting an account.'),
}

def _inline(t):
    t = html.escape(t, quote=False)
    t = re.sub(r'\*\*(.+?)\*\*', r'<strong>\1</strong>', t)
    t = re.sub(r'\b([\w.+-]+@[\w-]+\.[\w.]+\w)', r'<a href="mailto:\1">\1</a>', t)
    # getbrandbuddy.com/privacy forwards to mavrom.com/brandbuddy for now, so the words stay and the link goes to the page itself
    return t.replace('getbrandbuddy.com/privacy', '<a href="/brandbuddy-privacy">getbrandbuddy.com/privacy</a>')

def render(key):
    """The text as HTML: the bold first line is the page's h1, bold lines alone are headings, - and 1. lines are lists."""
    lines = TEXTS[key].splitlines()
    out, lst = [], None
    def close():
        nonlocal lst
        if lst: out.append(f'</{lst}>'); lst = None
    for i, line in enumerate(lines):
        s = line.strip()
        m_ol = re.match(r'\d+\.\s+(.*)', s)
        if not s: close(); continue
        if i == 0 and re.fullmatch(r'\*\*.+\*\*', s):
            out.append(f'<h1>{html.escape(s[2:-2], quote=False)}</h1>'); continue
        if s.startswith('Last updated:'):
            close(); out.append(f'<p class="lg-date">{_inline(s)}</p>'); continue
        if re.fullmatch(r'\*\*[^*]+\*\*', s):
            close(); out.append(f'<h2>{html.escape(s[2:-2], quote=False)}</h2>'); continue
        kind, body = ('ul', s[2:]) if s.startswith('- ') else ('ol', m_ol.group(1)) if m_ol else (None, s)
        if kind:
            if lst != kind: close(); out.append(f'<{kind}>'); lst = kind
            out.append(f'<li>{_inline(body)}</li>')
        else:
            close(); out.append(f'<p>{_inline(body)}</p>')
    close()
    return '\n'.join(out)
