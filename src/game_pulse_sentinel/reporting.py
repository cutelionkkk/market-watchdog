from __future__ import annotations

from datetime import datetime
from pathlib import Path


def format_links(links: dict[str, str]) -> str:
    if not links:
        return "无"
    return " | ".join(f"[{k}]({v})" for k, v in links.items())


def build_report(items: list[dict]) -> str:
    today = datetime.now().strftime("%Y-%m-%d")
    comp = [x for x in items if x["signal_type"] == "competitor_new_launch"]
    brk = [x for x in items if x["signal_type"] == "market_breakout"]

    lines = [f"# 竞品与市场监控日报 {today}", ""]
    lines += [f"## 🛡️ 竞品新品（{len(comp)}款）", ""]
    for item in comp:
        g = item["game"]
        a = item["analysis"]
        lines += [
            f"### 《{g['game_name']}》({g['studio']} · {g.get('region') or '未知'})",
            f"- 信号：{item['reason']}",
            f"- 平台：{g['platform']} | 当前下载：{g['current_downloads']:,}",
            f"- 玩法类型：{a['玩法类型']}",
            f"- 核心乐趣点：{'；'.join(a['核心乐趣点'])}",
            f"- 目标用户：{a['目标用户画像']}",
            f"- 题材热度：{a['题材热度']}",
            f"- 差异化亮点：{a['差异化亮点']}",
            f"- 潜在风险：{'；'.join(a['潜在风险'])}",
            f"- IAA设计推测：{a['IAA设计推测']}",
            f"- 跟进优先级：{a['跟进优先级']}",
            f"- 跟进理由：{a['跟进理由']}",
            f"- 链接：{format_links(g.get('source_links', {}))}",
            "",
        ]

    lines += [f"## 🚀 市场黑马（{len(brk)}款）", ""]
    for item in brk:
        g = item["game"]
        a = item["analysis"]
        lines += [
            f"### 《{g['game_name']}》({g['studio']} · {g.get('region') or '未知'})",
            f"- 信号：{item['reason']}",
            f"- 平台：{g['platform']} | 当前下载：{g['current_downloads']:,}",
            f"- 玩法类型：{a['玩法类型']}",
            f"- 核心乐趣点：{'；'.join(a['核心乐趣点'])}",
            f"- 目标用户：{a['目标用户画像']}",
            f"- 题材热度：{a['题材热度']}",
            f"- 差异化亮点：{a['差异化亮点']}",
            f"- 潜在风险：{'；'.join(a['潜在风险'])}",
            f"- IAA设计推测：{a['IAA设计推测']}",
            f"- 跟进优先级：{a['跟进优先级']}",
            f"- 跟进理由：{a['跟进理由']}",
            f"- 链接：{format_links(g.get('source_links', {}))}",
            "",
        ]

    return "\n".join(lines)


def write_report(text: str, output_dir: str | Path) -> Path:
    out = Path(output_dir)
    out.mkdir(parents=True, exist_ok=True)
    path = out / f"daily_report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.md"
    path.write_text(text, encoding="utf-8")
    return path
