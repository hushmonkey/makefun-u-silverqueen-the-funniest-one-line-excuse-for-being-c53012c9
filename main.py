#!/usr/bin/env python3
"""late excuse entry: prints the single sendable line for /output/entry.txt."""

SENTENCE = "I'm late because my alarm went off, I turned it off to be responsible, and then fell asleep being responsible."


def verdict_line() -> str:
    # written the way anyone would send it when already behind; one breath only
    return SENTENCE.strip()


def run() -> None:
    print(verdict_line())


if __name__ == "__main__":
    run()
