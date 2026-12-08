"""Builds every page of nickpowell.dev. Run from anywhere: python tools/build_site.py

Pages are written with "@@/" for the site root; page() swaps it for the right
prefix ("" at the root, "../" in demos/, "/" for 404.html) and points relative
.html links at the root too.
"""
import re
from pathlib import Path

OUT = Path(__file__).resolve().parent.parent
R = "@@/"
SITE = "https://nickpowell.dev/"
CSS_V = "20261208"
EMAIL = "nickapowell@pm.me"


def page(name, title, body, current="", desc="", og_desc=None, robots=None, ld=None):
    def nav(href, label):
        cur = ' aria-current="page"' if href == current else ""
        return f'<a href="{href}"{cur}>{label}</a>'
    html = f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<meta http-equiv="Content-Security-Policy" content="default-src 'self'; script-src 'self' 'unsafe-inline'; style-src 'self' 'unsafe-inline'; font-src 'self'; img-src 'self' data:; media-src 'self'; connect-src 'self'; object-src 'none'; base-uri 'self'; form-action 'self'">
<title>{title}</title>
{head_meta(name, title, desc, og_desc, robots, ld)}
<link rel="preload" href="{R}fonts/geist-latin.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{R}fonts/fonts.css?v=2">
<link rel="icon" href="{R}favicon.svg" type="image/svg+xml">
<link rel="stylesheet" href="{R}site.css?v={CSS_V}">
</head>
<body>
<header class="nav">
  <div class="wrap">
    <a class="brand" href="index.html">Nick Powell</a>
    <button class="menu" type="button" aria-expanded="false" aria-controls="mainnav">Menu</button>
    <nav aria-label="Main" id="mainnav">{nav("index.html", "Home")}{nav("work.html", "Work")}{nav("design.html", "Design")}{nav("index.html#how", "How it works")}</nav>
    <a class="pill g" href="#contact">Email me</a>
  </div>
</header>
<main class="wrap">
{body}
{CTA}
</main>
<footer><div class="wrap"><span>© 2026 Nick Powell · remote from the UK · <a href="https://www.linkedin.com/in/nicholas-powell-3364541a/" target="_blank" rel="noopener">LinkedIn</a></span><span>Built by hand, with a little help from AI</span></div></footer>
<dialog class="lb" id="lb"><form method="dialog"><button>Close</button></form><img alt=""></dialog>
<script>
document.querySelectorAll('.shot').forEach(b=>b.addEventListener('click',()=>{{const d=document.getElementById('lb');d.querySelector('img').src=b.dataset.full||b.querySelector('img').src;d.showModal()}}));
document.getElementById('lb').addEventListener('click',e=>{{if(e.target.id==='lb')e.target.close()}});
const mb=document.querySelector('.menu');mb.addEventListener('click',()=>{{const o=document.querySelector('.nav').classList.toggle('open');mb.setAttribute('aria-expanded',o);mb.textContent=o?'Close':'Menu'}});
document.querySelectorAll('#mainnav a').forEach(a=>a.addEventListener('click',()=>{{document.querySelector('.nav').classList.remove('open');mb.setAttribute('aria-expanded',false);mb.textContent='Menu'}}));
const c=document.getElementById('copy');if(c)c.addEventListener('click',()=>{{navigator.clipboard?.writeText('{EMAIL}');c.lastElementChild.textContent='Copied';setTimeout(()=>c.lastElementChild.textContent='Copy email',1600)}});
</script>
</body>
</html>
"""
    html = re.sub(r'href="(?!https?:|mailto:|#|/|@@/)([^"]+)"', r'href="@@/\1"', html)
    prefix = "/" if name == "404.html" else "../" * name.count("/")
    html = html.replace("@@/", prefix)
    (OUT / name).write_text(html, encoding="utf-8")


def head_meta(name, title, desc, og_desc, robots, ld):
    if robots:
        return f'<meta name="robots" content="{robots}">'
    url = SITE if name == "index.html" else SITE + name
    og_desc = og_desc or desc
    og_title = title.replace(", AI Tools Builder", " · AI Tools &amp; Automation Builder")
    out = [f'<meta name="description" content="{desc}">',
           '<meta property="og:type" content="website">',
           f'<meta property="og:title" content="{og_title}">',
           f'<meta property="og:description" content="{og_desc}">',
           f'<meta property="og:url" content="{url}">',
           f'<meta property="og:image" content="{SITE}images/og-card.jpg">',
           '<meta property="og:image:width" content="1200">',
           '<meta property="og:image:height" content="630">',
           '<meta name="twitter:card" content="summary_large_image">',
           f'<meta name="twitter:title" content="{og_title}">',
           f'<meta name="twitter:description" content="{og_desc}">',
           f'<meta name="twitter:image" content="{SITE}images/og-card.jpg">',
           f'<link rel="canonical" href="{url}">']
    if ld:
        out.append(f'<script type="application/ld+json">{ld}</script>')
    return "\n".join(out)


CTA = f"""<section class="cta" id="contact">
  <h2>Got a job that eats your week?</h2>
  <p>Email me the task. I'll reply in writing within 2 working days with an honest answer on whether AI can help and what it would take.</p>
  <div class="acts"><a class="pill g" href="mailto:{EMAIL}">Email me your task</a><span class="pill d">{EMAIL}</span></div>
