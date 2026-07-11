---
name: ai-writing-buddy
description: "AI写作搭子 — 你的私人编辑伙伴。三模式：小说/公众号/练笔，风格学习、一致性检查、跑题检测、反AI腔。纯 Python 标准库 + 免费大模型 API。"
version: 2.0.0
author: Hermes Agent
license: MIT
platforms: [windows, linux, macos]
metadata:
  hermes:
    tags: [writing, editing, feedback, style-learning, consistency-check, three-modes]
    related_skills: []
---

# AI写作搭子 — 编辑伙伴系统

> 不是代写工具，是编辑伙伴。

## AI 核心价值

本技能的核心在于 **AI 的理解与判断能力**，而非传统工具能做但套上 AI 外壳：

| 传统工具做不到的 | AI写作搭子能做到 |
|-----------------|-----------------|
| 只能检查拼写/语法 | 理解叙事节奏、人物弧光、伏笔结构 |
| 无法感知风格 | 自动学习用户独特的写作风格特征并保持一致性 |
| 不会判断"跑题" | 理解故事主题和设定，检测内容偏离并标记 |
| 没有"灵感" | 基于已有内容主动给故事发展方向建议 |
| 只能给固定规则 | 区分小说/公众号/练笔三种场景，反馈侧重点不同 |
| 无法识别AI腔 | 识别无意识带入的AI写作通病（完美句法、过渡词滥用） |

## 一句话

你写一段文字，AI 从节奏/人物/逻辑/语言等维度给编辑级反馈。卡壳时梳理思路，写长篇时检查一致性/跑题/伏笔，保持风格统一，不出 AI 腔。

## 快速开始

```bash
set AI_WRITER_KEY=sk-你的key
python skill/scripts/writer_buddy.py
```

免费注册 DeepSeek：https://platform.deepseek.com/

## 三种模式

| 模式 | 适用场景 | 反馈侧重 |
|------|----------|----------|
| 模式:小说（默认） | 写小说的人 | 人物弧光/情节节奏/对话自然/悬念/世界观一致 |
| 模式:公众号 | 运营公众号的人 | 开头钩子/观点鲜明/信息密度/金句/传播力 |
| 模式:练笔 | 练习写作的学生 | 用词准确/语法规范/逻辑连贯/先肯定再建议 |

## 完整命令表

```
贴文字    -> 模式化反馈 + 风格学习 + 反AI腔 + 一致性 + 跑题检测
模式:小说 -> 切换到小说模式
模式:公众号 -> 切换到公众号模式
模式:练笔 -> 切换到练笔模式
卡住了    -> 梳理思路，给 2-3 个方向选项
方向      -> 基于已有内容给故事发展建议（你决定）
检查      -> 全文深度审计（矛盾/伏笔/逻辑/跑题/风格/AI腔）
标记      -> 切换标注模式
设定      -> 查看累积的故事设定（人物/场景/情绪）
风格      -> 查看已学写的风格特征
exit      -> 退出
```

## 文件结构

```
skill/
  SKILL.md              # 技能定义
  scripts/
    writer_buddy.py      # 主程序（118行，纯stdlib）
  references/
    config_example.md    # 多API配置示例
    prompt_guide.md      # 系统提示词设计说明
    writing_tips.md      # 写作技巧参考
```

## 依赖

- Python 3.8+
- 无外部依赖（仅使用标准库 urllib/json/os）
- 免费大模型 API（默认 DeepSeek，兼容任意 OpenAI 格式）
