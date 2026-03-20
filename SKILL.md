---
name: market-watchdog
description: "Monitor competitor launches and breakout casual games, collect evidence, generate structured LLM analysis, and output a Feishu-ready daily intelligence brief. Use when the user asks for 竞品监控, 市场黑马监控, 游戏情报日报, casual game intelligence, or wants an OpenClaw skill for game-market scanning."
metadata: { "openclaw": { "emoji": "🕵️", "requires": { "bins": ["python3"] } } }
---

# Market Watchdog Skill

A reusable OpenClaw skill for game-market intelligence.

## What it does

- watch competitor studios for newly launched games
- detect breakout casual titles with configurable download-growth rules
- collect analysis inputs: store copy, reviews, ad angles, review summaries
- produce structured JSON product analysis
- render a Feishu-ready markdown daily report

## When to use

✅ Use this skill when the user asks to:
- 监控竞品新品
- 监控市场黑马 / 爆量休闲游戏
- 生成游戏行业日报 / 飞书日报
- 做一个给其他 OpenClaw 复用的市场情报 skill
- compare competitor launches with breakout market signals

## When not to use

❌ Don't use it for:
- stock / crypto market watching
- raw app-store ranking scraping only, without intelligence output
- historical BI dashboards with heavy warehousing requirements
- one-off game reviews that don't need recurring monitoring

## Inputs

You should gather or confirm these when available:

- competitor studio list
- launch window for "new launch" detection
- breakout thresholds (7d / 30d)
- target report channel (Feishu / markdown / doc)
- model provider and API key strategy

If the user doesn't specify them, use the defaults in `config/settings.example.yaml`.

## Output contract

Primary output:
- a markdown daily report suitable for Feishu or docs

Structured intermediate output per game:
```json
{
  "游戏名称": "string",
  "玩法类型": "string",
  "核心乐趣点": ["string"],
  "目标用户画像": "string",
  "题材热度": "string",
  "差异化亮点": "string",
  "潜在风险": ["string"],
  "IAA设计推测": "string",
  "跟进优先级": "高/中/低",
  "跟进理由": "string"
}
```

## Default workflow

1. Load competitor and breakout config from `config/settings.example.yaml` or user-provided config.
2. Ingest source game records.
3. Detect two signal types independently:
   - `competitor_new_launch`
   - `market_breakout`
4. Enrich each hit with store/review/ad/review-summary evidence.
5. Run LLM analysis if configured; otherwise use fallback heuristic analysis.
6. Render markdown daily report.
7. If needed, send/paste the report into Feishu.

## Repository files

- `README.md` — project overview and install guide
- `config/settings.example.yaml` — default thresholds and model config
- `prompts/analysis_prompt.md` — reusable analysis prompt
- `examples/sample_report.md` — example final output
- `scripts/run_sample.sh` — one-command sample run
- `src/game_pulse_sentinel/` — Python implementation

## Run it locally

```bash
python -m venv .venv
source .venv/bin/activate
pip install -e .[llm]
python -m game_pulse_sentinel.cli run --sample
```

## Notes for OpenClaw agents

- This skill is designed for other OpenClaw agents to adopt as a reusable project/skill repo.
- If external LLM auth fails, continue with fallback analysis instead of hard-failing the full report.
- Prefer producing a complete report with partial confidence over producing nothing.
