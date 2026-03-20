from __future__ import annotations

import json
import os
from typing import Any

from .models import AnalysisReport


FALLBACK_RULES = {
    "Screwdom 3D": {
        "游戏名称": "Screwdom 3D",
        "玩法类型": "3D螺丝解压类益智",
        "核心乐趣点": ["拆解视觉反馈", "物理音效解压", "关卡递进成就感"],
        "目标用户画像": "18-35岁男性，偏好解压/物理类碎片娱乐",
        "题材热度": "高（螺丝解压题材持续升温）",
        "差异化亮点": "3D tactile 质感和音效打磨到位",
        "潜在风险": ["玩法中后期易重复", "同类竞品密集"],
        "IAA设计推测": "激励视频用于跳关/提示，插屏约每3关1次",
        "跟进优先级": "中",
        "跟进理由": "有市场验证，但需要更强差异化才能跟进",
    }
}


PROMPT_TEMPLATE = """你是一个资深休闲游戏产品经理，请基于以下信息分析这款游戏，并只输出JSON。

{payload}
"""


def _fallback(payload: dict[str, Any]) -> AnalysisReport:
    game_name = payload["game"]["game_name"]
    if game_name in FALLBACK_RULES:
        return AnalysisReport(**FALLBACK_RULES[game_name])
    return AnalysisReport(
        游戏名称=game_name,
        玩法类型="待模型判断",
        核心乐趣点=["基于商店描述和评论做进一步判断"],
        目标用户画像="待模型判断",
        题材热度="中（缺少外部市场量化数据时默认保守）",
        差异化亮点="待补充",
        潜在风险=["外部数据源尚不完整"],
        IAA设计推测="激励视频 + 插屏的混合IAA模式",
        跟进优先级="中",
        跟进理由="信号已触发，但仍需更多外部素材验证",
    )


def analyze_payload(payload: dict[str, Any], config: dict) -> AnalysisReport:
    provider = config.get("analysis", {}).get("provider")
    if provider != "openai":
        return _fallback(payload)

    api_key = os.getenv(config["analysis"].get("api_key_env", "OPENAI_API_KEY"))
    if not api_key:
        return _fallback(payload)

    try:
        from openai import OpenAI
        client = OpenAI(api_key=api_key, base_url=config["analysis"].get("base_url"))
        response = client.responses.create(
            model=config["analysis"]["model"],
            input=PROMPT_TEMPLATE.format(payload=json.dumps(payload, ensure_ascii=False, indent=2)),
        )
        text = response.output_text.strip()
        return AnalysisReport(**json.loads(text))
    except Exception:
        return _fallback(payload)
