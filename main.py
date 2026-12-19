LINE = (
    "My reminder worked perfectly; I read it, nodded wisely, and went "
    "back to sleep feeling informed."
)


def main():
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    except OSError:
        print(LINE)


if __name__ == "__main__":
    main()
