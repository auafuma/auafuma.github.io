"""Build one page per project (newsroom.html, stream-clipper.html, ...) and design.html from work.html.

work.html is the source: edit a project there, then run
    python tools/build_project_pages.py
and every project page is rebuilt to match.
"""
import html
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
work = open(os.path.join(ROOT, "work.html"), encoding="utf-8").read()

head_end = work.index("<main>") + len("<main>")
head = work[:head_end]
tail = work[work.index("  <!-- contact -->"):]


def block(start_marker, end_marker):
    a = work.index(start_marker)
    return work[a:work.index(end_marker, a) + len(end_marker)]


def page(slug, title, desc, body):
    h = head
    h = h.replace("<title>Work · Nick Powell</title>", f"<title>{html.escape(title)} · Nick Powell</title>")
    h = h.replace('content="Work · Nick Powell"', f'content="{html.escape(title)} · Nick Powell"')
    h = re.sub(r'(<meta (?:name|property)="(?:og:|twitter:)?description" content=")[^"]*"', rf'\g<1>{html.escape(desc)}"', h)
    h = h.replace('content="https://nickpowell.dev/work.html"', f'content="https://nickpowell.dev/{slug}.html"')
    h = h.replace('<link rel="canonical" href="https://nickpowell.dev/work.html">', f'<link rel="canonical" href="https://nickpowell.dev/{slug}.html">')
    out = (h + "\n  <!-- Built from work.html by tools/build_project_pages.py: edit work.html, not this file -->\n"
           '  <div class="in">\n'
           '    <p class="crumb"><a class="link" href="work.html">All work</a></p>\n'
           + body + "\n  </div>\n\n" + tail)
    open(os.path.join(ROOT, f"{slug}.html"), "w", encoding="utf-8", newline="\n").write(out)


PROJECTS = {
    "etsy-system": ("Etsy Research & Design System", "AI agents that research Etsy niches, check profit and IP risk, design products and write listings, with approval on every one."),
    "newsroom": ("AI Newsroom", "Three AI agents take gaming news from 24 feeds to a scheduled YouTube upload, with a person approving each step."),
    "stream-clipper": ("Stream Clipper", "A long stream in, vertical clips out: transcribed, the best moments found, cut to 9:16 with AI titles."),
    "minecraft": ("Minecraft Video Studio", "A bot builds a blueprint in Minecraft, the game records it, and the app edits a finished build guide."),
}
for slug, (title, desc) in PROJECTS.items():
    a = work.index(f'id="{slug}"')
    a = work.rindex("<article", 0, a)
    art = work[a:work.index("</article>", a) + len("</article>")]
    # On its own page the project name is the page heading.
    art = re.sub(r"<h2>(.*?)</h2>", r"<h1>\1</h1>", art, count=1)
    page(slug, title, desc, "    " + art)

design = block('<section id="design" class="case-study">', "</section>")
design = design.replace("<h2>Made by my design agents</h2>", "<h1>Made by my design agents</h1>", 1)
page("design", "Design work", "Channel kits, thumbnails and Twitch stream packs made by Nick Powell's design agents.", "    " + design)

# Old addresses that were shared before the Etsy projects were merged: send them to the new page.
REDIRECTS = {"command-deck": "etsy-system", "etsy-agents": "etsy-system"}
for old, new in REDIRECTS.items():
    open(os.path.join(ROOT, f"{old}.html"), "w", encoding="utf-8", newline="\n").write(
        f'<!doctype html>\n<html lang="en"><head><meta charset="utf-8"><title>Moved · Nick Powell</title>\n'
        f'<link rel="canonical" href="https://nickpowell.dev/{new}.html">\n'
        f'<meta http-equiv="refresh" content="0; url={new}.html"></head>\n'
        f'<body style="background:#f3f6f8;color:#14203a;font-family:Georgia,serif;padding:40px">This page has moved to <a style="color:inherit" href="{new}.html">{new}.html</a>.</body></html>\n')
print("built", len(PROJECTS) + 1, "pages and", len(REDIRECTS), "redirects")
