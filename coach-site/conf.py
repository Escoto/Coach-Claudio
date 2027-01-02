# Settings for the Coach Claudio library website (Sphinx).
import re
from pathlib import Path

from docutils import nodes

project = "Coach Claudio"
author = "Coach Claudio"

extensions = ["myst_parser", "sphinx_sitemap", "sphinxext.opengraph"]

# Cards are shown inside their topic pages, so Sphinx does not build them alone.
exclude_patterns = ["_build", "*/cards", "cards-index.md", "research/template.md"]

# The home page shows the number of cards for each topic.
# They are counted at each build: {{ strength_goals }} is "3 cards".
here = Path(__file__).parent.parent / "coach-knowledge"
myst_enable_extensions = ["substitution"]
myst_substitutions = {}
for topic in here.glob("*/cards/*"):
    count = len(list(topic.glob("*.md")))
    myst_substitutions[topic.name.replace("-", "_")] = f"{count} card" + ("s" if count != 1 else "")

html_theme = "pydata_sphinx_theme"
html_title = "Coach Claudio"
html_theme_options = {
    "navbar_align": "left",
    "show_toc_level": 1,
    "secondary_sidebar_items": {"**": ["page-toc"], "index": []},
    "footer_start": ["site-footer"],
    "footer_end": [],
    "icon_links": [{
        "name": "GitHub",
        "url": "https://github.com/Escoto/Coach-Claudio",
        "icon": "fa-brands fa-github",
    }],
}
html_context = dict(myst_substitutions)  # the card counts, for landing.html

# These shelves have only one page, so the menu opens that page and not the list of cards.
# On these pages, and on the ones in card_box_pages, each card is a box with its summary and its ID.
# The index.md of the shelf stays for the coach. On the website, it sends visitors to the page.
one_page_shelves = {
    "recovery": "recovery/recovery-monitoring",
    "injury": "injury/injury-prevention",
}
html_context["one_page_shelves"] = one_page_shelves
card_box_pages = [*one_page_shelves.values(), "nutrition/nutrition"]
# The first page of these shelves shows a box for each topic.
topic_box_pages = ["training/index", "nutrition/index"]
# No left column on these pages: it would be empty, or repeat the topic boxes.
html_sidebars = {page: [] for page in ["safety", "research/index", *topic_box_pages, *one_page_shelves.values()]}
html_theme_options["secondary_sidebar_items"].update({page: [] for page in ["research/index", *topic_box_pages]})

# No "Show Source" link, and no raw Markdown files on the website.
html_show_sourcelink = False
html_copy_source = False

templates_path = ["_templates"]
html_static_path = ["_static"]
html_favicon = "_static/logo.svg"  # the icon in the browser tab
html_css_files = ["custom.css"]
html_js_files = ["theme-toggle.js"]
html_theme_options["logo"] = {
    "text": "Coach Claudio",
    "image_light": "_static/logo.svg",
    "image_dark": "_static/logo.svg",
}

# One light/dark button. A first visit follows the system.
html_theme_options["navbar_end"] = ["theme-toggle", "navbar-icon-links"]
html_context["default_mode"] = "auto"

# Search engines and link previews. A page without its own description in
# its header gets one from its first text.
html_baseurl = "https://coach-claudio.com/"
ogp_site_url = html_baseurl
html_extra_path = ["robots.txt"]
# Without this, the sitemap adds "en/" to each address, and those pages do not exist.
sitemap_url_scheme = "{link}"
# The home page has two addresses, "/" and "/index.html". home_page() gives search engines only "/".
sitemap_excludes = ["index.html", "search.html", "genindex.html"] + [f"{shelf}/index.html" for shelf in one_page_shelves]


# The evidence levels, from strong to weak. A paper page starts its "Evidence strength" with one of these names.
# The icons are in _templates/research.html, and the colors in custom.css.
evidence_levels = [
    {"id": "strong", "name": "Strong", "meaning": "Many good studies agree."},
    {"id": "moderate", "name": "Moderate", "meaning": "Several studies agree, but there are gaps."},
    {"id": "limited", "name": "Limited", "meaning": "Few studies, or small ones."},
    {"id": "disputed", "name": "Disputed", "meaning": "Studies do not agree, or later ones question the result."},
    {"id": "practice", "name": "Coaching practice", "meaning": "What coaches do. It does not show that it works."},
]


def read_papers():
    """Read the paper pages for the Research page. The build stops if a page has no year, level or topic."""
    index = (here / "research/index.md").read_text(encoding="utf-8")
    topics = [{"id": file, "name": re.sub(r":? Research Evidence$", "", name)}
              for name, file in re.findall(r"^- \[(.+)\]\(([\w-]+)\.md\)$", index, re.M)]
    topic_of = {}
    for topic in topics:
        text = (here / f"research/{topic['id']}.md").read_text(encoding="utf-8")
        topic_of.update({name: topic for name in re.findall(r"^sources/([\w-]+)$", text, re.M)})
    papers = []
    for file in (here / "research/sources").glob("*.md"):
        text = file.read_text(encoding="utf-8")
        title = re.search(r"^# (.+?) \((\d{4})\): (.+)$", text, re.M)
        strength = re.search(r"\*\*Evidence strength\*\* \| (.+)", text)
        level = next((x for x in evidence_levels if strength and strength[1].startswith(x["name"])), None)
        if not (title and level and file.stem in topic_of):
            raise ValueError(f"The Research page needs a year, an evidence level and a topic for {file.name}")
        papers.append({"page": f"research/sources/{file.stem}", "authors": title[1], "year": int(title[2]),
                       "title": title[3][0].upper() + title[3][1:], "level": level, "topic": topic_of[file.stem]})
    papers.sort(key=lambda paper: (-paper["year"], paper["authors"]))
    # The years of the chart. A long time without papers becomes one narrow column (None).
    years = []
    for year in sorted({paper["year"] for paper in papers}):
        missing = list(range(years[-1] + 1, year)) if years else []
        years += [None] if len(missing) > 3 else missing
        years.append(year)
    return {"papers": papers, "topics": topics, "years": years, "levels": evidence_levels}


