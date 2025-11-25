from stringcleaner import *

def main():
    texts = [
        "  Olá   MUNDO!  ",
        "Hello — World!!",
        "Clean THIS_string---please"
    ]
    for t in texts:
        print("orig:", repr(t))
        print("lower:", to_lower(t))
        print("slug:", slugify(t))
        print("snake:", to_snake_case(t))
        print("-" * 20)

if __name__ == "__main__":
    main()
