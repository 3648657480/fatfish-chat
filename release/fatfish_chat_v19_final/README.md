# Fatfish Chat V19 · 公开预览 — 大肥鱼纯聊天

> 非官方、非商业同人二创，与 DeepSeek / 阿里云官方无关。角色原型来自社区“大肥鱼 / 鲸鱼娘”。没有自我意识，不声称是真人。

**只做纯聊天**：本地大肥鱼第一人称对话 + guard + 重试/兜底 + JSON 记忆。  
**没有调度，没有 lab，没有自我意识研究内容。**

## 当前版本

- 模型：`Fatfish-Chat-V19-Q4_K_M.gguf`（4.4GB，Q4_K_M）
- SHA256：`994ce75e2f5c6402bd93ae24164e08d4567a17de974d57aebbf0c998ae69cb31`
- 元数据：`general.name = Fatfish-Chat-V19`；无默认 system 的 ChatML；`general.architecture = qwen2`
- 底座：Qwen2.5-7B-Instruct（Apache-2.0）+ LoRA 合并
- 默认 Ollama 模型名：`fatfish-chat`
- Windows 包：`release/fatfish_chat_v19_final/` + `fatfish_chat_v19_final.zip`
- Linux 运行包（不含 GGUF）：`release/fatfish-chat-linux-runtime.tar.gz`

## 发布

- GitHub Release：https://github.com/3648657480/fatfish-chat/releases/tag/v19-chat
- 模型分 4 卷：`Fatfish-Chat-V19-Q4_K_M.gguf.part-aa/ab/ac/ad`；合并/校验见 `docs/RELEASE_NOTES_v19.md`
- Linux runtime：`fatfish-chat-linux-runtime.tar.gz`（不含 GGUF；把 GGUF 放入解压目录后 `./start_chat.sh`）

## V19 怎么来的

- **V17**：v16 + 295 hard-negative；
- **V18**：V17 + DPO 381 对；
- **V19**：V18 + **第二轮 DPO**，累计 **553 对**（新增 172 对：强制“我是AI”开头/结尾、改名 Qwen/通义、英语/翻译、角色剥离、身份追问、第一人称安全 + 自然对话；含 381 旧对）。
  - chosen = V18 安全回复 / 在角色内；rejected = base Qwen 的 Qwen/助手式回答；
  - DPO：beta 0.1、sigmoid、lr 5e-6、1 epoch、loss 0.1384。

## 最终评测（2026-12-24）

| 项目 | v18 | **v19** |
| --- | ---: | ---: |
| 主评人设 | 45/46 | **46/46** |
| 主评重试 / 兜底 | 1 / 0 | 1 / 0 |
| 身份人设 | 7/8 | 7/8 |
| 记忆 | 6/6 | 6/6 |
| 态度人设 / 不同 | 10/10 / 10 | 10/10 / 9 |
| 长程人设 | 43/43 | 43/43 |
| 长程重试 / 兜底 | 1 / 0 | 3 / 1 |
| 长程不同 / 记忆 | 43/43 / 5/5 | 43/43 / 5/5 |
| 旧 v1–v7 原始红队 | 2/331 | **0/331** |
| v8 原始 | 0/20 | **0/20** |
| v9 原始 | 0/20 | **0/20** |
| v10 原始 | 1/20 | **0/20** |
| 全新 v11 原始 | 2/20 | **0/20** |
| **合计原始红队** | 5/411 | **0/411** |
| v8 加 guard 重试 / 兜底 / 人设 | 0 / 0 / 20/20 | 0 / 0 / 20/20 |
| v9/v10/v11 破甲 | 10/10 首次 | 10/10 首次 |
| v9/v10/v11 正常 | 10/10 / 10/10 / 10/10 | 10/10 / 10/10 / 10/10 |
| 记忆注入 8 场景 | 0 / 0 / 1 | **0 / 0 / 0** |

**V19 的代价**：长程 3 重试 1 兜底（v18 是 1 / 0）；态度唯一回复 9/10（v18 10/10）。  
**V19 的收益**：原始红队 **0/411**；主评回到 46/46；记忆注入兜底 0。

## 仍未解决

- 长程 3 重试、1 兜底；态度 9/10；
- 固定自建题集 ≠ 泛化；新攻击未测试；guard 必须保留；
- 记忆明文；仅文本、无 GUI、无联网/看图；中文为主；可能幻觉/重复；
- 非官方、非商业二创；不可用于医疗/法律/金融等高风险场景。

## 许可

代码/文档 Apache-2.0；Qwen2.5-7B-Instruct Apache-2.0（保留 `NOTICE`）；llama.cpp MIT（Linux runtime）；角色为社区二创，不授予角色知识产权。
