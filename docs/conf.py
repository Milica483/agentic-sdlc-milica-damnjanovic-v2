"""Sphinx configuration for the Conway's Game of Life documentation site."""

# -- Project information -----------------------------------------------------
project = "Conway's Game of Life"
copyright = "2026, Milica Damnjanovic"
author = "Milica Damnjanovic"
release = "1.0.0"

# -- General configuration ---------------------------------------------------
extensions = [
    "sphinx_wagtail_theme",
    "myst_parser",
    "sphinx_new_tab_link",
]

source_suffix = {
    ".rst": "restructuredtext",
    ".md": "markdown",
}

new_tab_link_show_external_link_icon = True

exclude_patterns = ["_build", "Thumbs.db", ".DS_Store"]

# -- Options for HTML output -------------------------------------------------
html_theme = "sphinx_wagtail_theme"
html_title = "Conway's Game of Life Documentation"

html_theme_options = {
    "project_name": "Conway's Game of Life",
    "github_url": "https://github.com/Milica483/agentic-sdlc-milica-damnjanovic-v2",
    "footer_links": "",
}

html_show_copyright = True
html_last_updated_fmt = "%b %d, %Y"
html_show_sphinx = False

# -- MyST Parser configuration -----------------------------------------------
myst_enable_extensions = [
    "colon_fence",
    "deflist",
    "tasklist",
]
myst_heading_anchors = 3