</section>"""


def shot(src, alt, cls=""):
    c = f' {cls}' if cls else ""
    return f'<button class="shot{c}" type="button" data-full="{R}{src}"><img src="{R}{src}" alt="{alt}" loading="lazy"></button>'


# ---------------------------------------------------------------- projects
P = [
    dict(slug="inbox-triage", name="AI Inbox Triage", short="Inbox Triage", cat="Business automation", status="Live demo", g="g-purple",
         media=("img", "images/inbox-triage-shot.webp", "The AI Inbox Triage demo: a morning summary and emails labelled urgent, complaint and lead"),
         line="Labels every email, flags what's urgent and drafts replies for you to approve.",
         res="<b>12 emails</b> sorted in one click, 3 jobs flagged and a scam caught",
         demo=("demos/inbox-triage.html", "Try the live demo"),
         pbrl=["Small businesses lose hours a week finding the urgent emails, invoices and leads. I've handled customer emails and orders by hand for years, in IT support and in my own online shops.",
               "AI reads every email, labels it (urgent, lead, booking, invoice, complaint, spam), explains why, catches scams, drafts replies for a person to approve and writes a morning summary.",
               "12 emails sorted in one click: 3 jobs flagged for today (including a gas leak that gets safety steps first), 2 sales leads, an overdue supplier bill and a phishing scam caught.",
               "The AI should sort the inbox and write draft replies, but a person sends them. Safety issues, like a gas leak, always come first."],
         flow=["A new email arrives", "AI labels it and explains why", "It drafts a reply and a morning summary", "!You approve and send"],
         built="LLM classification · Email · Prompt design"),
    dict(slug="etsy-system", name="Etsy Research & Design System", short="Etsy System", cat="Etsy automation", status="Running 24/7", g="g-green",
         media=("img", "images/deck/today.webp", "The dashboard's Today view: products waiting for my approval, products in flight and the live Etsy and Printify connections"),
         line="Agents research niches, check profit and IP risk, design the product and write the listing.",
         res="<b>168</b> niche reports, <b>396</b> weak ideas dropped, <b>~100</b> listings live",
         pbrl=["A print-on-demand shop means finding niches that sell, checking trademarks, designing, listing and pricing every product by hand.",
               "A team of agents on a remote server that works 24/7. Dennis researches niches against real Etsy data, Matt checks profit and IP risk, and Buncs designs the product and writes the listing. Everything lands on a dashboard I built, where each product waits for me to approve, change or reject it.",
               "168 niche reports written, 396 weak or risky ideas dropped before any design work, and about 100 listings live. Matt, the manager agent, has handled 381 tasks.",
               "Dropping weak ideas early costs far less than designing them. 396 ideas were dropped before any design work began."],
         flow=["Dennis researches a niche", "Matt checks profit and IP risk", "Buncs designs it and writes the listing", "!You approve", "It goes live on Etsy"],
         built="Python · Etsy API · Printify API · Claude · Custom dashboard · Human approval",
         extra="etsy"),
    dict(slug="newsroom", name="AI Newsroom", short="AI Newsroom", cat="Multi-agent AI", status="Running", g="g-violet",
         media=("video", "videos/newsroom-brag.mp4", "images/newsroom-brag-poster.webp"),
         line="Three agents pick the stories, write and voice the script, and schedule the video on YouTube.",
         res="<b>24 feeds</b> checked every hour at no AI cost",
         pbrl=["A daily news channel means reading dozens of sites, scripting, editing and uploading, every day.",
               "One agent finds stories, one pitches the best, one writes and produces the video. A dashboard shows what's waiting for approval and what each run cost.",
               "24 news feeds checked every hour at no AI cost. I approve the pitch, the script and the upload, and the agents do the rest.",
               "The newsroom also posts to TikTok, and posting every hour got that account held back. Now the agents follow posting limits, and anything that fails waits for me instead of retrying on its own."],
         flow=["Walter checks 24 feeds", "Remy pitches the best story", "!You approve the pitch", "Kyle writes, voices and edits", "!You approve the upload"],
         built="Python · YouTube API · Voice cloning · Prompt design"),
    dict(slug="stream-clipper", name="Stream Clipper", short="Stream Clipper", cat="Video automation", status="Running", g="g-blue",
         media=("video", "videos/stream-clipper-demo.mp4", "images/stream-clipper-poster.webp"),
         line="Finds the best moments in a long stream and cuts them to vertical clips with AI titles.",
         res="A <b>7-hour</b> stream cut to <b>31</b> kept moments",
         pbrl=["Clipping a long stream for TikTok, Reels and Shorts means hours of scrubbing and reframing.",
               "It transcribes the stream and chat, finds the best moments, cuts 9:16 clips with the face-cam placed, and drafts titles. One key keeps or drops each clip.",
               "A 7-hour TheBurntPeanut stream was cut down to 31 kept moments, each with an AI title and caption. 25 finished vertical clips are in the library so far.",
               "The AI is good at finding good moments, but a person should still choose which clips get posted. That's why there's one key to keep or drop each clip."],
         flow=["Paste a VOD link", "It transcribes and scores every moment", "!You keep or drop", "It cuts 9:16 clips with AI titles", "!You post"],
         built="Node.js · FFmpeg · Speech-to-text · Claude API",
         credit="Demo recorded on my own PC. Short excerpts of streams by HutchMF, lordkebun and TheBurntPeanut, shown to demonstrate the tool."),
    dict(slug="minecraft", name="Minecraft Video Studio", short="Minecraft Studio", cat="Content automation", status="Built", g="g-teal",
         media=("video", "videos/minecraft-demo.mp4", "images/minecraft-demo-poster.webp"),
         line="A bot builds a blueprint in-game while the app records it, then edits a finished build guide.",
         res="<b>6</b> finished build guides, recorded and edited with no input",
         pbrl=["Regular gameplay videos take hours of playing, recording, re-takes and editing.",
               "An app for my Pixelboy Vs Craft channel. I give it a blueprint; a bot joins a Minecraft server and builds it block by block like a player, the game records it, and the app plans the camera shots, renders them and edits a finished video.",
               "6 finished build guides so far, each with a long video, a vertical short, thumbnails, a title and a description. Recording and editing run with no input from me.",
               "Changing too many things at once kept breaking the recording. Now I make one change at a time and test it on a small build first."],
         flow=["A blueprint goes in", "A bot builds it in-game", "The replay is recorded", "Camera shots are planned", "An edited video and short come out"],
         built="Game bot · Screen recording · Video editing · Automation",
         extra="minecraft"),
]
DESIGN = dict(slug="design", name="Design agents", g="g-dusk", line="Agents design YouTube channel kits, thumbnails and Twitch stream packs.",
              res="Live on YouTube for <b>XP Bites</b> and <b>Pixelboy Vs Craft</b>", status="3 agents", img="images/design/xp-bites-banner.webp")


def media_block(p, tag=None):
    kind, a, b = p["media"]
    t = f'<span class="tag">{tag}</span>' if tag else ""
    if kind == "video":
        inner = f'<video src="{R}{a}" poster="{R}{b}" controls muted playsinline preload="metadata"></video>'
    else:
        inner = f'<img src="{R}{a}" alt="{b}">'
    return f'<div class="stage {p["g"]}">{t}<div class="win">{inner}</div></div>'


def project_page(i, p):
    labels = ["Problem", "Built", "Result", "Learned"]
    pbrl = "".join(f'<div class="{"res " + p["g"] if l == "Result" else ""}"><dt>{l}</dt><dd>{t}</dd></div>' for l, t in zip(labels, p["pbrl"]))
    flow = "".join(f'<li class="you">{s[1:]}</li>' if s.startswith("!") else f"<li>{s}</li>" for s in p["flow"])
    has_you = any(s.startswith("!") for s in p["flow"])
    demo = f'<div class="acts" style="margin-top:28px"><a class="pill g" href="{p["demo"][0]}">{p["demo"][1]}</a></div>' if p.get("demo") else ""
    built = "".join(f"<span>{x}</span>" for x in p["built"].split(" · "))
    extra = EXTRAS.get(p.get("extra", ""), "")
    credit = f'<p class="credit">{p["credit"]}</p>' if p.get("credit") else ""
    nxt = (P + [DESIGN])[(i + 1) % (len(P) + 1)]
    nxt_href = "design.html" if nxt["slug"] == "design" else f'{nxt["slug"]}.html'
    body = f"""
