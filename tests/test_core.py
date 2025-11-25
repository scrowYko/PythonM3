from stringcleaner import to_lower, slugify, to_snake_case

def test_to_lower():
    assert to_lower("  HELLO  ") == "hello"

def test_slugify():
    assert slugify("Olá Mundo!") == "ola-mundo"

def test_snake():
    assert to_snake_case("Hello World!") == "hello_world"
