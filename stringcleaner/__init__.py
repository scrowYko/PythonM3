"""StringCleaner library

Simple utilities for cleaning and normalizing strings:
- trim_spaces
- normalize_unicode
- remove_special_chars
- to_lower / to_upper
- slugify
- title_case
"""

from .core import (
    trim_spaces,
    normalize_unicode,
    remove_special_chars,
    to_lower,
    to_upper,
    slugify,
    title_case,
    to_snake_case,
)

__all__ = [
    "trim_spaces",
    "normalize_unicode",
    "remove_special_chars",
    "to_lower",
    "to_upper",
    "slugify",
    "title_case",
    "to_snake_case",
]
