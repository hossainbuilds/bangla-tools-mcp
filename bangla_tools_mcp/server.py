"""MCP server (stdio). Every tool is a local calculation: no network, no API keys."""

from __future__ import annotations

from contextlib import contextmanager

from mcp.server import MCPServer
from mcp.server.mcpserver.exceptions import ToolError

from . import __version__
from .calendar import bangla_date
from .numbers import format_lakh_crore, number_to_words

mcp = MCPServer(
    "bangla-tools",
    version=__version__,
    instructions=(
        "Use these tools instead of answering from memory when you need a number written in "
        "Bangla words, a Bangladeshi Bangla date, or lakh/crore comma grouping."
    ),
)

@contextmanager
def _explain_bad_input():
    """Send the reason to the assistant; other exceptions stay generic."""
    try:
        yield
    except ValueError as exc:
        raise ToolError(str(exc)) from exc


@mcp.tool()
def number_to_bangla_words(number: str, lakh_word: str = "লক্ষ") -> str:
    """Write a whole number in Bangla words, e.g. "53" -> তিপ্পান্ন.

    Bangla words for 0-99 are irregular, so do not compose them yourself.
    number: digits, Bangla or English, commas allowed. lakh_word: লক্ষ or লাখ.
    """
    with _explain_bad_input():
        return number_to_words(number, lakh_word)


@mcp.tool()
def gregorian_to_bangla_date(date: str) -> dict:
    """Convert a YYYY-MM-DD date to the Bangladeshi Bangla date (revised 2019 calendar).

    Returns the formatted date, day, month, Bangla year and season. Dates from 2019-04-14.
    Not for the West Bengal calendar.
    """
    with _explain_bad_input():
        return bangla_date(date)


@mcp.tool()
def format_bangla_number(number: str, bangla_digits: bool = True) -> str:
    """Add Bangladeshi lakh/crore commas, e.g. "1234567" -> ১২,৩৪,৫৬৭.

    Set bangla_digits to false to keep English digits (12,34,567).
    """
    with _explain_bad_input():
        return format_lakh_crore(number, bangla_digits)


def main() -> None:
    mcp.run()


if __name__ == "__main__":
    main()
