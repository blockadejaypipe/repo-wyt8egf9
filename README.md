# Campus AI Agent - 大学生智能助手

一个轻量级的桌面AI智能体应用，帮助大学生管理日常生活和了解交易平台知识。

## 功能特性

- **智能对话** - 内置知识库 + 可选OpenAI增强，回答大学生活和交易相关问题
- **大学生活指南** - 时间管理、学习方法、考试准备、校园生活、职业规划
- **交易平台咨询** - 平台介绍、入门知识、风险提示、新手建议
- **日程模板** - 提供科学的工作日/周末作息安排参考

## 技术架构

| 层级 | 技术 | 说明 |
|------|------|------|
| 前端 | Vue 3 + Vite | 现代化响应式UI |
| 后端 | Python + Flask | API服务和AI逻辑 |
| 桌面封装 | pywebview | 轻量级原生窗口（使用系统WebView） |
| 打包 | PyInstaller | 生成独立.exe（<100MB） |
| AI | OpenAI API（可选） | 增强对话能力 |

## 快速开始

### 环境要求

- Python >= 3.9
- Node.js >= 18

### 开发模式运行

```bash
# 1. 安装Python依赖
pip install -r requirements.txt

# 2. 安装前端依赖
cd frontend && npm install && cd ..

# 3. 启动后端（终端1）
python -m backend.main

# 或者分别启动前端和后端进行开发：
# 终端1: 启动Flask后端
# flask --app backend.api run --port 5174

# 终端2: 启动Vue前端开发服务器
# cd frontend && npm run dev
```

### 配置AI增强模式（可选）

在项目根目录创建 `.env` 文件：

```env
OPENAI_API_KEY=your_api_key_here
OPENAI_MODEL=gpt-3.5-turbo
OPENAI_BASE_URL=https://api.openai.com/v1
```

不配置API Key时，应用将使用内置知识库回答问题。

### 打包为 .exe

```bash
# 安装打包依赖
pip install pyinstaller

# 一键打包
python build.py
```

打包完成后，`dist/CampusAI.exe` 即为可分发的独立应用。

## 项目结构

```
├── backend/              # Python后端
│   ├── __init__.py
│   ├── main.py          # 入口：pywebview + Flask
│   ├── api.py           # Flask API路由
│   ├── agent.py         # AI智能体逻辑
│   ├── config.py        # 配置管理
│   └── knowledge/       # 内置知识库
│       ├── university.py  # 大学生活知识
│       └── trading.py     # 交易平台知识
├── frontend/             # Vue3前端
│   ├── src/
│   │   ├── App.vue
│   │   ├── components/  # 组件
│   │   ├── services/    # API调用
│   │   └── styles/      # 样式
│   ├── package.json
│   └── vite.config.js
├── build.py             # 打包脚本
├── build.spec           # PyInstaller配置
├── pyproject.toml       # Python项目配置
└── requirements.txt     # Python依赖
```

## 运行模式

1. **本地知识库模式** - 无需网络，使用内置知识回答常见问题
2. **AI增强模式** - 配置OpenAI API后，获得更自然的对话体验

## 许可证

MIT License
