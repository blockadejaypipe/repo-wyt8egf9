"""AI Agent logic - handles conversation with built-in knowledge and optional OpenAI."""

import json

from backend.config import (
    MAX_HISTORY_LENGTH,
    OPENAI_API_KEY,
    OPENAI_BASE_URL,
    OPENAI_MODEL,
    SYSTEM_PROMPT,
)
from backend.knowledge import (
    SCHEDULE_TEMPLATES,
    TRADING_BASICS,
    TRADING_PLATFORMS,
    UNIVERSITY_TIPS,
    get_risk_warning,
    search_tips,
)


class Agent:
    """AI Agent that combines built-in knowledge with optional LLM capabilities."""

    def __init__(self):
        self.conversation_history: list[dict[str, str]] = []
        self._openai_client = None

    @property
    def openai_available(self) -> bool:
        """Check if OpenAI API is configured."""
        return bool(OPENAI_API_KEY)

    def _get_openai_client(self):
        """Lazy-initialize OpenAI client."""
        if self._openai_client is None and self.openai_available:
            from openai import OpenAI

            kwargs = {"api_key": OPENAI_API_KEY}
            if OPENAI_BASE_URL:
                kwargs["base_url"] = OPENAI_BASE_URL
            self._openai_client = OpenAI(**kwargs)
        return self._openai_client

    def chat(self, user_message: str) -> str:
        """Process user message and return a response."""
        self.conversation_history.append({"role": "user", "content": user_message})

        # Trim history if too long
        if len(self.conversation_history) > MAX_HISTORY_LENGTH:
            self.conversation_history = self.conversation_history[-MAX_HISTORY_LENGTH:]

        # Try OpenAI first if available
        if self.openai_available:
            response = self._chat_with_openai(user_message)
        else:
            response = self._chat_with_knowledge_base(user_message)

        self.conversation_history.append({"role": "assistant", "content": response})
        return response

    def _chat_with_openai(self, user_message: str) -> str:
        """Generate response using OpenAI API with knowledge context."""
        client = self._get_openai_client()
        if client is None:
            return self._chat_with_knowledge_base(user_message)

        # Build context from knowledge base
        context = self._build_context(user_message)

        messages = [{"role": "system", "content": SYSTEM_PROMPT + "\n\n" + context}]
        messages.extend(self.conversation_history[-10:])

        try:
            response = client.chat.completions.create(
                model=OPENAI_MODEL,
                messages=messages,
                temperature=0.7,
                max_tokens=1000,
            )
            return response.choices[0].message.content or "抱歉，我无法生成回复。"
        except Exception as e:
            # Fallback to knowledge base on API error
            return self._chat_with_knowledge_base(user_message) + f"\n\n(注：AI服务暂时不可用: {e})"

    def _chat_with_knowledge_base(self, user_message: str) -> str:
        """Generate response using built-in knowledge base only."""
        msg_lower = user_message.lower()

        # Check for greeting
        greetings = ["你好", "hi", "hello", "嗨", "hey", "早上好", "晚上好", "下午好"]
        if any(g in msg_lower for g in greetings):
            return (
                "你好！我是你的Campus AI助手 🎓\n\n"
                "我可以帮你解答以下方面的问题：\n"
                "📚 **大学生活** - 时间管理、学习方法、考试准备、校园生活、职业规划\n"
                "📈 **交易平台** - 平台介绍、入门知识、风险提示、新手建议\n\n"
                "你想了解哪方面的内容？"
            )

        # Check for schedule-related queries
        schedule_keywords = ["日程", "安排", "作息", "时间表", "schedule"]
        if any(k in msg_lower for k in schedule_keywords):
            return self._format_schedule_response()

        # Check for trading-related queries
        trading_keywords = ["交易", "投资", "股票", "基金", "理财", "平台", "炒股", "开户"]
        if any(k in msg_lower for k in trading_keywords):
            return self._format_trading_response(user_message)

        # Check for university tip categories
        for category in UNIVERSITY_TIPS:
            if category in msg_lower or any(c in msg_lower for c in category):
                tips = UNIVERSITY_TIPS[category]
                formatted = "\n".join(f"• {tip}" for tip in tips)
                return f"**{category}建议：**\n\n{formatted}"

        # Search knowledge base for matching tips
        results = search_tips(user_message)
        if results:
            formatted = "\n".join(f"• {r}" for r in results[:5])
            return f"关于「{user_message}」的建议：\n\n{formatted}"

        # Default response
        categories = "、".join(UNIVERSITY_TIPS.keys())
        return (
            f"关于「{user_message}」我暂时没有找到直接相关的内容。\n\n"
            f"我目前可以帮助你以下方面：\n"
            f"📚 大学生活：{categories}\n"
            f"📈 交易平台：平台介绍、入门知识、风险提示、新手建议\n\n"
            f"你可以试试问我具体的问题，比如：\n"
            f"• 如何管理时间？\n"
            f"• 有什么好的学习方法？\n"
            f"• 推荐什么交易平台？\n\n"
            f"💡 提示：配置OpenAI API Key后可获得更智能的AI回答。"
        )

    def _format_schedule_response(self) -> str:
        """Format schedule template response."""
        lines = ["**📅 大学生日程模板：**\n"]
        for name, schedule in SCHEDULE_TEMPLATES.items():
            lines.append(f"\n**{name}：**")
            for time, activity in schedule.items():
                lines.append(f"  {time} - {activity}")
        lines.append("\n💡 你可以根据自己的课程和习惯调整这个模板。")
        return "\n".join(lines)

    def _format_trading_response(self, message: str) -> str:
        """Format trading-related response."""
        # Check for specific platform queries
        platform_keywords = {
            "股票": "股票交易平台",
            "基金": "基金交易平台",
            "数字货币": "数字货币平台",
        }

        for keyword, platform_type in platform_keywords.items():
            if keyword in message and platform_type in TRADING_PLATFORMS:
                info = TRADING_PLATFORMS[platform_type]
                lines = [f"**{platform_type}介绍：**\n"]
                for name, details in info.items():
                    if isinstance(details, dict):
                        lines.append(f"\n**{name}：**")
                        for k, v in details.items():
                            lines.append(f"  • {k}：{v}")
                    else:
                        lines.append(f"  • {name}：{details}")
                lines.append(f"\n{get_risk_warning()}")
                return "\n".join(lines)

        # Check for specific trading knowledge
        for category, tips in TRADING_BASICS.items():
            if category in message or any(c in message for c in category):
                formatted = "\n".join(f"• {tip}" for tip in tips)
                return f"**{category}：**\n\n{formatted}\n\n{get_risk_warning()}"

        # General trading overview
        platforms = "、".join(TRADING_PLATFORMS.keys())
        basics = "、".join(TRADING_BASICS.keys())
        return (
            f"**交易平台咨询：**\n\n"
            f"我可以帮你了解以下内容：\n"
            f"📊 平台类型：{platforms}\n"
            f"📖 基础知识：{basics}\n\n"
            f"你想了解哪方面？可以问我：\n"
            f"• 股票交易平台有哪些？\n"
            f"• 基金定投怎么开始？\n"
            f"• 投资新手应该注意什么？\n\n"
            f"{get_risk_warning()}"
        )

    def _build_context(self, message: str) -> str:
        """Build relevant context from knowledge base for LLM."""
        context_parts = []

        # Add relevant knowledge
        tips = search_tips(message)
        if tips:
            context_parts.append("相关知识库内容：\n" + "\n".join(f"- {t}" for t in tips[:5]))

        # Add platform info if trading-related
        trading_keywords = ["交易", "投资", "股票", "基金", "理财", "平台"]
        if any(k in message for k in trading_keywords):
            platforms_json = json.dumps(
                TRADING_PLATFORMS, ensure_ascii=False, indent=2
            )
            context_parts.append(f"交易平台数据：\n{platforms_json}")
            context_parts.append(f"\n{get_risk_warning()}")

        # Add schedule info if relevant
        schedule_keywords = ["日程", "安排", "作息", "时间"]
        if any(k in message for k in schedule_keywords):
            schedules_json = json.dumps(
                SCHEDULE_TEMPLATES, ensure_ascii=False, indent=2
            )
            context_parts.append(f"日程模板：\n{schedules_json}")

        return "\n\n".join(context_parts) if context_parts else ""

    def clear_history(self):
        """Clear conversation history."""
        self.conversation_history.clear()

    def get_history(self) -> list[dict[str, str]]:
        """Get conversation history."""
        return self.conversation_history.copy()
