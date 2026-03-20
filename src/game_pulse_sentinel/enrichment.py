from __future__ import annotations


def enrich_signal(signal):
    return {
        "signal_type": signal.signal_type,
        "reason": signal.reason,
        "game": signal.game.model_dump(),
        "collected_inputs": {
            "store_description": signal.game.store_description,
            "user_comments": signal.game.user_comments[:5],
            "ad_highlights": signal.game.ad_highlights[:5],
            "review_summary": signal.game.review_summary,
        },
    }
