import os

TEXT = (
    "Whisk the seasoning into an egg yolk with hot noodle water, then toss "
    "in the noodles until the silky, savory golden sauce clings to every "
    "strand like ramen-shop carbonara."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
