import os

LINE = (
    "You open me at 2 a.m., stare like I hid a second dinner behind the pickles, "
    "close me, then reopen me five minutes later \u2014 sir, I am a fridge, "
    "not a plot twist."
)

assert 1 <= len(LINE) <= 279
assert "\n" not in LINE


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
