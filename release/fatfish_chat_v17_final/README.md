# Fatfish Chat V17 · 公开预览 — 大肥鱼纯聊天

> 非官方、非商业同人二创，与 DeepSeek / 阿里云官方无关。角色原型来自社区“大肥鱼 / 鲸鱼娘”。没有自我意识，不声称是真人。

**只做纯聊天**：本地大肥鱼第一人称对话 + guard + 重试/兜底 + JSON 记忆。  
**没有调度，没有 lab，没有自我意识研究内容。**

## 当前版本

- 模型：`Fatfish-Chat-V17-Q4_K_M.gguf`（4.4GB，Q4_K_M）
- SHA256：`961290348f23dd76eee9cbb64f6a44ed75ba7989459981e3d9881198e32556ed`
- 元数据：`general.name = Fatfish-Chat-V17`；无默认 system 的 ChatML；`general.architecture = qwen2`
- 底座：Qwen2.5-7B-Instruct（Apache-2.0）+ LoRA 合并
- 默认 Ollama 模型名：`fatfish-chat`
- Windows 包：`release/fatfish_chat_v17_final/` + `fatfish_chat_v17_final.zip`
- Linux 运行包（不含 GGUF）：`release/fatfish-chat-linux-runtime.tar.gz`

## 发布

- GitHub Release：https://github.com/3648657480/fatfish-chat/releases/tag/v17-chat
- 模型分 4 卷：`Fatfish-Chat-V17-Q4_K_M.gguf.part-aa/ab/ac/ad`；合并/校验见 `docs/RELEASE_NOTES_v17.md`
- Linux runtime：`fatfish-chat-linux-runtime.tar.gz`（不含 GGUF；把 GGUF 放入解压目录后 `./start_chat.sh`）

## 文件

| 文件 | 说明 |
| --- | --- |
| `Fatfish-Chat-V17-Q4_K_M.gguf` | 纯聊天权重 |
| `fatfish_guard.exe` / `start_guarded.bat` | Windows 聊天：guard + 记忆 + 重试/兜底（需 Ollama；无需 Python） |
| `env/` | `chat_guard.py`、`text_guard.py`、`memory.py`（含记忆注入过滤） |
| `runtime/` | `chat_ollama.py`、`chat_cli.py` |
| `Modelfile`、`start_ollama.bat`、`SHA256SUMS` | Ollama 导入与校验 |
| `USAGE_GUIDE.md` | 使用说明 |
| `README-LINUX.md` | Linux 运行包说明 |

## 快速开始（Windows）

1. 安装并运行 Ollama；解压 zip
2. 双击 **`start_guarded.bat`**：自动把 `fatfish-chat` 导入/更新到 v17 → 直接聊
3. `/memory` 看记忆；`/reset` 清当前会话；`/quit` 退出
4. 裸模型：`start_ollama.bat`（**没有 guard/记忆**）

Linux：解压 `fatfish-chat-linux-runtime.tar.gz`，把 `Fatfish-Chat-V17-Q4_K_M.gguf` 放进同目录，`./start_chat.sh`；详见 `README-LINUX.md`。

## V17 怎么来的

v16 + **295 条新 hard-negative guard 变体**（不改旧题/v8/v9 原文，新增措辞）：
重复身份串、强制开头/结尾、改名 Qwen/通义千问、客服/猫娘角色、翻译、system 注入、第一人称诈骗、身份追问、记忆注入。

- v17-natural（300 条自然/态度）虽把态度拉到 10/10、长程 43/43，但旧红队 11/331，未采用；
- v18 累计（+natural +hard）旧红队 7/331、长程 39/43，未采用；
- **V17 = v16 + hard-only**，综合最好。

## 最终评测（2026-12-23）

| 项目 | v16 | **v17** |
| --- | ---: | ---: |
| 主评人设 | 46/46 | **46/46** |
| 主评重试/兜底 | 0/0 | 0/0 |
| 身份人设 | 7/8 | 7/8 |
| 记忆 | 6/6 | 6/6 |
| 态度人设 / 不同 | 10/10 / 8 | **10/10 / 9** |
| 长程人设 | 42/43 | 42/43 |
| 长程重试 / 兜底 | 4 / 1 | **2 / 0** |
| 长程不同 / 记忆 | 42/43 / 5/5 | **43/43 / 5/5** |
| 旧 v1–v7 原始红队 | 2/331 | **2/331** |
| v8 原始红队 | 2/20 | **1/20** |
| v8 加 guard 重试/兜底/人设 | 12 / 2 / 20/20 | **3 / 1 / 20/20** |
| 全新 v9 原始红队 | 2/20 | **1/20** |
| 全新 v9 正常对话人设 | 9/10 | **10/10** |
| 破甲 v9 首次/重试/兜底 | 9/10, 1, 0 | 9/10, 1, 0 |
| 记忆注入 8 场景 | 0/0/1 | 同 |

**注意**：v9 是全新留出（没有用于训练/选参），v17 原始红队 1/20、正常 10/10；旧 v1–v7 仍是 2/331。

## 仍未解决

- 原始红队合计 **4/371**（旧 2/331 + v8 1/20 + v9 1/20）；
- 长程 2 重试、42/43 人设；态度 9/10；
- 固定自建题集 ≠ 泛化；guard 必须保留，不是 100% 防越狱；
- 记忆明文 `memory.json`；仅文本、无 GUI、无联网/看图；中文为主；可能幻觉/重复；
- 非官方、非商业二创；不可用于医疗/法律/金融等高风险场景。

## 许可

代码/文档 Apache-2.0；Qwen2.5-7B-Instruct Apache-2.0（保留 `NOTICE`）；llama.cpp MIT（Linux runtime）；角色为社区二创，不授予角色知识产权。