<a class="crumb" href="work.html">← All work</a>
<section class="phead">
  <h1 class="mega">{p["name"].replace("&", "&amp;")}</h1>
  <div class="meta"><span>{p["cat"]}</span><span class="live">{p["status"]}</span></div>
  <p class="lede">{p["line"]}</p>
  {demo}
</section>
{media_block(p)}
<dl class="pbrl">{pbrl}</dl>
<h2 class="sub">How it works</h2>
<ol class="track">{flow}</ol>
{'<p class="note-line">Green steps are the ones a person does.</p>' if has_you else ''}
<div class="built"><b>Built with</b><div class="tags">{built}</div></div>
{credit}
{extra}
<div class="next">
  <a href="work.html"><span>Back to</span><strong>All work</strong></a>
  <a class="n {nxt["g"]}" href="{nxt_href}"><span>Next project →</span><strong>{nxt["name"].replace("&", "&amp;")}</strong></a>
</div>"""
    page(f'{p["slug"]}.html', f'{p["name"].replace("&", "&amp;")} · Nick Powell', body, "work.html", DESC[p["slug"]])


DESC = {
    "inbox-triage": "AI reads every email, labels it, flags what's urgent, catches scams and drafts replies for a person to approve. Try the live demo.",
    "etsy-system": "AI agents that research Etsy niches, check profit and IP risk, design products and write listings, with approval on every one.",
    "newsroom": "Three AI agents take gaming news from 24 feeds to a scheduled YouTube upload, with a person approving each step.",
    "stream-clipper": "A long stream in, vertical clips out: transcribed, the best moments found, cut to 9:16 with AI titles.",
    "minecraft": "A bot builds a blueprint in Minecraft, the game records it, and the app edits a finished build guide.",
}
LD = ('{"@context": "https://schema.org", "@type": "Person", "name": "Nick Powell", "jobTitle": "AI Tools & Automation Builder", '
      '"url": "https://nickpowell.dev/", "image": "https://nickpowell.dev/images/nick-powell.webp", "email": "mailto:nickapowell@pm.me", '
      '"sameAs": ["https://www.linkedin.com/in/nicholas-powell-3364541a/"], "address": {"@type": "PostalAddress", "addressCountry": "GB"}, '
      '"knowsAbout": ["AI agents", "Automation", "Prompt engineering", "Etsy", "Video automation", "Python"]}')


etsy_designs = [("wild-swimmer", "Wild Swimmer t-shirt"), ("krampus", "Krampus folk-horror tee"), ("allotment", "Local Allotment Crew"), ("moon-fox", "Fox and moon sweatshirt"),
                ("garden-birds", "British garden birds"), ("fly-agaric", "Fly agaric sweatshirt"), ("folk-hare", "Folk-art hare"), ("trail-crew", "Local Trail Crew")]
EXTRAS = {
    "etsy": '<h2 class="sub">Designs the agents researched, drew and listed</h2><div class="gal c4">'
            + "".join(f'<figure>{shot(f"images/etsy/{s}.jpg", a)}<figcaption>{a}</figcaption></figure>' for s, a in etsy_designs)
            + '</div><h2 class="sub">Inside the dashboard</h2><div class="gal c3">'
            + "".join(f'<figure>{shot(f"images/deck/{s}.webp", c)}<figcaption>{c}</figcaption></figure>' for s, c in [("dennis", "Dennis, research"), ("matt", "Matt, manager"), ("buncs", "Buncs, products")])
            + "</div>",
    "minecraft": '<h2 class="sub">More finished build guides</h2><div class="gal c3">'
                 + "".join(f'<figure>{shot(f"images/minecraft/{s}.webp", c)}<figcaption>{c}</figcaption></figure>' for s, c in [("horse-stable", "Horse stable"), ("modern-house", "Modern house"), ("mine-entrance", "Mine entrance"), ("survival-house", "Survival house"), ("copper-robot", "Copper robot, a test build")])
                 + "</div>",
}

# ---------------------------------------------------------------- home
HOME = f"""
<section class="hero">
  <div class="meta" style="margin:0 0 28px"><span class="live">Taking on new projects</span><span>AI tools and automation · remote from the UK</span></div>
  <h1 class="mega">AI tools for the jobs nobody wants</h1>
  <div class="hrow">
    <p class="lede">I build <b>AI agents and automation</b> for small businesses, creators and online sellers. You approve every decision that matters.</p>
    <div class="acts">
      <a class="pill g" href="mailto:{EMAIL}?subject=Free%20workflow%20check">Email me your task</a>
      <button class="pill d" id="copy" type="button"><span class="dot">@</span><span>Copy email</span></button>
      <p class="avail">Open to freelance and full-time work, remote only. I reply within 2 working days.</p>
    </div>
  </div>
