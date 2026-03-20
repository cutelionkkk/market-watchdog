# Market Watchdog

> OpenClaw skill + runnable reference implementation for competitor-launch monitoring and breakout casual-game intelligence.

## Why this repo exists

This repository is built for **other OpenClaw agents**.

It packages a concrete skill definition plus a lightweight Python implementation so an agent can:

- monitor competitor launches
- detect breakout casual games
- generate structured game analysis
- output a Feishu-ready daily market brief

## Repo structure

```text
SKILL.md                         # OpenClaw skill definition
config/settings.example.yaml     # thresholds + model config
prompts/analysis_prompt.md       # reusable LLM prompt
examples/sample_report.md        # sample output
scripts/run_sample.sh            # fast local demo
src/game_pulse_sentinel/         # reference implementation
```

## Quick start

```bash
python -m venv .venv
source .venv/bin/activate
pip install -e .[llm]
python -m game_pulse_sentinel.cli run --sample
```

Output files:

- `data/signals.json`
- `data/analyses.json`
- `reports/daily_report_*.md`

## Skill intent

This is not just a standalone script.

It is meant to be copied, installed, or adapted as a reusable **OpenClaw skill project**.

Core characteristics:

- sample dataset included so first run always works
- fallback analysis when external model auth fails
- easy to swap real connectors in later
- daily-report format already aligned with Feishu-style distribution

## Current MVP scope

### Included
- competitor watchlist logic
- breakout rule detection
- enrichment payload shaping
- OpenAI-compatible analysis hook
- fallback heuristic analyzer
- markdown report generation

### Not yet included
- real App Store / Google Play connectors
- live Feishu send action
- Bitable-backed competitor management
- cron packaging examples for production

## Suggested next steps

1. replace sample dataset with real connectors
2. add Feishu push adapter
3. add Bitable config sync
4. add installation docs for skill marketplaces / clawhub
