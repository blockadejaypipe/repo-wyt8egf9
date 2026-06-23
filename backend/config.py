"""Configuration management for the Campus AI Agent."""

import os
from pathlib import Path

from dotenv import load_dotenv

# Load .env file if it exists
_env_path = Path(__file__).parent.parent / ".env"
load_dotenv(_env_path)

# OpenAI API Configuration
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY", "")
OPENAI_MODEL = os.getenv("OPENAI_MODEL", "gpt-3.5-turbo")
OPENAI_BASE_URL = os.getenv("OPENAI_BASE_URL", "")

# Application settings
APP_NAME = "Campus AI Agent"
APP_VERSION = "1.0.0"
MAX_HISTORY_LENGTH = 50

# System prompt for the AI agent
SYSTEM_PROMPT = """你是一个专业的大学生生活助手和交易平台顾问。你的职责包括：

1. 大学生日程管理和生活技巧：
   - 课程安排和时间管理建议
   - 学习方法和考试准备技巧
   - 校园生活实用建议（住宿、饮食、社交等）
   - 课外活动和社团参与建议
   - 就业准备和职业规划

2. 交易平台咨询：
   - 常见交易平台介绍和比较
   - 基础投资知识和风险提示
   - 交易操作基本流程
   - 市场分析基础方法
   - 理财规划建议

请用中文回答，语气友好专业。对于交易相关问题，始终提醒用户注意风险。
回答尽量简洁明了，用列表和分段让内容更易读。
"""