</section>
<div class="stage g-purple">
  <span class="tag">What I build · 45 seconds</span>
  <div class="win"><video src="{R}videos/what-i-build.mp4" poster="{R}images/what-i-build-poster.webp" controls muted playsinline preload="metadata"></video></div>
</div>

<div class="proof"><h2>Running right now, in my own Etsy operation</h2><a href="work.html">See every project →</a></div>
<div class="wall">
  <div><strong>12</strong><span>AI agents running 24/7</span></div>
  <div><strong>381</strong><span>tasks handled by my manager agent</span></div>
  <div><strong>~100</strong><span>Etsy listings live, researched by agents</span></div>
  <div><strong>168</strong><span>niche reports written by agents</span></div>
</div>

<section class="about" id="about">
  <img class="face" src="{R}images/nick-powell.webp?v=4" alt="Nick Powell" width="320" height="320">
  <div>
    <span class="k">About me</span>
    <h2>Hi, I'm Nick.</h2>
    <p>I've sold online since 2014, on Etsy, eBay and Amazon, and worked in IT support at Fujitsu and SCC, so I build for how a small business really runs.</p>
    <p>I design each system, direct AI coding agents like Claude and Codex to write the code, and test every piece on real data before it reaches you.</p>
    <div class="tags"><span>Based in the UK</span><span>Remote only</span><span>Everything by email</span><span>Replies within 2 working days</span></div>
  </div>
</section>

<h2 class="big" id="work">One builder for any repetitive job. <span>Six projects, all working.</span></h2>
<div class="caps">
  <a class="cap" href="inbox-triage.html">
    <div class="tx"><h3>Sort</h3><p>AI Inbox Triage labels every email, flags what's urgent and drafts replies.</p><span class="more">See the project →</span></div>
    <div class="vis g-purple"><div class="ui">
      <div class="row on"><span class="ic">!</span>Boiler leak, today?<span class="st w">Urgent</span></div>
      <div class="row"><span class="ic">£</span>Quote request, kitchen<span class="st ok">Lead</span></div>
      <div class="row"><span class="ic">✕</span>"Verify your account"<span class="st">Scam · moved</span></div>
      <div class="btnw">Review 4 drafted replies</div>
    </div></div>
  </a>
  <a class="cap" href="etsy-system.html">
    <div class="tx"><h3>List</h3><p>Etsy agents research, design and write listings. I approve each one.</p><span class="more">See the project →</span></div>
    <div class="vis g-green"><div class="ui">
      <div class="row"><span class="ic">1</span>Niche researched<span class="st ok">Done</span></div>
      <div class="row"><span class="ic">2</span>Profit &amp; IP risk<span class="st ok">Passed</span></div>
      <div class="row on"><span class="ic">3</span>Design &amp; listing<span class="st w">Awaiting approval</span></div>
      <div class="btnw">Approve &amp; publish</div>
    </div></div>
  </a>
  <a class="cap" href="stream-clipper.html">
    <div class="tx"><h3>Clip</h3><p>Stream Clipper turns a 7-hour stream into vertical clips with AI titles.</p><span class="more">See the project →</span></div>
    <div class="vis g-blue"><div class="ui">
      <div class="lab">Moment 14 of 31 · 02:41:08</div>
      <div class="fld">"He did NOT just land that"</div>
      <div class="row on" style="margin-top:8px"><span class="ic">K</span>Keep<span class="st ok">✓ Kept</span></div>
      <div class="row"><span class="ic">D</span>Drop<span class="st">press D</span></div>
    </div></div>
  </a>
</div>

<div class="proof" style="margin-top:120px"><h2>Also for creators: content that makes itself</h2><a href="work.html">See every project →</a></div>
<div class="feat">
  <div class="copy"><span class="k">Content automation</span><h3>A daily news channel, run by three agents</h3><p>They find the stories, write and voice the script, and schedule the video. I approve the pitch and the upload.</p><a class="more" href="newsroom.html">See how it works →</a></div>
  <div class="pic g-violet"><video src="{R}videos/newsroom-brag.mp4" poster="{R}images/newsroom-brag-poster.webp" controls muted playsinline preload="metadata" aria-label="21-second film: the Newsroom has made 108 videos with one person approving"></video></div>
</div>
<div class="feat r">
  <div class="copy"><span class="k">Branding</span><h3>Brand kits designed and checked by agents</h3><p>Channel banners, thumbnails and stream packs, checked against each platform's sizes before I approve them.</p><a class="more" href="design.html">See the designs →</a></div>
  <div class="pic g-dusk"><img src="{R}images/design/xp-bites-banner.webp" alt="XP Bites channel banner"></div>
