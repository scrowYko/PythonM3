# stringcleaner

A small Python library for cleaning and normalizing strings.

## Features

- Trim and collapse whitespace
- Unicode normalization
- Remove special characters
- Convert to lower/upper/title case
- Slugify strings (URL-friendly)
- Convert to snake_case

## Installation (TestPyPI example)

```
pip install -i https://test.pypi.org/simple stringcleaner
```

## Quickstart

```python
from stringcleaner import to_lower, slugify, to_snake_case

print(to_lower("  Olá   MUNDO!  "))          # -> 'olá mundo!'
print(slugify("Olá Mundo! -- São Paulo"))   # -> 'ola-mundo-sao-paulo'
print(to_snake_case("Hello World - Example")) # -> 'hello_world_example'
```

## Development

Build distributions:

```bash
python -m build
python -m twine upload --repository testpypi dist/*
```

License: MIT
