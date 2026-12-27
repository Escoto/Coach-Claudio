# Settings for the Coach Claudio library website (Sphinx).
project = "Coach Claudio"
author = "Coach Claudio"

extensions = ["myst_parser"]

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
