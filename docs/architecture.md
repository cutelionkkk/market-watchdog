# Architecture

## Pipeline

1. ingest source records
2. detect signals
3. enrich evidence
4. run LLM analysis
5. generate markdown daily report
6. later: push to Feishu

## MVP notes

This version is intentionally shippable-first:
- sample dataset included
- OpenAI-compatible analysis optional
- fallback analysis prevents hard failure on expired / missing tokens
- report output is deterministic markdown for easy downstream delivery
