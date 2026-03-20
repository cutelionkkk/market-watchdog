from __future__ import annotations

from .models import GameRecord

COMPETITORS = {
    "Hungry Studio",
    "Voodoo",
    "Rollic",
    "CrazyLabs",
    "SayGames",
    "Supersonic Studios",
    "ABI Games",
    "ZPLAY",
    "Kooapps",
    "IOI Gamer",
    "Azur Games",
    "Lion Studios",
    "Zego / iKame Games",
    "Falcon Game Studio",
    "Dream Games",
    "乐信圣文",
}

SAMPLE_GAMES = [
    GameRecord(
        game_name="Block Blast! Jewel",
        studio="Hungry Studio",
        region="中国香港",
        platform="Android",
        release_date="2026-03-18",
        current_downloads=6500,
        downloads_7d_ago=0,
        downloads_30d_ago=0,
        store_description="Block puzzle with jewel merge meta progression and collectible rewards.",
        user_comments=[
            "消除反馈很爽，宝石合成也有目标感。",
            "后面关卡有点逼氪，但很上头。",
        ],
        ad_highlights=["Drag blocks, merge jewels, win shiny rewards"],
        review_summary="A familiar block puzzle loop with light collection and monetization hooks.",
        source_links={"google_play": "https://play.google.com/store/apps/details?id=example.blockblast"},
    ),
    GameRecord(
        game_name="Screwdom 3D",
        studio="Zego / iKame Games",
        region="越南",
        platform="iOS",
        release_date="2025-11-01",
        current_downloads=28500,
        downloads_7d_ago=5600,
        downloads_30d_ago=4200,
        store_description="Unscrew complex 3D objects with satisfying physics and crisp sound design.",
        user_comments=[
            "旋转拆解的过程特别解压。",
            "广告有点频繁，但玩法确实容易沉迷。",
        ],
        ad_highlights=["Relax with satisfying screw removal", "Hundreds of tactile 3D puzzles"],
        review_summary="Breakout success in screw puzzle genre with highly polished tactile feel.",
        source_links={"app_store": "https://apps.apple.com/app/id000000"},
    ),
    GameRecord(
        game_name="Merge Farm",
        studio="NewJoy",
        region="中国",
        platform="Android",
        release_date="2025-12-09",
        current_downloads=8500,
        downloads_7d_ago=2200,
        downloads_30d_ago=3100,
        store_description="Merge crops, decorate a dream farm, and complete cozy missions.",
        user_comments=[
            "合成升级很有爽感，装饰农场也很杀时间。",
            "女性向审美比较明显，分享欲很强。",
        ],
        ad_highlights=["Build your dream farm", "Merge, decorate, and relax"],
        review_summary="Casual merge + decoration hybrid showing rapid growth in CN channels.",
        source_links={"qimai": "https://www.qimai.cn/rank"},
    ),
]
