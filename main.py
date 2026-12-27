import os

LINE = (
    "One star from the ceiling: garlic bread arrived as charcoal "
    "briquettes, the chicken smoked like a chimney, and I supplied "
    "the dinner music — screaming."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