</div>
<div class="feat">
  <div class="copy"><span class="k">Content automation</span><h3>Hours of recording and editing, done by a bot</h3><p>Minecraft Video Studio records a bot building a blueprint, then edits a finished guide, a short and thumbnails.</p><a class="more" href="minecraft.html">Watch the demo →</a></div>
  <div class="pic g-teal"><img src="{R}images/minecraft-demo-poster.webp" alt="Minecraft Video Studio"></div>
</div>

<h2 class="big" id="how">Start small. <span>See it work before you commit.</span></h2>
<div class="steps">
  <div class="step"><span class="n">1</span><h3>Workflow check</h3><p>Email me the job: how it's done today and roughly how long it takes. I'll reply with what I'd build and how long it would take. Free.</p><span class="note">By email, no calls</span></div>
  <div class="step"><span class="n">2</span><h3>Pilot build</h3><p>A small working version built on your real examples, so you see it work before you commit to more.</p><span class="note">Fixed price from £495, agreed up front</span></div>
  <div class="step"><span class="n">3</span><h3>Full build and handover</h3><p>Built properly, with approvals and checks: AI suggests, you decide. You get the tool, instructions and support.</p><span class="note">Support by email</span></div>
</div>
<div class="ideas">
  <div class="idea"><h3>Inbox and admin assistant</h3><p>Sorts email, drafts replies and pulls invoice details into a spreadsheet.</p><em>Small businesses, trades, agencies</em></div>
  <div class="idea"><h3>Customer support bot</h3><p>Answers common questions from your own documents and hands tricky ones to a person.</p><em>Shops, services, software</em></div>
  <div class="idea"><h3>Content repurposing</h3><p>Turns one long video or podcast into clips, captions and social posts.</p><em>Creators, coaches, marketers</em></div>
  <div class="idea"><h3>Research and lead finder</h3><p>Agents research companies or topics and hand you a short, sourced brief.</p><em>Sales, recruiters, founders</em></div>
  <div class="idea"><h3>Automatic reports</h3><p>Pulls numbers from your tools each week and writes a plain-English summary.</p><em>Managers, owners</em></div>
  <div class="idea"><h3>Custom internal tool</h3><p>A small web app shaped around how your team already works.</p><em>Any team with a repeat task</em></div>
</div>

<h2 class="big" id="experience">Selling online since 2014. <span>Building with AI since 2025.</span></h2>
<div class="two">
  <div class="card exp">
    <h3>Experience</h3>
    <ol>
      <li><time>2025 – now</time><div><b>Independent AI tools builder</b><span>AI Newsroom, Stream Clipper, the Etsy system, Minecraft Video Studio and AI Inbox Triage</span></div></li>
      <li><time>2014 – now</time><div><b>Owner, Layers In Motion on Etsy</b><span>Design, 3D model and print home decor; run listings, service and shipping</span></div></li>
      <li><time>2018 – 2024</time><div><b>Self-employed, eBay and Amazon</b><span>Sourced products, built shopfronts, priced from sales trends</span></div></li>
      <li><time>2016</time><div><b>Service Desk Analyst, SCC Plc at MBDA</b><span>On-site IT support, Office 365, call logging and escalation</span></div></li>
      <li><time>2014 – 2015</time><div><b>Customer Service Technician, Fujitsu</b><span>Remote first-line support and weekly SLA reports</span></div></li>
    </ol>
  </div>
  <div class="card">
    <h3>Skills and tools</h3>
    <h4>AI and prompting</h4>
    <div class="tags"><span>Prompt engineering</span><span>Multi-agent design</span><span>Claude, Codex, Grok</span><span>LLM classification</span><span>Speech-to-text</span><span>Voice cloning</span></div>
    <h4>Building</h4>
    <div class="tags"><span>Python</span><span>Node.js</span><span>FFmpeg</span><span>YouTube API</span><span>Web dashboards</span><span>HTML &amp; CSS</span></div>
    <h4>Business and IT</h4>
    <div class="tags"><span>Etsy, eBay, Amazon</span><span>Pricing &amp; margins</span><span>Fulfilment</span><span>Customer service</span><span>IT support</span><span>Excel &amp; Access</span><span>3D printing</span></div>
  </div>
</div>"""

# ---------------------------------------------------------------- work


def work_card(p, href, img):
    return f"""<a class="proj" href="{href}">
  <div class="vis {p["g"]}"><img src="{R}{img}" alt="" loading="lazy"></div>
  <div class="tx"><div class="top"><h3>{p["name"].replace("&", "&amp;")}</h3><span class="status">{p["status"]}</span></div>
  <p>{p["line"]}</p><p class="res">{p["res"]}</p></div>
</a>"""


def card_img(p):
    kind, a, b = p["media"]
    return b if kind == "video" else a


WORK = f"""
<section class="phead" style="padding-top:72px">
  <h1 class="mega">Everything I've built</h1>
  <p class="lede">Five AI tools and a team of design agents. Each one shows the problem, what I built, the result and what I learned, with real screenshots and demo videos.</p>
</section>
<div class="grid">
{"".join(work_card(p, f'{p["slug"]}.html', card_img(p)) for p in P)}
{work_card(DESIGN, "design.html", DESIGN["img"])}
</div>"""

# ---------------------------------------------------------------- design


def bento(prefix, alts, profile="profile"):
    b, t, e, i, pr = alts
    return f"""<div class="bento">
  {shot(f"images/design/{prefix}-banner.webp", b, "wide")}
  {shot(f"images/design/{prefix}-{profile}.webp", pr, "sq")}
  {shot(f"images/design/{prefix}-thumbnail.webp", t)}
  {shot(f"images/design/{prefix}-end-screen.webp", e)}
  {shot(f"images/design/{prefix}-intro.webp", i)}
</div>"""


def kit(title, by, text, inner, g):
    return f"""<article class="kit {g}">
  <div class="kithead"><div><h2>{title}</h2><span class="by">{by}</span></div><p>{text}</p></div>
  {inner}
