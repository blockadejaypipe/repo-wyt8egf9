"""Built-in knowledge base for university life tips and scheduling."""

UNIVERSITY_TIPS: dict[str, list[str]] = {
    "时间管理": [
        "使用番茄工作法：25分钟专注学习，5分钟休息，每4个番茄休息15-30分钟",
        "每周日晚制定下周计划，将大任务拆分为小步骤",
        "利用课间10分钟复习上节课笔记，加强记忆",
        "早起1小时用于最困难的学习任务，此时注意力最集中",
        "使用日历应用设置课程提醒和作业截止日期提醒",
    ],
    "学习方法": [
        "费曼学习法：尝试用简单语言向他人解释所学知识",
        "思维导图：将知识点可视化，建立知识网络",
        "间隔重复：使用Anki等工具定期复习，对抗遗忘曲线",
        "主动回忆：合上书本，尝试回忆关键内容，比被动阅读更有效",
        "组队学习：与同学讨论问题，不同视角帮助深入理解",
    ],
    "考试准备": [
        "考前2-3周开始复习，避免临时抱佛脚",
        "整理错题本，重点攻克薄弱环节",
        "模拟考试环境做真题，掌握答题节奏",
        "考前保证充足睡眠，避免通宵复习",
        "准备考试清单：证件、文具、计算器等",
    ],
    "校园生活": [
        "积极参加社团活动，拓展人脉和兴趣",
        "利用图书馆和自习室等学习资源",
        "保持规律作息，每天运动30分钟以上",
        "学会合理饮食，少吃外卖多去食堂",
        "与室友建立良好关系，互相尊重生活习惯",
    ],
    "职业规划": [
        "大一大二多尝试不同实习，探索兴趣方向",
        "参加校园招聘会，了解行业需求",
        "提前准备简历和作品集",
        "学习一门实用技能（编程、设计、写作等）",
        "建立LinkedIn等职业社交平台账号",
    ],
}

SCHEDULE_TEMPLATES: dict[str, dict[str, str]] = {
    "工作日模板": {
        "06:30": "起床、洗漱",
        "07:00": "早餐",
        "07:30": "晨读/预习",
        "08:00-12:00": "上午课程",
        "12:00": "午餐",
        "12:30-13:30": "午休",
        "14:00-17:00": "下午课程/自习",
        "17:30": "运动锻炼",
        "18:30": "晚餐",
        "19:00-21:30": "自习/作业",
        "21:30-22:30": "自由时间",
        "23:00": "就寝",
    },
    "周末模板": {
        "08:00": "起床",
        "08:30": "早餐",
        "09:00-11:30": "复习/作业",
        "12:00": "午餐",
        "13:00-14:00": "午休",
        "14:00-16:00": "课外学习/兴趣",
        "16:00-17:30": "运动/社交",
        "18:00": "晚餐",
        "19:00-21:00": "自由安排",
        "22:30": "就寝",
    },
}


def get_tips_by_category(category: str) -> list[str]:
    """Get tips for a specific category."""
    for key, tips in UNIVERSITY_TIPS.items():
        if category in key or key in category:
            return tips
    return []


def get_all_categories() -> list[str]:
    """Get all available tip categories."""
    return list(UNIVERSITY_TIPS.keys())


def search_tips(keyword: str) -> list[str]:
    """Search tips containing a keyword."""
    results = []
    for tips in UNIVERSITY_TIPS.values():
        for tip in tips:
            if keyword in tip:
                results.append(tip)
    return results
