# Changelog

All notable changes to `bangla-tools-mcp` are documented in this file.

The format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [0.1.0] - 2026-12-05

### Added
- Initial MCP stdio server (`bangla-tools-mcp`) exposing three zero-network Bangla calculation tools:
  - `number_to_bangla_words`: Exact Bangladeshi Bangla number spelling verified against native-speaker-reviewed 0–99 tables and `bangla-ai-eval`.
  - `gregorian_to_bangla_date`: Revised 2019 Bangladesh Bangla calendar conversion (dates from 14 April 2019 onward).
  - `format_bangla_number`: South Asian lakh/crore comma grouping in Bangla digits.
- `server.json` manifest for Official MCP Registry publishing (`io.github.hossainbuilds/bangla-tools-mcp`).
- GitHub Actions CI (`ubuntu-latest` + `windows-latest`, Python 3.10 & 3.13) and PyPI Trusted Publishing workflow.
- 56 unit and MCP server tests.