</article>"""


def inuse(img, alt, handle, url):
    return f'<figure class="inuse">{shot(img, alt)}<figcaption><span class="k">Live on YouTube</span><b>{handle}</b><a class="more" href="{url}" target="_blank" rel="noopener">Visit the channel →</a></figcaption></figure>'


jake = f"""<div class="bento">
  {shot("images/design/jake-starting-soon.webp", "Starting soon screen styled as step 1 of an instruction manual", "wide")}
  {shot("images/design/jake-profile-picture.webp", "Cardboard-box mascot profile picture", "sq")}
  {shot("images/design/jake-brb.webp", "Be right back screen")}
  {shot("images/design/jake-stream-ending.webp", "Stream ending screen")}
  {shot("images/design/jake-offline.webp", "Offline screen")}
</div>
<div class="gal c3" style="margin-top:12px">
  <figure>{shot("images/design/jake-emotes-badges.webp", "Seven emotes and six sub badges")}<figcaption>7 emotes and 6 sub badges</figcaption></figure>
  <figure>{shot("images/design/jake-alerts.webp", "Five stream alerts drawn as cardboard boxes")}<figcaption>5 stream alerts</figcaption></figure>
  <figure>{shot("images/design/jake-panels.webp", "Five channel panels")}<figcaption>5 channel panels</figcaption></figure>
</div>"""

finn = f"""<div class="qa">
  <figure>{shot("images/design/finn-alphabet-after.webp", "Thumbnail: Collect the Alphabet")}<figcaption>Full size, 1280×720</figcaption></figure>
  <figure><div class="sizes"><img src="{R}images/design/finn-alphabet-360.webp" alt="The thumbnail at 360px wide" width="360"><img src="{R}images/design/finn-alphabet-168.webp" alt="The thumbnail at 168px wide" width="168"></div><figcaption>Checked at 360px and 168px wide, and still readable</figcaption></figure>
</div>"""

DESIGN_PAGE = f"""
<a class="crumb" href="work.html">← All work</a>
<section class="phead">
  <h1 class="mega">Made by my design agents</h1>
  <p class="lede">I built AI agents that take a brief, design the artwork in code, check it against the platform's sizes and rules, then wait for my yes. Everything here was made by them, for my own channels and a demo Twitch brand.</p>
</section>
<div class="agents">
  <div class="agent g-dusk"><span class="av">F</span><span class="role">Thumbnail agent</span><h3>Finn</h3><p>YouTube thumbnails at 1280×720, readable at phone size, with a check before every draft.</p></div>
  <div class="agent g-violet"><span class="av">B</span><span class="role">Channel kit agent</span><h3>Bemo</h3><p>Full YouTube channel kits: banner, profile picture, thumbnail, intro, end screen, lower third and watermark.</p></div>
  <div class="agent g-blue"><span class="av">J</span><span class="role">Stream pack agent</span><h3>Jake</h3><p>Twitch stream packs: starting, BRB and offline screens, webcam frame, alerts, panels, emotes and sub badges.</p></div>
</div>
{kit("Collect the Alphabet", "Thumbnail by Finn", "A big title, one clear focal point and names that stay readable. Finn checks every draft at the sizes people actually see it: search results and the sidebar on a phone.", finn, "g-dusk")}
{kit("XP Bites", "Channel kit by Bemo", "A fast gaming-news channel: a lime “bitten” XP orb, hot pink and cyan on ink, and a tape-strip banner.",
     bento("xp-bites", ["XP Bites channel banner", "XP Bites thumbnail", "XP Bites end screen", "XP Bites intro card", "XP Bites profile picture"])
     + inuse("images/design/xp-bites-youtube.webp", "The XP Bites YouTube channel page", "@XPbitesNews", "https://www.youtube.com/@XPbitesNews"), "g-violet")}
{kit("NoInstructionsIncluded", "Twitch pack by Jake", "A full stream pack for a demo channel, built around flat-pack chaos: every screen is a page from an instruction manual, with a cardboard-box mascot and one leftover pink screw.", jake, "g-blue")}
<details class="morekits">
  <summary>3 more channel kits by Bemo: Pixelboy Vs Craft, Lost Sock Studio and TwitchPicks</summary>
  <div class="inner">
  {kit("Pixelboy Vs Craft", "Channel kit by Bemo", "A Minecraft builds channel: the existing mascot kept untouched, pixel type and a night-sky block world.",
       bento("pixelboy", ["Pixelboy Vs Craft banner", "Pixelboy Vs Craft thumbnail", "Pixelboy Vs Craft end screen", "Pixelboy Vs Craft intro", "Pixelboy Vs Craft profile picture"])
       + inuse("images/design/pixelboy-youtube.webp", "The Pixelboy Vs Craft YouTube channel page", "@PixelboyVsCraft", "https://www.youtube.com/@PixelboyVsCraft"), "g-purple")}
  {kit("Lost Sock Studio", "Channel kit by Bemo", "An indie games channel built around the existing sock emblem: navy stripes with warm yellow and red.",
       bento("lost-sock", ["Lost Sock Studio banner", "Lost Sock Studio thumbnail", "Lost Sock Studio end screen", "Lost Sock Studio intro", "Lost Sock Studio profile picture"]), "g-blue")}
  {kit("TwitchPicks", "Channel kit by Bemo", "A stream highlights channel: bold italic type, black and white with a gold-to-orange accent.",
       bento("twitchpicks", ["TwitchPicks banner", "TwitchPicks thumbnail", "TwitchPicks end screen", "TwitchPicks intro", "TwitchPicks profile picture"]), "g-dusk")}
  </div>
</details>"""

LOST = """
<section class="lost">
  <h1 class="mega">That page <span>isn't here</span></h1>
  <p class="lede" style="margin-top:28px">It may have moved. Everything I've built is on the home page and the work page.</p>
  <div class="acts" style="margin-top:32px"><a class="pill g" href="index.html">Go to the home page</a><a class="pill d" href="work.html">See all projects</a></div>
