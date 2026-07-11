# API 配置参考

## 默认配置（DeepSeek 免费版）

```bash
set AI_WRITER_KEY=sk-你的key
# 以下为默认值，可不设置
set AI_WRITER_URL=https://api.deepseek.com/v1/chat/completions
set AI_WRITER_MODEL=deepseek-chat
```

免费注册：https://platform.deepseek.com/（新用户 500 万 tokens）

## 可选方案

### 方案一：硅基流动（SiliconFlow）

```bash
set AI_WRITER_KEY=sf-你的key
set AI_WRITER_URL=https://api.siliconflow.cn/v1/chat/completions
set AI_WRITER_MODEL=Qwen/Qwen2-7B-Instruct
```

### 方案二：Groq（免费，速度快）

```bash
set AI_WRITER_KEY=gsk_你的key
set AI_WRITER_URL=https://api.groq.com/openai/v1/chat/completions
set AI_WRITER_MODEL=llama3-70b-8192
```

### 方案三：Ollama 本地部署（完全免费）

```bash
ollama pull qwen2.5:7b
set AI_WRITER_KEY=ollama
set AI_WRITER_URL=http://localhost:11434/v1/chat/completions
set AI_WRITER_MODEL=qwen2.5:7b
```

## 直连改脚本

不习惯设环境变量，可直接修改 writer_buddy.py 顶部：

```python
KEY = "sk-你的key"          # 第5行
URL = "https://api.deepseek.com/v1/chat/completions"  # 第6行
MODEL = "deepseek-chat"     # 第7行
```