def home_page(app, pagename, templatename, context, doctree):
    """Show index.md with landing.html. No "Next" link on it, and no "Previous" link back to it.
    The index of a one-page shelf sends visitors to its page."""
    if pagename == "training/index":  # the first page of the menu
        context["prev"] = None
    if pagename == "index":
        context["next"] = None
        context["pageurl"] = html_baseurl  # the canonical link
        context["metatags"] = context["metatags"].replace(f"{html_baseurl}index.html", html_baseurl)  # og:url
        app.sitemap_links.put(("", None))  # the sitemap: an empty path and no date
        return "landing.html"
    if pagename == "research/index":
        context.update(read_papers())
        return "research.html"
    shelf = pagename.removesuffix("/index")
    if shelf != pagename and shelf in one_page_shelves:
        context["target"] = one_page_shelves[shelf]
        context["target_url"] = f"{html_baseurl}{one_page_shelves[shelf]}.html"
        return "redirect.html"


def card_boxes(app, doctree):
    """Give each card its box, its summary and its ID."""
    page = app.env.docname
    if page not in card_box_pages:
        return
    for file in (here / page).parent.glob("cards/*/*.md"):
        header = file.read_text(encoding="utf-8").split("---")[1]
        card = re.search(r"^id: *(.+)$", header, re.M)[1].strip()
        summary = re.search(r"^summary: *(.+)$", header, re.M)[1].strip()
        for section in doctree.findall(nodes.section):
            if card.replace(".", "-") in section["ids"]:
                section["classes"].append("card-box")
                section.insert(1, nodes.paragraph("", summary, classes=["card-summary"]))
                section.insert(2, nodes.paragraph("", card, classes=["card-id"]))
    # "See also" comes after a line at the end of the page. Take it out of the last box.
    for line in list(doctree.findall(nodes.transition)):
        box = line.parent
        if "card-box" in box["classes"]:
            after = box.children[box.index(line) + 1:]
            for node in [line, *after]:
                box.remove(node)
            box.parent.extend(after)


# The home page repeats these limits and results. If one changes, the build stops:
# then update _templates/landing.html, and _static/readiness.js for the readiness check.
for page, texts in {
    "training/cards/thresholds/readiness.md": ["| Readiness < 40 | Easy at most |", "| Readiness 40-60 | Reduce |", "| Readiness 60-80 | Execute |", "| Readiness > 80 | Key session |"],
    "training/cards/thresholds/acwr.md": ["| < 0.8 | Undertrained |", "| 0.8 - 1.3 | Optimal |", "| 1.3 - 1.5 | Caution |", "| > 1.5 | Warning |"],
    "training/cards/strength-sets/weekly-sets.md": ["| 5-10 | The most gain for each set |"],
    "research/sources/pmid-41343037.md": ["67 studies with 2,058 people", "Limited for the exact set numbers."],
}.items():
    content = (here / page).read_text(encoding="utf-8")
    for text in texts:
        if text not in content:
            raise ValueError(f"The home page no longer matches {page}: {text}")


def topic_boxes(app, doctree, page):
    """Show the first page of a shelf as boxes, one for each topic, with a filter for the type of athlete.
    In a list line, the summary is the main text and the card ID is a small label."""
    if page not in topic_box_pages:
        return
    for group in [s for s in doctree.findall(nodes.section) if isinstance(s.parent.parent, nodes.document)]:
        topics = [node for node in group.children if isinstance(node, nodes.section)]
        athlete = group["ids"][0].split("-")[0]  # general, strength, endurance or hybrid
        group["classes"] += ["topic-group", f"for-{athlete}"]
        for topic in topics:
            topic["classes"].append("topic-box")
            group.remove(topic)
            for line in topic.findall(nodes.list_item):
                link = next(line.findall(nodes.reference))
                card = link.astext()
                summary = line.astext().removeprefix(f"{card}: ")
                link.children = []
                link += [nodes.inline("", summary, classes=["card-summary"]), nodes.inline("", card, classes=["card-id"])]
                line.children = []
                line += nodes.paragraph("", "", link)
        group += nodes.container("", *topics, classes=["topic-boxes"])
    title = next(doctree.findall(nodes.section))
    title.insert(2, nodes.raw("", (Path(__file__).parent / "_templates/athlete-filter.html").read_text(encoding="utf-8"), format="html"))


def setup(app):
    app.connect("html-page-context", home_page)
    app.connect("doctree-read", card_boxes)
    app.connect("doctree-resolved", topic_boxes)
