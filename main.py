#!/usr/bin/env python3
"""One-line late excuse for make.fun: cat locked the door, now charging rent."""

TEXT = "I'm late because my cat locked the front door from inside and is now charging rent."


def excuse() -> str:
    return TEXT.strip()


def main() -> None:
    print(excuse())


if __name__ == "__main__":
    main()
