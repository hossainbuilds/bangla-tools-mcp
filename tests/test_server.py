import asyncio

from mcp import Client

from bangla_tools_mcp.server import mcp


def test_server_lists_and_runs_tools():
    async def go():
        async with Client(mcp) as client:
            tools = {t.name for t in (await client.list_tools()).tools}
            words = await client.call_tool("number_to_bangla_words", {"number": "৫৩"})
            bad = await client.call_tool("number_to_bangla_words", {"number": "abc"})
            return tools, words, bad

    tools, words, bad = asyncio.run(go())
    assert tools == {"number_to_bangla_words", "gregorian_to_bangla_date", "format_bangla_number"}
    assert words.content[0].text == "তিপ্পান্ন"
    assert bad.is_error and "not a non-negative number" in bad.content[0].text
