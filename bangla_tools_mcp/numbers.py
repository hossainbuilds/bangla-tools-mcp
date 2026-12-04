"""Numbers in Bangla: words, and lakh/crore comma grouping."""

from __future__ import annotations

import re
import unicodedata

_TO_BN = str.maketrans("0123456789", "০১২৩৪৫৬৭৮৯")
_TO_ASCII = str.maketrans("০১২৩৪৫৬৭৮৯", "0123456789")
_PLAIN = re.compile(r"(\d+)(\.\d+)?")

# 0-99 are irregular in Bangla, so they are a table, not a rule.
_UNDER_100 = """
শূন্য এক দুই তিন চার পাঁচ ছয় সাত আট নয়
দশ এগারো বারো তেরো চৌদ্দ পনেরো ষোলো সতেরো আঠারো উনিশ
বিশ একুশ বাইশ তেইশ চব্বিশ পঁচিশ ছাব্বিশ সাতাশ আটাশ ঊনত্রিশ
ত্রিশ একত্রিশ বত্রিশ তেত্রিশ চৌত্রিশ পঁয়ত্রিশ ছত্রিশ সাঁইত্রিশ আটত্রিশ ঊনচল্লিশ
চল্লিশ একচল্লিশ বিয়াল্লিশ তেতাল্লিশ চুয়াল্লিশ পঁয়তাল্লিশ ছেচল্লিশ সাতচল্লিশ আটচল্লিশ ঊনপঞ্চাশ
পঞ্চাশ একান্ন বায়ান্ন তিপ্পান্ন চুয়ান্ন পঞ্চান্ন ছাপ্পান্ন সাতান্ন আটান্ন ঊনষাট
ষাট একষট্টি বাষট্টি তেষট্টি চৌষট্টি পঁয়ষট্টি ছেষট্টি সাতষট্টি আটষট্টি ঊনসত্তর
সত্তর একাত্তর বাহাত্তর তিয়াত্তর চুয়াত্তর পঁচাত্তর ছিয়াত্তর সাতাত্তর আটাত্তর ঊনআশি
আশি একাশি বিরাশি তিরাশি চুরাশি পঁচাশি ছিয়াশি সাতাশি অষ্টাশি ঊননব্বই
নব্বই একানব্বই বিরানব্বই তিরানব্বই চুরানব্বই পঁচানব্বই ছিয়ানব্বই সাতানব্বই আটানব্বই নিরানব্বই
""".split()

MAX_NUMBER = 10**15 - 1


def _clean(value: int | str) -> tuple[str, str]:
    """Return (integer digits, decimal part including the dot) from "৩,৫০,০০০" or 350000."""
    text = str(value).strip().translate(_TO_ASCII).replace(",", "").replace(" ", "")
    match = _PLAIN.fullmatch(text)
    if not match:
        raise ValueError(f"not a non-negative number: {value!r}")
    return match.group(1).lstrip("0") or "0", match.group(2) or ""


def _words(n: int, lakh: str) -> list[str]:
    parts: list[str] = []
    crore, n = divmod(n, 10_000_000)
    if crore:
        parts += _words(crore, lakh) + ["কোটি"]
    for size, name in ((100_000, lakh), (1_000, "হাজার")):
        count, n = divmod(n, size)
        if count:
            parts += [_UNDER_100[count], name]
    hundreds, n = divmod(n, 100)
    if hundreds:
        parts.append(_UNDER_100[hundreds] + "শো")
    if n:
        parts.append(_UNDER_100[n])
    return parts


def number_to_words(value: int | str, lakh_word: str = "লক্ষ") -> str:
    """53 -> তিপ্পান্ন. Whole numbers only; accepts Bangla or English digits and commas."""
    if lakh_word not in ("লক্ষ", "লাখ"):
        raise ValueError("lakh_word must be লক্ষ or লাখ")
    digits, decimal = _clean(value)
    if decimal:
        raise ValueError("only whole numbers are supported")
    n = int(digits)
    if n > MAX_NUMBER:
        raise ValueError(f"number is too large (maximum {MAX_NUMBER})")
    words = " ".join(_words(n, lakh_word)) if n else _UNDER_100[0]
    return unicodedata.normalize("NFC", words)


def format_lakh_crore(value: int | str, bangla_digits: bool = True) -> str:
    """1234567 -> ১২,৩৪,৫৬৭ (last three digits, then groups of two)."""
    digits, decimal = _clean(value)
    head, tail = digits[:-3], digits[-3:]
    groups = []
    while head:
        groups.insert(0, head[-2:])
        head = head[:-2]
    out = ",".join(groups + [tail]) + decimal
    return out.translate(_TO_BN) if bangla_digits else out
