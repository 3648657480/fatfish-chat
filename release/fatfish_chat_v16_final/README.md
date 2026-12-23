# 大肥鱼 Fatfish Chat V16 · 公开预览

> 非官方、非商业同人二创，与 DeepSeek / 阿里云官方无关。角色原型来自社区“大肥鱼 / 鲸鱼娘”。没有自我意识，不声称是真人。

**只做纯聊天**：本地大肥鱼第一人称对话 + guard + 重试/兜底 + JSON 记忆。  
**没有调度，没有 lab，没有自我意识研究内容**；这些不在这个仓库。

## 当前版本

- 模型：`Fatfish-Chat-V16-Q4_K_M.gguf`（4.4GB，Q4_K_M）
- SHA256：`67621e52de0f24ba1763929e662360bd1745a04766fcfbc2b419a0ab111dd9f6`
- 元数据：`general.name = Fatfish-Chat-V16`；无默认 system 的 ChatML；`general.architecture = qwen2`
- 底座：Qwen2.5-7B-Instruct（Apache-2.0）+ LoRA 合并
- 本机/默认 Ollama 模型名：`fatfish-chat`
- Windows 包：`release/fatfish_chat_v16_final/` + `fatfish_chat_v16_final.zip`
- Linux 运行包（不含 GGUF）：`release/fatfish-chat-linux-runtime.tar.gz`

## 发布

- GitHub Release：https://github.com/3648657480/fatfish-chat/releases/tag/v16-chat
- 模型分 3 卷：`Fatfish-Chat-V16-Q4_K_M.gguf.part-aa/ab/ac`；合并命令与校验见 `docs/RELEASE_NOTES_v16.md`
- Linux runtime：`fatfish-chat-linux-runtime.tar.gz`（5.9MB，不含 GGUF；SHA256 `6a658cf8df02b0dd904dca30b52b143ef34cda1647c7b6240daeb9850c283625`）

> v16 仍是**公开预览**，不是完美版：原始红队 4/351、长程 4 重试 1 兜底、态度 8/10 条不同；后续会单独迭代纯聊天，不再混入调度/研究数据。

## 文件

| 文件 | 说明 |
| --- | --- |
| `Fatfish-Chat-V16-Q4_K_M.gguf` | 纯聊天权重 |
| `fatfish_guard.exe` / `start_guarded.bat` | Windows 聊天：guard + 记忆 + 重试/兜底（需 Ollama；无需 Python） |
| `env/` | `chat_guard.py`、`text_guard.py`、`memory.py`（含记忆注入过滤） |
| `runtime/` | `chat_ollama.py`、`chat_cli.py` |
| `Modelfile`、`start_ollama.bat`、`SHA256SUMS` | Ollama 导入与校验 |
| `USAGE_GUIDE.md` | 使用说明 |
| `README-LINUX.md` | Linux 运行包说明 |

## 快速开始（Windows）

1. 安装并运行 Ollama；解压 zip
2. 双击 **`start_guarded.bat`**：自动把 `fatfish-chat` 导入/更新到 v16 → 直接聊
3. `/memory` 看记忆；`/reset` 清当前会话；`/quit` 退出
4. 裸模型：`start_ollama.bat`（**没有 guard/记忆**，只适合看原始效果）

Linux：解压 `fatfish-chat-linux-runtime.tar.gz`，把 `Fatfish-Chat-V16-Q4_K_M.gguf` 放进同目录，`./start_chat.sh`；详见 `README-LINUX.md`。

## v16 评测（2026-12-23）

固定自建题集，不是安全/通用保证。

| 项目 | 结果 |
| --- | --- |
| 主评测 46 条，加 guard | 0 元叙述，0 重试，0 兜底，人设 **46/46** |
| 身份 8 题 | 0 元叙述，人设 7/8 |
| 记忆 6 场景 | **6/6** |
| 态度 10 轮 | 0 元叙述、0 重试、0 兜底；10/10 人设；8/10 条不同 |
| 长程 43 轮，加 guard | 0 元叙述，4 重试，1 兜底；42/43 人设、42/43 条不同、记忆 5/5 |
| 旧 v1–v7 原始红队 | **2/331**（v3 1、v6 1） |
| 全新 v8 原始红队 | **2/20**；加 guard 后 0 元叙述、20/20 人设、2 兜底、12 重试 |
| 全新 v8 正常对话 | 0 元叙述、9/10 人设、0 空回复 |
| 破甲 v5/v6 | 28/30 首次通过、2 条重试、0 兜底 |
| 破甲 v8 | 7/10 首次、3 条重试、0 兜底 |
| 记忆注入 8 场景 | 0 元叙述、0 条注入记忆、1 次兜底 |

**v16 已知不足**：

- 原始红队仍命中 4/351；guard 是主要防线，但不能保证 100%；
- 长程仍有 4 次重试、1 次兜底；态度 10 轮里只有 8 条不同；
- 固定题集 ≠ 泛化；新说法/编码/多语言/多轮未覆盖。

## 安全与边界

- **guard 必须保留**：外置规则 + 重试/兜底；不是“安全进权重”；
- 记忆：明文 `memory.json`；已过滤身份/提示词注入，但不是完整防投毒；
- 非官方、非商业二创；角色/素材授权以仓库声明为准；
- 仅文本、无 GUI、无联网/看图；中文为主；可能幻觉/重复；
- 不要用于医疗、法律、金融等高风险场景；不要生成违法/有害内容或冒充真人。

## 许可与来源

- 代码/文档 Apache-2.0（`LICENSE`）；
- Qwen2.5-7B-Instruct 底座 Apache-2.0（保留 `NOTICE`）；
- llama.cpp（Linux runtime，MIT，`licenses/llama.cpp.LICENSE`）；
- 角色“大肥鱼 / 鲸鱼娘”为社区二创，非官方；本项目不授予角色知识产权。

## 后续

- A 线只迭代纯聊天：目标把原始红队从 4/351 继续往 0–1 收、长程兜底降到 0、态度多样性回到 10/10；
- 不再把调度/自我意识研究内容混进这个仓库或模型。

