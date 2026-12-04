import datetime as dt
import unicodedata

import pytest

from bangla_tools_mcp.calendar import bangla_date
from bangla_tools_mcp.numbers import _UNDER_100, format_lakh_crore, number_to_words


def nfc(s):
    return unicodedata.normalize("NFC", s)


# Expected values are the native-speaker-verified answers from bangla-ai-eval.
@pytest.mark.parametrize("number,words", [
    (16, "ষোলো"), (29, "ঊনত্রিশ"), (39, "ঊনচল্লিশ"), (44, "চুয়াল্লিশ"), (46, "ছেচল্লিশ"),
    (49, "ঊনপঞ্চাশ"), (53, "তিপ্পান্ন"), (57, "সাতান্ন"), (59, "ঊনষাট"), (62, "বাষট্টি"),
    (66, "ছেষট্টি"), (69, "ঊনসত্তর"), (73, "তিয়াত্তর"), (76, "ছিয়াত্তর"), (79, "ঊনআশি"),
    (82, "বিরাশি"), (88, "অষ্টাশি"), (89, "ঊননব্বই"), (92, "বিরানব্বই"), (97, "সাতানব্বই"),
    (99, "নিরানব্বই"), (100, "একশো"), (350000, "তিন লক্ষ পঞ্চাশ হাজার"),
    (12500000, "এক কোটি পঁচিশ লক্ষ"),
])
def test_number_words_match_verified_answers(number, words):
    assert number_to_words(number) == nfc(words)


def test_number_words_other_shapes():
    assert number_to_words(0) == "শূন্য"
    assert number_to_words("১,০০১") == "এক হাজার এক"
    assert number_to_words(2026) == nfc("দুই হাজার ছাব্বিশ")
    assert number_to_words(250, "লাখ") == nfc("দুইশো পঞ্চাশ")
    assert number_to_words(10**9) == "একশো কোটি"
    assert number_to_words(100000, "লাখ") == "এক লাখ"


def test_table_has_100_distinct_words():
    assert len(_UNDER_100) == 100 == len(set(_UNDER_100))


@pytest.mark.parametrize("bad", ["-5", "abc", "", "1.5", str(10**15)])
def test_number_words_rejects_bad_input(bad):
    with pytest.raises(ValueError):
        number_to_words(bad)


@pytest.mark.parametrize("number,text", [
    (1234567, "১২,৩৪,৫৬৭"), (50000, "৫০,০০০"), (250000, "২,৫০,০০০"), (1000000, "১০,০০,০০০"),
    (12500000, "১,২৫,০০,০০০"), (987654321, "৯৮,৭৬,৫৪,৩২১"), (4500, "৪,৫০০"),
    (100000, "১,০০,০০০"), (3500000, "৩৫,০০,০০০"), (75000000, "৭,৫০,০০,০০০"),
])
def test_lakh_crore_matches_verified_answers(number, text):
    assert format_lakh_crore(number) == text


def test_lakh_crore_decimals_small_and_english():
    assert format_lakh_crore("125050.50", bangla_digits=False) == "1,25,050.50"
    assert format_lakh_crore(7, bangla_digits=False) == "7"


# Fixed anchors of the revised calendar.
@pytest.mark.parametrize("date,day,month,year", [
    ("2026-04-14", 1, "বৈশাখ", 1433),
    ("2026-05-08", 25, "বৈশাখ", 1433),     # Rabindra Jayanti
    ("2026-05-25", 11, "জ্যৈষ্ঠ", 1433),    # Nazrul Jayanti
    ("2026-08-06", 22, "শ্রাবণ", 1433),
    ("2026-10-17", 1, "কার্তিক", 1433),
    ("2026-12-16", 1, "পৌষ", 1433),
    ("2027-02-14", 1, "ফাল্গুন", 1433),
    ("2027-02-21", 8, "ফাল্গুন", 1433),
    ("2027-03-26", 12, "চৈত্র", 1433),
    ("2027-04-13", 30, "চৈত্র", 1433),
])
def test_bangla_date_anchors(date, day, month, year):
    got = bangla_date(date)
    assert (got["day"], got["month"], got["year"]) == (day, nfc(month), year)


def test_every_day_advances_by_one_across_leap_years():
    date, previous = dt.date(2019, 4, 14), None
    while date < dt.date(2033, 4, 14):
        got = bangla_date(date.isoformat())
        key = (got["year"], got["month_number"], got["day"])
        if previous:
            y, m, d = previous
            assert key in {(y, m, d + 1), (y, m + 1, 1), (y + 1, 1, 1)}, date
        previous, date = key, date + dt.timedelta(days=1)


def test_falgun_is_longer_in_a_leap_year():
    assert bangla_date("2028-03-14")["day"] == 30  # 2028 is a leap year
    assert bangla_date("2028-03-15")["month_number"] == 12


def test_dates_before_the_revision_are_rejected():
    with pytest.raises(ValueError):
        bangla_date("2018-12-16")
