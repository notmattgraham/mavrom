"""Copy for mavrom.com/start. Bracketed text is a placeholder Matt hasn't decided yet: keep it visible."""

CTA = 'Book your free discovery call'
PROOF = '<p class="ph">[PROOF PLACEHOLDER]</p>'

FEARS = [
    "I don't know what AI is, or where to start.",
    "It'll replace me. Or someone who knows it will.",
    "I'm not a tech person.",
    "I tried it. It was useless.",
    "It changes every week. Who can keep up?",
]

STEPS = [
    ('We go through your week',
     'Task by task, we sort your work: what AI can do, and what only you can do or want to keep.'),
    ('We build it with you',
     'Side by side, on your real tasks, one step at a time. You learn how it works. No tech background needed.'),
    ('You keep the kit',
     'Every prompt and template we build is yours to use, change and keep.'),
    ('You learn to check its work',
     'A short checklist for catching AI mistakes before you pass anything on.'),
    ('We stay with you for [LENGTH]',
     'Some things only break in real use. We check in and fix them with you.'),
]

CHANGES = [
    ('Account manager',
     'Monday starts with an endless inbox.',
     'AI sorts it and drafts routine replies. You send the ones that matter.'),
    ('Project coordinator',
     'You stay late writing up meeting notes.',
     'Notes become a summary and task list before you\'re back at your desk.'),
    ('Analyst in a first job',
     'Every report starts from a blank page.',
     'You start from a template. Your time goes to what the numbers mean.'),
    ('Team lead',
     'Someone brings up AI in a meeting and you go quiet.',
     'Someone brings up AI in a meeting and people look at you.'),
    ('Any job',
     'The work you like gets the leftover time.',
     'The work you like gets your best hours.'),
]

FOR = [
    'You want to keep your job and get better at it.',
    'You\'re not technical and don\'t want to be.',
    'You tried AI, got something generic and gave up.',
    'You\'d rather learn on real work than watch videos.',
    'You\'re early in your career and want an edge, or further along and want to stay ahead.',
]

NOT_FOR = [
    'You want to build AI software. This is about using it.',
    'You want a promise your job is safe forever. Nobody can honestly make one.',
    'You want it done for you. This only works if you show up.',
    'You already use AI across most of your work.',
]

FAQ = [
    ('"I\'m not technical."',
     'Good. This is built for you. If you can write an email, you can do this. We go step by step, on your own tasks, with no jargon.'),
    ('"I don\'t have time."',
     'That\'s why to do it. We start with the tasks that eat most of your week, so the time comes back to you. The program runs [X days], [1:1 or small group].'),
    ('"Is my job too specific?"',
     'Specific is better. No generic tips. We work from what\'s on your plate. If a task really is yours alone, the audit says so, and that\'s worth knowing.'),
    ('"What if AI changes again?"',
     'It will. You\'ll know how your workflows fit together and how to check AI\'s work, so a new tool won\'t set you back to zero. And we check in for [LENGTH].'),
]

NOW = [
    'Every week you wait is another week of the same routine work.',
    'The people who learn this first get asked to lead it.',
    '[REASON TO ACT NOW, e.g. size of the first group or start date]',
]

li = lambda items: ''.join(f'<li>{t}</li>' for t in items)

MAIN = f'''<section class="band hero vsl-hero" data-field>
<h1>Worried AI is coming for your job?</h1>
{{VSL}}
<p>Learn to hand AI the routine parts of your job. Keep the work only you can do, and the work you like. Be the one at work who knows how.</p>
<a class="btn" href="#join" data-book="start-hero">{CTA}</a>
</section>
{{WEDGE}}
<section class="band light pain">
<h2>Sound familiar?</h2>
<div><ul class="fears">{''.join(f'<li>"{t}"</li>' for t in FEARS)}</ul>
<p>Most AI advice is written for engineers and investors, not for someone with a full inbox and a boss.</p>
<p>If you tried it and got something bland, that's not on you. It didn't know your job. Nobody showed it.</p></div>
</section>
<section class="band story">
<p class="big">AI won't replace people who know how to use it. It replaces the tasks they hand it.</p>
<div><p>You don't need a new career. You need the one you have, plus what AI does well.</p>
<p>Think of the first person on your team who figured out spreadsheets. Nobody replaced them. Everyone asked them for help.</p>
<p>Add AI to your job and you get faster at the dull parts and better at the parts that matter. That makes you harder to replace. Not impossible. Nobody can promise that. Harder.</p></div>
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
<p class="fine">Examples of what we aim for, not client results.</p>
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
<p>Be the person at work who knows how to use AI, in the job you have.</p></div>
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
