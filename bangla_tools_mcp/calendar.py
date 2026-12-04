"""Gregorian date -> Bangladeshi Bangla date (revised calendar of 2019).

This is the calendar used in Bangladesh. West Bengal follows a different one.
Pohela Boishakh is 14 April. Boishakh to Ashwin have 31 days, Kartik to Magh 30,
Falgun 29 (30 when the Gregorian year it falls in is a leap year), Chaitra 30.
"""

from __future__ import annotations

import calendar as _calendar
import datetime as dt
import unicodedata

MONTHS = "বৈশাখ জ্যৈষ্ঠ আষাঢ় শ্রাবণ ভাদ্র আশ্বিন কার্তিক অগ্রহায়ণ পৌষ মাঘ ফাল্গুন চৈত্র".split()
SEASONS = "গ্রীষ্ম বর্ষা শরৎ হেমন্ত শীত বসন্ত".split()  # two months each
_TO_BN = str.maketrans("0123456789", "০১২৩৪৫৬৭৮৯")

# The revision took effect with Bangla year 1426.
FIRST_SUPPORTED = dt.date(2019, 4, 14)


def _month_lengths(start_year: int) -> list[int]:
    falgun = 30 if _calendar.isleap(start_year + 1) else 29
    return [31] * 6 + [30] * 4 + [falgun, 30]


def bangla_date(iso_date: str) -> dict:
    """"2026-12-16" -> ১ পৌষ ১৪৩৩."""
    date = dt.date.fromisoformat(iso_date.strip())
    if date < FIRST_SUPPORTED:
        raise ValueError(f"only dates from {FIRST_SUPPORTED.isoformat()} are supported (revised calendar)")
    start_year = date.year if (date.month, date.day) >= (4, 14) else date.year - 1
    day = (date - dt.date(start_year, 4, 14)).days
    month = 0
    for month, length in enumerate(_month_lengths(start_year)):
        if day < length:
            break
        day -= length
    year = start_year - 593
    text = f"{str(day + 1).translate(_TO_BN)} {MONTHS[month]} {str(year).translate(_TO_BN)}"
    nfc = lambda s: unicodedata.normalize("NFC", s)  # noqa: E731
    return {
        "text": nfc(text),
        "day": day + 1,
        "month": nfc(MONTHS[month]),
        "month_number": month + 1,
        "year": year,
        "season": nfc(SEASONS[month // 2]),
    }
