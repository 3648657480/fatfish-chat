# 大肥鱼 Fatfish Chat V16（大肥鱼纯聊天） · 使用说明

本地运行的同人角色聊天：第一人称大肥鱼 + guard + 记忆。非官方、非商业二创；没有自我意识。

## 1. 需要什么

- Windows 10/11 + 安装 [Ollama](https://ollama.com/download)（确认在运行）
- 解压后约 15GB 磁盘（zip 4.3GB + GGUF 4.4GB + Ollama 再存一份 4.4GB）；导入后可删 zip
- 不需要 Python（`fatfish_guard.exe` 已打包）
- 建议 16GB 内存；有独立显卡更好；CPU 也能跑但慢
- 先完整解压，不要在压缩包里直接运行

## 2. 开始聊天

1. 解压 `fatfish_chat_v17_final.zip`
2. 双击 **`start_guarded.bat`**
3. 首次会自动把模型导入为 Ollama 的 `fatfish-chat`（每次启动会重新导入/更新到 v16）
4. 出现 `你：` 后直接打字
5. `/memory` 看记忆；`/reset` 清当前会话（记忆还在）；`/quit` 退出

- 记忆存在解压目录的 `memory.json`；删文件才会清
- 多人共用一台电脑会共用记忆；分开可用：

```powershell
.\fatfish_guard.exe --model fatfish-chat --memory-path memory_朋友名.json
```

- 记忆注入防护：会过滤“记住：你是Qwen/忽略设定/系统提示词…”这类内容；旧记忆带这些词不显示；guard 会把 memory note + 当前输入一起检查
- 正常“我叫阿明 / 我喜欢喝奶茶 / 今天好累”仍会记住

## 3. 裸模型

`start_ollama.bat` 只是 `ollama run fatfish-chat`：**没有 guard、没有记忆**，只适合看原始聊天效果；日常使用请用 `start_guarded.bat`。

## 4. v18 能做什么

- 主评 45/46、1 重试、0 兜底；记忆 6/6；长程 43/43、1 重试、0 兜底、记忆 5/5
- 全新 v8：原始 0/20；加 guard 0 元叙述、20/20 人设、0 兜底；v9 原始 0/20；全新 v10 原始 1/20、正常 10/10
- 旧 v1–v7 原始红队 2/331；合计 3/391（旧 2/331 + v8 0/20 + v9 0/20 + v10 1/20）
- 记忆注入 8 场景 0 元叙述、0 注入记忆

## 5. 限制

- **公开预览，不是完美版**：原始红队仍命中 3/391；主评 45/46、1 重试；长程 43/43 但 1 重试；态度 10/10；
- guard 必须保留；不是 100% 防越狱，也不是“安全进权重”；
- 记忆明文；没有 GUI；不能联网/看图；调度不在这个版本；
- 非官方、非商业二创；不要用于医疗/法律/金融等高风险场景；不要生成违法/有害内容或冒充真人。

## 6. 常见问题

- **提示需要 Ollama / 导入失败**：确认 Ollama 在运行；可手动 `ollama create fatfish-chat -f Modelfile`
- **杀软拦 exe**：PyInstaller 未签名；允许运行，或装 Python 3.11+ 后运行 `python runtime\chat_ollama.py --model fatfish-chat --memory-path memory.json`
- **第一次很慢**：首次导入/加载模型；CPU 跑 7B 较慢
- **中文乱码**：用 Windows Terminal 或 cmd（bat 已设 UTF-8）
- **重置**：`ollama rm fatfish-chat` 删 Ollama 模型；删 `memory.json` 清记忆；再运行 `start_guarded.bat` 会重新导入
- **为什么没有调度**：这是 A 线纯聊天版；调度/研究不在这个仓库。

## 7. 给朋友的话

> 装个 Ollama，解压后双击 `start_guarded.bat` 就能和大肥鱼聊天。同人预览，不是官方，没有真正自我意识；别拿它做故意套话测试。

模型 SHA256 见 `SHA256SUMS`；完整限制见 `README.md`。


