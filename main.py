#!/usr/bin/env python3
"""One-line late excuse that writes to /output/entry.txt for the make.fun judge."""

TEXT = "I'm late because my cat locked the front door from inside and is now charging rent."


def excuse() -> str:
    return TEXT.strip()


def main() -> None:
    print(excuse())


if __name__ == "__main__":
    main()
