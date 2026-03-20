from __future__ import annotations

from datetime import date
from dateutil.parser import isoparse

from .models import Signal
from .sample_data import COMPETITORS


def detect_signals(games, config: dict) -> list[Signal]:
    today = date.today()
    launch_window = config["monitoring"]["competitor_launch_window_days"]
    breakout = config["monitoring"]["breakout_rules"]
    signals: list[Signal] = []

    for game in games:
        days_since_release = (today - isoparse(game.release_date).date()).days
        if game.studio in COMPETITORS and days_since_release <= launch_window:
            signals.append(Signal(
                signal_type="competitor_new_launch",
                reason=f"竞品新品：上线 {days_since_release} 天内",
                game=game,
            ))
            continue

        grew_7d = (game.downloads_7d_ago or 0) >= breakout["seven_day"]["from_downloads"] and game.current_downloads >= breakout["seven_day"]["to_downloads"]
        grew_30d = (game.downloads_30d_ago or 0) >= breakout["thirty_day"]["from_downloads"] and game.current_downloads >= breakout["thirty_day"]["to_downloads"]
        if grew_7d or grew_30d:
            rule = "7天爆量" if grew_7d else "30天爆量"
            signals.append(Signal(
                signal_type="market_breakout",
                reason=f"市场黑马：满足{rule}规则",
                game=game,
            ))
    return signals
