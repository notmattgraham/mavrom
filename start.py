"""Copy for mavrom.com/start. Bracketed text is a placeholder Matt hasn't decided yet: keep it visible."""

CTA = '[CTA, e.g. Join the waitlist / Book a free AI job audit]'
PROOF = '<p class="ph">[PROOF PLACEHOLDER]</p>'

FEARS = [
    "I don't really know what AI is, never mind where I'd start.",
    "It's going to replace me. Or someone who knows how to use it will.",
    "I'm not a tech person.",
    "I tried it once. What it gave me was useless.",
    "It changes every week. How is anyone supposed to keep up?",
]

STEPS = [
    ('We go through your actual week',
     'Task by task, we sort what you really do into two piles: what AI can do, and what only you can do or would rather keep.'),
    ('We build it with you',
     'We set up AI workflows on your real tasks, side by side, one step at a time. You do it with us, so you understand how it works. No tech background needed.'),
    ('You keep the kit',
     'Every prompt and template we build together is yours. Use it, change it, take it with you.'),
    ('You learn to check its work',
     'A short checklist for catching when AI gets something wrong, so you can trust what it hands you before you pass it on.'),
    ('We stay with you for [LENGTH]',
     'Some things only break once they run for real. We check in and fix them with you.'),
]

CHANGES = [
    ('Account manager',
     'Monday starts with an inbox you can\'t see the bottom of.',
     'AI sorts it and drafts the routine replies. You fix and send the ones that matter.'),
    ('Project coordinator',
     'You stay late writing up notes from meetings you already sat through.',
     'Notes become a summary and a task list before you\'re back at your desk.'),
    ('Analyst in a first job',
     'Every report gets built from a blank page.',
     'You start from a template that already knows the format. Your time goes to what the numbers mean.'),
    ('Team lead',
     'Someone brings up AI in a meeting and you go quiet.',
     'Someone brings up AI in a meeting and people look at you.'),
    ('Any job',
     'The parts of the work you like get whatever time is left over.',
     'The parts you like get the best hours of your day.'),
]

FOR = [
    'You have a job you want to keep, and get better at.',
    'You\'re not technical and don\'t want to become a programmer.',
    'You tried AI, got something generic, and gave up.',
    'You\'d rather learn on your real work than watch videos about it.',
    'You\'re early in your career and want an edge, or further along and want to stay ahead.',
]

NOT_FOR = [
    'You want to build AI software. This is about using it in your job, not making it.',
    'You want a promise that your job is safe forever. Nobody can honestly make that promise.',
    'You want it done for you while you watch. This only works if you show up and do it with us.',
    'You already use AI every day across most of your work.',
]

FAQ = [
    ('"I\'m not technical."',
     'Good. This is built for you. If you can write an email, you can do this. We go step by step, on your own tasks, and we skip the jargon.'),
    ('"I don\'t have time."',
     'That\'s the reason to do it. We start with the tasks that eat the most of your week, so the time you put in comes back to you. The program runs [X days], [1:1 or small group].'),
    ('"Is my job too specific?"',
     'Specific is better. We don\'t hand out generic tips. We work from what\'s actually on your plate. If a task really is one only you can do, the audit will say so, and that\'s worth knowing too.'),
    ('"What if AI changes again?"',
     'It will. You\'ll know how your workflows fit together and how to check what AI gives you, so a new tool doesn\'t send you back to zero. And we check in for [LENGTH] while it settles.'),
]

NOW = [
    'Every week you wait is another week of the same routine work.',
    'The people who learn this first are the ones asked to lead it.',
    '[REASON TO ACT NOW, e.g. size of the first group or start date]',
]

li = lambda items: ''.join(f'<li>{t}</li>' for t in items)

MAIN = f'''<section class="band hero">
<h1>Worried AI is coming for your job?</h1>
<div><p>Learn to hand AI the routine parts of the job you already have. Keep the work only you can do, and the work you like. Be the one at work who knows how to use it.</p>
<a class="btn" href="#join" data-book="start-hero">{CTA}</a></div>
</section>
{{WEDGE}}
<section class="band light pain">
<h2>Maybe some of this sounds familiar.</h2>
<div><ul class="fears">{''.join(f'<li>"{t}"</li>' for t in FEARS)}</ul>
<p>Most of what you read about AI is written for engineers and investors. Not for someone with a full inbox and a manager to answer to.</p>
<p>And if you tried it and got something bland, that's not on you. It didn't know your job. Nobody showed it.</p></div>
</section>
<section class="band story">
<p class="big">AI won't replace people who know how to use it. It replaces the tasks they hand it.</p>
<div><p>You don't need a new career. You need the one you have, plus the things AI does well.</p>
<p>Think of the person on your team who figured out spreadsheets first. Nobody replaced them. Everybody came to them for help.</p>
<p>Put AI on top of the job you already have and you get faster at the dull parts and better at the parts that matter. That makes you harder to replace. Not impossible. Nobody can promise that. Harder.</p></div>
</section>
<section class="band light steps">
<div class="steps-intro"><h2>How it works</h2>
<p>We do it with you, on your real job, until it runs without us.</p>
<dl class="terms"><div><dt>Format</dt><dd>[1:1 or small group]</dd></div><div><dt>Length</dt><dd>[X days]</dd></div><div><dt>Price</dt><dd>[PRICE]</dd></div></dl></div>
<ol>{''.join(f'<li><h3>{a}</h3><p>{b}</p></li>' for a, b in STEPS)}</ol>
</section>
<section class="band change">
<h2>What changes for you</h2>
<table>
<thead><tr><td></td><th scope="col">Before</th><th scope="col">After</th></tr></thead>
<tbody>{''.join(f'<tr><th scope="row">{r}</th><td data-h="Before">{a}</td><td data-h="After">{b}</td></tr>' for r, a, b in CHANGES)}</tbody>
</table>
<p class="fine">Examples of the kind of change we aim for, not client results.</p>
{PROOF}
</section>
<section class="band light fit">
<div><h2>Who it's for</h2><ul class="yes">{li(FOR)}</ul></div>
<div><h2>Who it's not for</h2><ul class="no">{li(NOT_FOR)}</ul></div>
</section>
<section class="band story promise">
<div><h2 class="kicker">Our guarantee</h2>
<p class="big">Do the work with us, and we don't stop until it saves you time.</p></div>
<div><p>Do the audit. Show up to the build sessions. If your workflow isn't saving you time every week, we keep working with you until it is.</p>
<p>We can't promise what your company will decide. We can promise you won't be left with something that doesn't work.</p></div>
</section>
<section class="band light how faq">
<h2>Questions</h2>
<dl>{''.join(f'<div><dt>{q}</dt><dd>{a}</dd></div>' for q, a in FAQ)}</dl>
</section>'''

BAND = f'''<section class="band join" id="join">
<div><h2>Hand AI the routine. Keep the work that's yours.</h2>
<p>Become the person at work who knows how to use AI, in the job you already have.</p></div>
<div><a class="btn dark" href="#join" data-book="start-final">{CTA}</a>
<ul>{li(NOW)}</ul>
{PROOF}</div>
</section>'''

ALT_HEROES = [
    ('Scared AI will make your job disappear?',
     'Learn to use it on the work you already do. Let it take the repetitive parts, and keep the parts that need you.'),
    ('Wondering if someone who knows AI will take your job?',
     'Be that someone. Learn to use AI on your real tasks and become the person your company comes to.'),
    ('Feel like AI is moving fast and you\'re standing still?',
     'You don\'t need a tech background or a new career. We show you how to put AI to work in the job you have, one step at a time.'),
]
