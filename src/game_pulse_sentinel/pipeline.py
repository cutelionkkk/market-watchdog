from __future__ import annotations

import json
from pathlib import Path

from .analyzer import analyze_payload
from .detector import detect_signals
from .enrichment import enrich_signal
from .reporting import build_report, write_report
from .sample_data import SAMPLE_GAMES


def run_pipeline(config: dict, use_sample: bool = False) -> dict:
    games = SAMPLE_GAMES if use_sample or config.get("sources", {}).get("use_sample_data", False) else SAMPLE_GAMES
    signals = detect_signals(games, config)
    enriched = [enrich_signal(signal) for signal in signals]
    analyzed = []
    for item in enriched:
        analysis = analyze_payload(item, config)
        merged = {**item, "analysis": analysis.model_dump()}
        analyzed.append(merged)

    Path("data").mkdir(exist_ok=True)
    Path("data/signals.json").write_text(json.dumps(enriched, ensure_ascii=False, indent=2), encoding="utf-8")
    Path("data/analyses.json").write_text(json.dumps(analyzed, ensure_ascii=False, indent=2), encoding="utf-8")
    report_text = build_report(analyzed)
    report_path = write_report(report_text, config.get("report", {}).get("output_dir", "reports"))
    return {
        "signals": len(signals),
        "report_path": str(report_path),
        "analysis_path": "data/analyses.json",
    }
