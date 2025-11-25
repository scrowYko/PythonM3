import re
import unicodedata
from typing import Optional

def trim_spaces(s: str) -> str:
    """Strip leading/trailing whitespace and collapse internal whitespace to single spaces."""
    if s is None:
        return s
    return re.sub(r"\s+", " ", s.strip())

def normalize_unicode(s: str, form: str = "NFKC") -> str:
    """Normalize unicode characters (e.g., é -> e with accent handling)."""
    return unicodedata.normalize(form, s)

def remove_special_chars(s: str, keep: Optional[str] = "") -> str:
    """Remove characters that are not alphanumeric or whitespace.
    Optionally keep characters present in `keep` string (e.g. "-_.").
    """
    pattern = rf"[^\w\s{re.escape(keep)}]"
    return re.sub(pattern, "", s)

def to_lower(s: str) -> str:
    """Lowercase the string after trimming and normalizing."""
    return trim_spaces(normalize_unicode(s)).lower()

def to_upper(s: str) -> str:
    """Uppercase the string after trimming and normalizing."""
    return trim_spaces(normalize_unicode(s)).upper()

def title_case(s: str) -> str:
    """Make a readable title case while preserving small words handled simply."""
    s2 = trim_spaces(normalize_unicode(s))
    return s2.title()

def slugify(s: str, sep: str = "-", lowercase: bool = True) -> str:
    """Create a URL-friendly slug from `s`.
    Steps:
    - normalize unicode
    - remove characters except alnum and whitespace and separators
    - replace whitespace with `sep`
    - collapse repeated `sep`
    - strip leading/trailing `sep`
    """
    s = normalize_unicode(s)
    # remove punctuation (keep separator)
    s = remove_special_chars(s, keep=sep)
    # replace whitespace with sep
    s = re.sub(r"\s+", sep, s)
    # replace _ with sep
    s = re.sub(r"_", "-", s)
    # remove any characters that are not alnum or sep
    s = re.sub(rf"[^\w{re.escape(sep)}]", "", s)
    if lowercase:
        s = s.lower()
    # collapse repeated sep
    s = re.sub(rf"{re.escape(sep)}+", sep, s)
    return s.strip(sep)

def to_snake_case(s: str) -> str:
    """Convert a string to snake_case."""
    s = normalize_unicode(s)
    s = trim_spaces(s)
    # replace spaces and hyphens with underscore
    s = re.sub(r"[\s-]+", "_", s)
    # remove special chars
    s = remove_special_chars(s, keep="_")
    s = re.sub(r"_+", "_", s)
    return s.lower()
