"""A tiny dawn tribunal, convened by one very serious cat.

No snooze button survives cross-examination by whiskers.
"""

from pathlib import Path


def assemble_the_three_am_verdict() -> str:
    paw_first_evidence = "3:00 a.m. I sat on your face to check for signs of life."
    breakfast_ruling = " You passed. Breakfast is now legally due."
    return paw_first_evidence + breakfast_ruling


def file_the_ruling_where_judges_can_find_it(verdict: str) -> None:
    ledger = Path("/output/entry.txt")
    try:
        ledger.parent.mkdir(parents=True, exist_ok=True)
        ledger.write_text(verdict + "\n", encoding="utf-8")
    except OSError:
        # A missing ledger must never silence the cat.
        pass


def announce_the_verdict() -> None:
    verdict = assemble_the_three_am_verdict()
    print(verdict)
    file_the_ruling_where_judges_can_find_it(verdict)


if __name__ == "__main__":
    announce_the_verdict()
