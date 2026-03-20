#!/usr/bin/env bash
set -euo pipefail
python -m venv .venv
source .venv/bin/activate
pip install -e .[llm]
python -m game_pulse_sentinel.cli run --sample
