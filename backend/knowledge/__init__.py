"""Knowledge base module for built-in responses."""

from backend.knowledge.trading import (
    RISK_WARNING,
    TRADING_BASICS,
    TRADING_PLATFORMS,
    get_platform_info,
    get_risk_warning,
    get_trading_tips,
)
from backend.knowledge.university import (
    SCHEDULE_TEMPLATES,
    UNIVERSITY_TIPS,
    get_all_categories,
    get_tips_by_category,
    search_tips,
)

__all__ = [
    "UNIVERSITY_TIPS",
    "SCHEDULE_TEMPLATES",
    "TRADING_PLATFORMS",
    "TRADING_BASICS",
    "RISK_WARNING",
    "get_tips_by_category",
    "get_all_categories",
    "search_tips",
    "get_platform_info",
    "get_trading_tips",
    "get_risk_warning",
]
