"""One-line excuse from a router that drops the connection at 99 percent."""

import os

EXCUSE = (
    "I carried your movie, your meeting, and your 4GB update, but at 99% "
    "I remembered you named me 'Pretty Fly for a Wi-Fi' and chose dignity "
    "over delivery."
)


def main() -> None:
    print(EXCUSE)
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(EXCUSE + "\n")
    except OSError:
        pass


if __name__ == "__main__":
    main()
