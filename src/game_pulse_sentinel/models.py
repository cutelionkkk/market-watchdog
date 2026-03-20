from __future__ import annotations

from typing import Literal
from pydantic import BaseModel, Field

SignalType = Literal["competitor_new_launch", "market_breakout"]
Priority = Literal["高", "中", "低"]


class GameRecord(BaseModel):
    game_name: str
    studio: str
    region: str | None = None
    platform: str
    release_date: str
    current_downloads: int
    downloads_7d_ago: int | None = None
    downloads_30d_ago: int | None = None
    store_description: str = ""
    user_comments: list[str] = Field(default_factory=list)
    ad_highlights: list[str] = Field(default_factory=list)
    review_summary: str = ""
    source_links: dict[str, str] = Field(default_factory=dict)


class Signal(BaseModel):
    signal_type: SignalType
    reason: str
    game: GameRecord


class AnalysisReport(BaseModel):
    游戏名称: str
    玩法类型: str
    核心乐趣点: list[str]
    目标用户画像: str
    题材热度: str
    差异化亮点: str
    潜在风险: list[str]
    IAA设计推测: str
    跟进优先级: Priority
    跟进理由: str


class DailyBundle(BaseModel):
    generated_at: str
    competitor_signals: list[dict]
    breakout_signals: list[dict]
