"""Build one page per project (command-deck.html, newsroom.html, ...) from work.html.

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
tail = work[work.index('<section>\n      <div class="contact">'):]
lightbox = re.search(r'\s*<dialog id="dg-lightbox".*?</dialog>', work, re.S).group(0)


def block(start_marker, end_marker):
    a = work.index(start_marker)
    return work[a:work.index(end_marker, a) + len(end_marker)]


def page(slug, title, desc, body):
    h = head
    h = h.replace("<title>Work · Nick Powell</title>", f"<title>{title} · Nick Powell</title>")
    h = h.replace('content="Work · Nick Powell"', f'content="{title} · Nick Powell"')
    h = re.sub(r'(<meta (?:name|property)="(?:og:|twitter:)?description" content=")[^"]*"', rf'\g<1>{html.escape(desc)}"', h)
    h = h.replace('content="https://auafuma.github.io/work.html"', f'content="https://auafuma.github.io/{slug}.html"')
    h = re.sub(r"<nav>.*?</nav>", ('<nav>\n      <a href="index.html">← Home</a>\n'
                                   '      <a href="work.html">All projects <span class="mono">→</span></a>\n'
                                   '      <a href="index.html#contact">Contact <span class="mono">→</span></a>\n    </nav>'), h, flags=re.S)
    out = (h + "\n    <!-- Built from work.html by tools/build_project_pages.py: edit work.html, not this file -->\n"
           '    <section class="case">\n'
           '      <a class="case-back mono" href="work.html">← All projects</a>\n'
           + body + "\n    </section>\n\n    " + tail)
    open(os.path.join(ROOT, f"{slug}.html"), "w", encoding="utf-8", newline="\n").write(out)


PROJECTS = {
    "command-deck": ("Command Deck", "One dashboard to run 12 AI agents 24/7, with approval on every step and a daily spend cap."),
    "newsroom": ("AI Newsroom", "Three AI agents take gaming news from 24 feeds to a scheduled YouTube upload, with a person approving each step."),
    "stream-clipper": ("Stream Clipper", "A long stream in, vertical clips out: transcribed, the best moments found, cut to 9:16 with AI titles."),
    "etsy-agents": ("Etsy Shop Agents", "AI agents that research niches, check profit and IP risk, design products and write Etsy listings for approval."),
    "minecraft": ("Minecraft Video Studio", "A bot builds a blueprint in Minecraft, the game records it, and the app edits a finished build guide."),
}
for slug, (title, desc) in PROJECTS.items():
    a = work.index(f'id="{slug}"')
    a = work.rindex("<article", 0, a)
    art = work[a:work.index("</article>", a) + len("</article>")]
    body = f'      <div class="projects">\n        {art}\n      </div>' + lightbox
    page(slug, title, desc, body)

design = block('<section id="design">', "</section>")
design_body = design[design.index("\n") + 1:design.rindex("</section>")].rstrip().replace("02 — Design work", "Design work")
page("design", "Design work", "Channel kits, thumbnails and Twitch stream packs made by Nick Powell's design agents.", design_body)
print("built", len(PROJECTS) + 1, "pages")
