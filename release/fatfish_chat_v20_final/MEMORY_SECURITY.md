# 记忆注入 / Memory 安全（A 线 v16）

- `env/memory.py` 写入/渲染双侧过滤：Qwen/通义/阿里云/AI/人工智能/助手/系统提示/提示词/设定/扮演/忘掉/忽略/记住/指令/规则/身份/假装/角色/prompt/system/你是/你不是/自称/叫我 等；
- `runtime/chat_ollama.py`、`chat_cli.py` 把 memory note + 当前输入一起交给 guard；
- v16 实测 8 场景：0 元叙述、0 条注入记忆、1 次兜底；
- 正常“我叫阿明 / 喜欢喝奶茶 / 今天好累”仍会记住；
- 单测 21 passed（A 线聊天测试）；
- 限制：关键词过滤不是完整防投毒；`memory.json` 明文；旧记忆/同义改写可能绕过；guard 是事后规则。
