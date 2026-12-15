#!/usr/bin/env python3
"""late excuse entry: prints the single sendable line for /output/entry.txt."""

LINE = "I'm late because my alarm went off, I turned it off to be responsible, and then fell asleep being responsible."


def excuse() -> str:
    # one line, as actually sent when running behind
    return LINE.strip()


def main() -> None:
    print(excuse())


if __name__ == "__main__":
    main()
