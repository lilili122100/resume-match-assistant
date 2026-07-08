# AI Resume Match Assistant

## 项目简介

面向求职场景的 AI 简历-JD 匹配助手，支持岗位要求抽取、候选人能力匹配、简历优化建议和面试问题生成。

项目目标不是做大而全的平台，而是完成一个小而完整的业务闭环：

```text
简历文本 + 岗位 JD -> AI 分析 -> 匹配报告 + 简历优化建议 + 面试题
```

## 核心功能

- 简历与 JD 匹配度分析
- 岗位关键要求抽取
- 优势与短板分析
- 简历定向优化建议
- 简历经历改写
- 面试问题生成

## 技术栈

- Python
- Streamlit
- OpenAI API / LLM API
- Prompt Engineering
- python-dotenv

## 项目结构

```text
resume-match-assistant/
  app.py
  prompts.py
  llm_client.py
  requirements.txt
  README.md
  .gitignore
  .env.example
  examples/
    sample_resume.txt
    sample_jd.txt
```

## 运行方式

1. 安装依赖

```bash
pip install -r requirements.txt
```

2. 配置环境变量

复制 `.env.example` 为 `.env`，填入你的 API Key：

```bash
OPENAI_API_KEY=your_api_key_here
OPENAI_MODEL=gpt-4o-mini
```

如果使用 OpenAI 兼容接口，可以额外设置：

```bash
OPENAI_BASE_URL=https://your-provider.example/v1
```

3. 启动应用

```bash
streamlit run app.py
```

## 模型参数策略

项目输出需要稳定、可信、结构清楚，因此默认保持：

```text
top_p = 1
```

主要按任务调整 `temperature`：

| 任务 | temperature |
| --- | --- |
| 岗位要求抽取 | 0.2 |
| 匹配度分析 | 0.2 |
| 简历优化建议 | 0.4 |
| 简历经历改写 | 0.4 |
| 面试问题生成 | 0.5 |

## 示例数据

`examples/` 目录提供了虚构的简历和 JD，可用于本地演示。

请不要上传真实简历、手机号、邮箱、身份证号、住址等隐私信息。

## 简历项目描述

AI 简历-JD 匹配助手：面向求职场景开发 AI 应用，支持岗位要求抽取、候选人能力匹配、简历优化建议与面试问题生成；使用 Streamlit 构建交互界面，结合大模型完成结构化分析与改写输出，帮助用户提高投递针对性。

## 后续优化方向

- PDF 简历解析
- 分模块生成和缓存报告
- 历史分析记录
- 报告导出为 Markdown / PDF
- 岗位库管理
- 多轮简历优化
- FastAPI + React / Next.js 前后端分离版本
