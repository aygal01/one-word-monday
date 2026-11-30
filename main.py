#!/usr/bin/env python3
"""One Word Monday: a single invented word that captures Monday.

The word is "Alarmageddon" -- alarm + Armageddon: the Monday-morning
alarm clock as the end of the weekend world.
"""

WORD = "Alarmageddon"


def monday_word() -> str:
    """Return the one word that captures Monday.

    Validation: the word must be exactly one token -- a single
    alphabetic word with no spaces or punctuation -- so the program
    can never print anything but one word.
    """
    word = WORD.strip()
    assert word.isalpha(), "the Monday word must be a single word"
    assert " " not in word, "the Monday word must contain no spaces"
    return word


if __name__ == "__main__":
    print(monday_word())
