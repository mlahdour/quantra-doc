# Configuration file for the Sphinx documentation builder.
# https://www.sphinx-doc.org/en/master/usage/configuration.html

project = 'QUANTRA'
copyright = ('2024-2026, Department of Mechanical and Nuclear Engineering & Emirates Nuclear Technology Center (ENTC), '
             'Khalifa University of Science and Technology, Abu Dhabi, United Arab Emirates')
author = 'Mohamed LAHDOUR'
release = '3.0.0'
version = '3.0'

extensions = ['sphinx.ext.mathjax']

templates_path = ['_templates']
exclude_patterns = []

html_theme = 'sphinx_rtd_theme'
html_static_path = ['_static']
html_logo = '_images/logo.png'
html_favicon = '_images/favicon.png'
html_theme_options = {'navigation_depth': 3, 'logo_only': True}
