"""Your Dog's One-Line Yelp Review of Living With You — make.fun entry."""

LINE = (
    "★★★★☆ Would renew: cries at movies, shares the warm side of the bed, "
    "apologizes to the vacuum he swears isn't alive. Docked a star—still "
    "calls my 3 a.m. hallway patrol 'zoomies.'"
)


def main() -> None:
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