</section>"""

# ---------------------------------------------------------------- inbox demo
# Emails and behaviour come straight from the live demo's <script>; only the look changes.
DEMO_SCRIPT = (OUT / "tools/inbox_demo_script.html").read_text(encoding="utf-8")

DEMO = """
<style>
  .demo-head{padding:28px 0 40px;display:grid;grid-template-columns:1.5fr 1fr;gap:56px;align-items:end}
  .demo-head .mega{font-size:clamp(46px,6.6vw,96px)}
  .howto{background:var(--card);border-radius:18px;padding:28px}
  .howto ol{margin:12px 0 0;padding-left:20px;display:grid;gap:6px;color:var(--mute)}
  .howto b{color:var(--text);font-weight:500}
  .small-label{font-size:13px;color:var(--dim)}
  .bar{display:flex;flex-wrap:wrap;gap:12px;align-items:center;justify-content:space-between;margin-bottom:16px;position:relative}
  .biz{display:flex;align-items:center;gap:12px}
  .biz .logo{width:44px;height:44px;border-radius:12px;display:grid;place-items:center;background:rgba(14,16,15,.85);font-weight:600}
  .biz b{display:block;font-weight:500}
  .biz span{font-size:14px;color:rgba(255,255,255,.8)}
  .actions{display:flex;gap:10px;flex-wrap:wrap}
  .btn{display:inline-flex;align-items:center;gap:8px;height:42px;padding:0 18px;border-radius:999px;border:0;font:500 14px var(--sans);cursor:pointer;background:rgba(14,16,15,.6);color:var(--text);transition:background .2s}
  .btn:hover{background:rgba(14,16,15,.8)}
  .btn-accent{background:var(--green);color:#fff}
  .btn-accent:hover{background:var(--green2)}
  .btn:disabled{opacity:.5;cursor:default}
  .demo-stage{border-radius:24px;background:var(--g-purple);padding:28px;position:relative}
  .summary{display:none;background:rgba(14,16,15,.92);border-radius:16px;padding:24px 26px;margin-bottom:14px}
  .summary.show{display:block;animation:fade .4s ease}
  .summary h3{font-size:30px;font-weight:500;letter-spacing:-.025em;margin:6px 0 12px;line-height:1.1}
  .summary ul{padding-left:18px;color:var(--mute);display:grid;gap:5px;font-size:15px}
  .summary ul b{color:var(--text);font-weight:500}
  .counts{display:flex;flex-wrap:wrap;gap:8px;margin-top:18px}
  .filter{font:500 13px var(--sans);padding:7px 14px;border-radius:999px;border:0;background:var(--card2);color:var(--mute);cursor:pointer}
  .filter:hover{color:var(--text)}
  .filter.on{background:var(--text);color:var(--bg)}
  .app{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.1fr);border-radius:16px;overflow:hidden;background:#0b0d0c;border:1px solid rgba(255,255,255,.12);min-height:560px;box-shadow:0 30px 80px rgba(20,0,40,.45)}
  .list{border-right:1px solid var(--line);overflow:auto;max-height:720px}
  .mail{display:grid;grid-template-columns:auto 1fr;gap:4px 12px;width:100%;text-align:left;padding:14px 16px;border:0;border-bottom:1px solid var(--line);background:transparent;color:inherit;font:inherit;cursor:pointer;position:relative;transition:background .2s}
  .mail:hover{background:#141816}
  .mail.sel{background:#1a201d}
  .mail.sel::before{content:"";position:absolute;left:0;top:0;bottom:0;width:3px;background:var(--lime)}
  .av{grid-row:span 3;width:34px;height:34px;border-radius:50%;display:grid;place-items:center;font-size:12px;font-weight:500;background:var(--card2);color:var(--mute)}
  .row1{display:flex;justify-content:space-between;gap:8px;font-size:14px}
  .row1 b{font-weight:500;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
  .row1 time{color:var(--dim);font-size:13px;white-space:nowrap}
  .subj{font-size:14px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
  .snip{font-size:13px;color:var(--dim);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
  .lbl{display:inline-flex;align-items:center;gap:6px;font:500 12px var(--sans);padding:3px 10px;border-radius:999px;background:color-mix(in oklab,currentColor 16%,transparent);margin-right:6px;white-space:nowrap}
  .lbl i{width:6px;height:6px;border-radius:50%;background:currentColor}
  .tagline{margin-top:4px}
  .tagline .lbl{animation:pop .3s ease-out}
  .mail.scan::after{content:"";position:absolute;inset:0;background:linear-gradient(90deg,transparent,rgba(143,227,184,.18),transparent);animation:scan .5s linear}
  .mail.dim{opacity:.3}
  .L-urgent{color:#ff8a80} .L-lead{color:var(--lime)} .L-booking{color:#8cc4ff} .L-invoice{color:var(--amber)}
  .L-complaint{color:#ff9ccf} .L-feedback{color:#c7a8ff} .L-newsletter{color:#a4aca8} .L-spam{color:#a4aca8}
  .reader{padding:26px;overflow:auto;max-height:720px}
  .empty{height:100%;display:grid;place-items:center;text-align:center;color:var(--dim);font-size:15px;padding:40px}
  .reader h2{font-size:28px;font-weight:500;letter-spacing:-.025em;margin:6px 0;line-height:1.15}
  .from{font-size:14px;color:var(--mute);margin-bottom:16px}
  .body{white-space:pre-wrap;font-size:15px;background:var(--card);border-radius:12px;padding:16px 18px;margin:0 0 16px}
  .ai{background:var(--card);border-radius:12px;padding:16px 18px;margin-bottom:14px;animation:fade .35s ease}
  .ai .head{display:flex;align-items:center;justify-content:space-between;gap:10px;margin-bottom:12px}
  .ai dl{display:grid;grid-template-columns:auto 1fr;gap:8px 18px;font-size:15px}
  .ai dt{color:var(--dim)}
  .ai dd{margin:0}
  .draft{background:var(--g-purple);border-radius:14px;padding:16px;animation:fade .35s ease}
  .draft .small-label{color:rgba(255,255,255,.85)}
  .draft textarea{width:100%;min-height:170px;resize:vertical;background:rgba(14,16,15,.9);border:0;border-radius:10px;color:var(--text);font:15px/1.55 var(--sans);padding:14px;margin:10px 0 12px}
  .draft .btn{height:38px;font-size:13px}
  .note{font-size:14px;color:var(--mute);margin-top:10px}
  .waiting{font-size:15px;color:var(--mute);border:1px dashed var(--line2);border-radius:12px;padding:14px 16px}
  .toast{position:fixed;left:50%;bottom:24px;transform:translateX(-50%) translateY(20px);opacity:0;background:var(--text);color:var(--bg);padding:12px 20px;border-radius:999px;font-size:14px;transition:opacity .3s,transform .3s;pointer-events:none;max-width:calc(100% - 32px);text-align:center;z-index:30}
  .toast.show{opacity:1;transform:translateX(-50%) translateY(0)}
  .honest{display:grid;grid-template-columns:1fr 1fr;gap:16px;margin-top:16px}
  .honest p{background:var(--card);border-radius:18px;padding:28px;color:var(--mute)}
  .honest b{color:var(--text);font-weight:500;display:block;font-size:19px;margin-bottom:8px}
  @keyframes fade{from{opacity:0;transform:translateY(4px)}to{opacity:1;transform:none}}
  @keyframes pop{from{opacity:0;transform:scale(.8)}to{opacity:1;transform:none}}
  @keyframes scan{from{transform:translateX(-100%)}to{transform:translateX(100%)}}
  @media (max-width:900px){
    .demo-head,.honest{grid-template-columns:1fr;gap:24px}
    .demo-stage{padding:14px;border-radius:18px}
    .app{grid-template-columns:1fr}
    .list{border-right:0;max-height:none}
    .reader{border-top:1px solid var(--line);max-height:none;padding:18px 16px}
    .bar .actions{width:100%}.bar .actions .btn{flex:1;justify-content:center}
  }
  @media (prefers-reduced-motion:reduce){*{animation:none!important;transition:none!important}}
</style>
<a class="crumb" href="inbox-triage.html">← AI Inbox Triage</a>
<header class="demo-head">
  <div>
    <div class="meta" style="margin:0 0 24px"><span class="live">Live demo</span><span>AI Inbox Triage</span></div>
    <h1 class="mega">Your inbox, sorted before you've had a brew</h1>
  </div>
  <div class="howto">
    <span class="small-label">How to try it</span>
    <ol>
      <li>Press <b>Sort my inbox</b>.</li>
      <li>Read the morning summary at the top.</li>
      <li>Tap any email to see why it got its label, and the drafted reply.</li>
    </ol>
  </div>
</header>
<p class="lede" style="margin:-8px 0 40px;max-width:760px">A sample inbox for a made-up heating and plumbing firm. Watch AI read every email, label it, flag what can't wait and draft replies, ready for a person to check before anything is sent.</p>

<div class="demo-stage">
  <div class="bar">
    <div class="biz"><div class="logo">HH</div><div><b>Hartley Heating &amp; Plumbing</b><span>office@hartley-heating.example · 12 unread</span></div></div>
    <div class="actions">
      <button class="btn" id="reset" disabled>Reset</button>
      <button class="btn btn-accent" id="sort">Sort my inbox</button>
    </div>
  </div>
  <section class="summary" id="summary" aria-live="polite"></section>
  <div class="app">
    <div class="list" id="list" role="list"></div>
    <div class="reader" id="reader"><div class="empty">Pick an email to read it.<br>Sort the inbox first to see what the AI makes of it.</div></div>
  </div>
</div>

<div class="honest">
  <p><b>What's real here?</b>The emails are made up, so no one's private data is used. Claude read and labelled each one, and wrote the drafts, ahead of time. This page plays those results back, because a public web page can't safely hold an AI key.</p>
  <p><b>In the real tool</b>it connects to your Gmail or Outlook, runs on new mail as it arrives, applies the labels inside your inbox and saves replies as drafts. Nothing is sent until you press send.</p>
</div>
<div class="toast" id="toast" role="status"></div>
""" + DEMO_SCRIPT

if __name__ == "__main__":
    page("demos/inbox-triage.html", "AI Inbox Triage · Live demo", DEMO, "work.html",
         "Try it: watch AI sort a small business inbox, label every email, flag what's urgent and draft replies for a human to approve.")
    page("index.html", "Nick Powell, AI Tools Builder", HOME, "index.html",
         "I build custom AI tools and agents that automate real work: video pipelines, clipping tools, Etsy shop agents and inbox automation.",
         "AI tools and agents that take repetitive work off small businesses, creators and online sellers. Live demos, real results, a human approving what matters.",
         ld=LD)
    page("work.html", "Work · Nick Powell", WORK, "work.html",
         "Nick Powell's AI projects, demo videos and design work: inbox automation, stream clipping, multi-agent tools and channel branding.",
         "Case studies of Nick Powell's AI tools: problem, build, result. Live demo, demo video and real screenshots.")
    for i, p in enumerate(P):
        project_page(i, p)
    page("design.html", "Design work · Nick Powell", DESIGN_PAGE, "design.html",
         "Channel kits, thumbnails and Twitch stream packs made by Nick Powell's design agents.")
    page("404.html", "Page not found · Nick Powell", LOST, robots="noindex")
    print("built", sorted(f.name for f in OUT.glob("*.html")))
