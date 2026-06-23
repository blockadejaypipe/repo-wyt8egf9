"""Built-in knowledge base for trading platform guidance."""

TRADING_PLATFORMS: dict[str, dict] = {
    "股票交易平台": {
        "同花顺": {
            "类型": "综合证券交易软件",
            "特点": "数据全面、功能丰富、适合新手和老手",
            "费用": "基础功能免费，高级功能需订阅",
            "适合人群": "所有级别投资者",
        },
        "东方财富": {
            "类型": "综合金融服务平台",
            "特点": "资讯丰富、社区活跃、支持模拟交易",
            "费用": "基础免费",
            "适合人群": "注重资讯和社区交流的投资者",
        },
        "雪球": {
            "类型": "投资社区+交易平台",
            "特点": "社区讨论活跃、组合跟踪、投资策略分享",
            "费用": "免费",
            "适合人群": "喜欢社区交流的投资者",
        },
    },
    "基金交易平台": {
        "天天基金": {
            "类型": "基金代销平台",
            "特点": "基金种类全、费率优惠、定投方便",
            "费用": "申购费1折起",
            "适合人群": "基金投资者",
        },
        "蛋卷基金": {
            "类型": "智能投顾+基金平台",
            "特点": "智能组合推荐、自动再平衡",
            "费用": "管理费较低",
            "适合人群": "偏好被动投资的投资者",
        },
    },
    "数字货币平台": {
        "注意": "数字货币交易风险极高，可能面临监管政策变化，请谨慎对待",
        "建议": "大学生应以学习为主，不建议投入大量资金",
    },
}

TRADING_BASICS: dict[str, list[str]] = {
    "入门知识": [
        "了解基本的金融术语：股票、基金、债券、期货等",
        "学习基本面分析和技术面分析的区别",
        "理解风险与收益的关系：高收益必然伴随高风险",
        "从模拟交易开始，不要急于投入真金白银",
        "制定投资计划，设定止损线和目标收益",
    ],
    "风险提示": [
        "投资有风险，入市需谨慎",
        "不要用生活费或借款进行投资",
        "分散投资，不要把所有资金投入单一标的",
        "避免追涨杀跌，保持理性决策",
        "大学生建议以学习为主，小额尝试",
        "警惕各种投资诈骗和非法荐股",
        "不要相信'稳赚不赔'的承诺",
    ],
    "新手建议": [
        "先学习3-6个月再考虑实盘操作",
        "从指数基金定投开始，了解市场波动",
        "设定投资金额上限，控制在可承受亏损范围内",
        "关注正规渠道的财经新闻和分析",
        "加入正规的投资学习社群，与他人交流",
    ],
}

RISK_WARNING = """⚠️ 重要风险提示：
1. 投资有风险，入市需谨慎
2. 过去的业绩不代表未来表现
3. 请只使用闲余资金进行投资
4. 大学生应以学业为重，理性对待投资
5. 如遇投资诈骗请及时报警"""


def get_platform_info(platform_type: str) -> dict:
    """Get information about a specific type of trading platform."""
    for key, info in TRADING_PLATFORMS.items():
        if platform_type in key or key in platform_type:
            return info
    return {}


def get_trading_tips(category: str) -> list[str]:
    """Get trading tips for a specific category."""
    for key, tips in TRADING_BASICS.items():
        if category in key or key in category:
            return tips
    return []


def get_risk_warning() -> str:
    """Get the risk warning message."""
    return RISK_WARNING
