# Settings for the Coach Claudio library website (Sphinx).
project = "Coach Claudio"
author = "Coach Claudio"

extensions = ["myst_parser", "sphinx_sitemap", "sphinxext.opengraph"]

# Cards are shown inside their topic pages, so Sphinx does not build them alone.
exclude_patterns = ["_build", "*/cards", "research/template.md"]

html_theme = "pydata_sphinx_theme"
html_title = "Coach Claudio"
html_theme_options = {
    "navbar_align": "left",
    "show_toc_level": 1,
    "use_edit_page_button": True,
    "icon_links": [{
        "name": "GitHub",
        "url": "https://github.com/Escoto/Coach-Claudio",
        "icon": "fa-brands fa-github",
    }],
}
html_context = {
    "github_user": "Escoto",
    "github_repo": "Coach-Claudio",
    "github_version": "main",
    "doc_path": "coach-knowledge",
}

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
sitemap_excludes = ["search.html", "genindex.html"]
