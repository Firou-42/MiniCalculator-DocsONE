import os
import sys
sys.path.insert(0, os.path.abspath('../..'))

project = 'MiniCalculator'
copyright = '2025, Ваше Имя'
author = 'Ваше Имя'

release = '1.0.0'
version = '1.0.0'

extensions = [
    'sphinx.ext.autodoc',
    'sphinx.ext.napoleon',
    'sphinx.ext.doctest',
    'sphinx.ext.coverage',
    'sphinx.ext.viewcode',
    'sphinx_rtd_theme',
]

templates_path = ['_templates']
exclude_patterns = []

language = 'ru'

html_theme = 'sphinx_rtd_theme'
html_static_path = ['_static']

# Настройки для doctest
doctest_test_doctest_blocks = 'all'
doctest_global_setup = '''
from calculator.core import add, subtract, multiply, divide
from calculator.advanced import power, sqrt, factorial
'''