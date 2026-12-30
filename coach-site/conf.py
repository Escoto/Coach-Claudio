# Settings for the Coach Claudio library website (Sphinx).
from pathlib import Path

project = "Coach Claudio"
author = "Coach Claudio"

extensions = ["myst_parser", "sphinx_sitemap", "sphinxext.opengraph"]

# Cards are shown inside their topic pages, so Sphinx does not build them alone.
exclude_patterns = ["_build", "*/cards", "research/template.md"]

# The home page shows the number of cards for each topic.
# They are counted at each build: {{ strength_goals }} is "3 cards".
here = Path(__file__).parent.parent / "coach-knowledge"
myst_enable_extensions = ["substitution"]
myst_substitutions = {}
for topic in here.glob("*/cards/*"):
    count = len(list(topic.glob("*.md")))
    myst_substitutions[topic.name.replace("-", "_")] = f"{count} card" + ("s" if count != 1 else "")

html_theme = "pydata_sphinx_theme"
html_title = "Coach Claudio Library \u2014 Coach Claudio"
html_additional_pages = {"index": "landing.html"}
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
html_context = {
    **myst_substitutions,
    "page_description": "Evidence-based training for endurance, strength and hybrid athletes: load, recovery, nutrition, injury prevention and the research behind it."
}

# No "Show Source" link, and no raw Markdown files on the website.
html_show_sourcelink = False
html_copy_source = False

templates_path = ["_templates"]
html_static_path = ["_static"]
html_css_files = ["custom.css"]
html_theme_options["logo"] = {
    "text": "Coach Claudio",
    "image_light": "_static/logo.svg",
    "image_dark": "_static/logo.svg",
}

# Light theme only, for now. To bring the dark theme back, delete these three
# lines and _static/force-light.js. The dark colors are still in custom.css.
html_context["default_mode"] = "light"
html_theme_options["navbar_end"] = ["navbar-icon-links"]
html_js_files = ["force-light.js"]

# Search engines and link previews. A page without its own description in
# its header gets one from its first text.
html_baseurl = "https://coach-claudio.com/"
ogp_site_url = html_baseurl
html_extra_path = ["robots.txt"]
# Without this, the sitemap adds "en/" to each address, and those pages do not exist.
sitemap_url_scheme = "{link}"
sitemap_excludes = ["search.html", "genindex.html", "landing.html"]


def no_links_with_home(app, pagename, templatename, context, doctree):
    """No "Next" link on the home page, and no "Previous" link back to it."""
    if pagename == "index":
        context["next"] = None
    if pagename == "safety":
        context["prev"] = None


# The home page repeats these limits and results. If one changes, the build stops:
# then update index.md, and _static/readiness.js for the readiness check.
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


def setup(app):
    app.connect("html-page-context", no_links_with_home)
