# bangla-tools-mcp

<!-- mcp-name: io.github.hossainbuilds/bangla-tools-mcp -->

[![CI](https://github.com/hossainbuilds/bangla-tools-mcp/actions/workflows/ci.yml/badge.svg)](https://github.com/hossainbuilds/bangla-tools-mcp/actions/workflows/ci.yml)
[![PyPI version](https://img.shields.io/pypi/v/bangla-tools-mcp.svg)](https://pypi.org/project/bangla-tools-mcp/)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](./LICENSE)
[![Python 3.10+](https://img.shields.io/badge/Python-3.10%2B-3776AB.svg)](./pyproject.toml)

An [MCP](https://modelcontextprotocol.io) server that gives AI assistants and coding agents three small Bangla tools, for things language models often get wrong.

> AI বাংলায় যেসব জায়গায় ভুল করে, তার তিনটার জন্য ছোট টুল: সংখ্যার নাম, বাংলা তারিখ, লাখ-কোটি কমা।

## Why

We measured it with [bangla-ai-eval](https://github.com/hossainbuilds/bangla-ai-eval) ([report](https://doi.org/10.5281/zenodo.24653100), runs of 29 November 2026):

- On number words, ERNIE 5.5 Flash scored 71% and Nemotron 3 Ultra 54%. One wrote ৫৩ as *তিরান্ন*; the right word is *তিপ্পান্ন*.
- Nemotron placed Pohela Falgun on 13 February. In Bangladesh it has been 14 February since the 2019 calendar revision.

Both models formatted lakh/crore commas correctly in that run. The tool is here for models that don't.

## Tools

| Tool | Input | Output |
| --- | --- | --- |
| `number_to_bangla_words` | `53` / `350000` / `12500000` | `তিপ্পান্ন` / `তিন লক্ষ পঞ্চাশ হাজার` / `এক কোটি পঁচিশ লক্ষ` |
| `gregorian_to_bangla_date` | `2026-12-16` / `2026-04-14` | `১ পৌষ ১৪৩৩` / `১ বৈশাখ ১৪৩৩` |
| `format_bangla_number` | `1234567` / `10000000` | `১২,৩৪,৫৬৭` / `১,০০,০০,০০০` |

All three are local calculations: no network access and no API keys.

The date tool follows the **Bangladeshi** calendar as revised in 2019 (not the West Bengal one) and accepts dates from 14 April 2019.

## Setup

You need [uv](https://docs.astral.sh/uv/).

**Claude Code**

```sh
claude mcp add bangla-tools -- uvx bangla-tools-mcp
```

**Claude Desktop, Cursor, and other JSON MCP clients**

```json
{
  "mcpServers": {
    "bangla-tools": {
      "command": "uvx",
      "args": ["bangla-tools-mcp"]
    }
  }
}
```

**OpenAI Codex CLI (`~/.codex/config.toml`)**

```toml
[mcp_servers.bangla-tools]
command = "uvx"
args = ["bangla-tools-mcp"]
```

Without uv: `pip install bangla-tools-mcp`, then use `bangla-tools-mcp` as the command.

Then ask, for example: *"১৬ ডিসেম্বর ২০২৬ বাংলা কত তারিখ?"* or *"Write 1,25,00,000 in Bangla words."*

## Glama

[![hossainbuilds/bangla-tools-mcp MCP server](https://glama.ai/mcp/servers/hossainbuilds/bangla-tools-mcp/badges/score.svg)](https://glama.ai/mcp/servers/hossainbuilds/bangla-tools-mcp)

See the [Glama listing](https://glama.ai/mcp/servers/hossainbuilds/bangla-tools-mcp) to browse the tools and the quality score, or try them with [MCP Inspector](https://glama.ai/mcp/inspector).

## Development

```sh
pip install -e . pytest
pytest
```

Number-word and comma tests use the native-speaker-checked answers from bangla-ai-eval. The full 0–99 table was reviewed by a native speaker. Found a wrong spelling or date? [Open an issue](https://github.com/hossainbuilds/bangla-tools-mcp/issues).

## License

MIT
