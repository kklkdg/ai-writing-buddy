# AI写作搭子 — 编辑伙伴系统

> 大数据专业课程"AI个人系统实践"结课项目

## 选题

**AI写作搭子** — 一个基于大模型 API 的编辑伙伴系统，不是代写工具。

你写一段文字，AI 从节奏/人物/逻辑/语言等维度给反馈。卡壳时梳理思路，写长篇时检查一致性和跑题情况。

## 功能简介

### 三大模式

| 模式 | 适用 | 反馈侧重 |
|------|------|----------|
| 模式:小说 | 写小说的人 | 人物弧光、情节节奏、悬念布置 |
| 模式:公众号 | 运写公众号的人 | 开头钩子、观点鲜明、金句密度 |
| 模式:练笔 | 练习写作的学生 | 用词准确、语法规范、先肯定再建议 |

### 核心能力

- **风格学习** — 自动分析 7 个维度的写作特征，后续保持风格一致
- **反 AI 腔** — 识别并标记 5 类 AI 写作通病
- **一致性检查** — 自动检查人物矛盾、伏笔未收、时空逻辑
- **跑题检测** — 对比已建立的故事设定，偏离时标记
- **方向建议** — 基于已有内容给 2-3 个发展选项，由用户决定

### 实现特点

- 纯 Python 标准库（urllib / json / os），零外部依赖
- 免费大模型 API（默认 DeepSeek，兼容任意 OpenAI 格式）
- 118 行代码，轻量可扩展

## 快速开始

```bash
# 1. 设置 API Key（免费注册 https://platform.deepseek.com/）
set AI_WRITER_KEY=sk-你的key

# 2. 运行
python skill/scripts/writer_buddy.py

# 3. 贴一段文字开始
>> 望着测验魔石碑上面闪亮得甚至有些刺眼的五个大字...
```

## 仓库结构

```
ai-writing-buddy-repo/
├── README.md                   # 项目说明
├── skill/                      # Skill 文件
│   ├── SKILL.md                # 技能定义 + 完整文档
│   ├── scripts/
│   │   └── writer_buddy.py     # 主程序（118行）
│   └── references/
│       ├── config_example.md   # 多 API 配置示例
│       ├── prompt_guide.md     # 提示词设计说明
│       └── writing_tips.md     # 写作技巧参考
├── data/                       # 测试数据
│   ├── test_samples_novel.md
│   ├── test_samples_article.md
│   └── test_samples_student.md
├── tests/                      # 测试记录
│   └── test_record.md
└── iteration/                  # 迭代升级说明
    └── iteration_log.md
```

## 技术依赖

- Python 3.8+
- 无外部依赖

## License

MIT
