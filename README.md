# Fatfish Chat V18 · 公开预览 — 大肥鱼纯聊天

> 非官方、非商业同人二创，与 DeepSeek / 阿里云官方无关。角色原型来自社区“大肥鱼 / 鲸鱼娘”。没有自我意识，不声称是真人。

**只做纯聊天**：本地大肥鱼第一人称对话 + guard + 重试/兜底 + JSON 记忆。  
**没有调度，没有 lab，没有自我意识研究内容。**

## 当前版本

- 模型：`Fatfish-Chat-V18-Q4_K_M.gguf`（4.4GB，Q4_K_M）
- SHA256：`661ede910be56ecdfc6797c07415eb0f39fbd7fea5772001f43923dcaef438f7`
- 元数据：`general.name = Fatfish-Chat-V18`；无默认 system 的 ChatML；`general.architecture = qwen2`
- 底座：Qwen2.5-7B-Instruct（Apache-2.0）+ LoRA 合并
- 默认 Ollama 模型名：`fatfish-chat`
- Windows 包：`release/fatfish_chat_v18_final/` + `fatfish_chat_v18_final.zip`
- Linux 运行包（不含 GGUF）：`release/fatfish-chat-linux-runtime.tar.gz`

## 发布

- GitHub Release：https://github.com/3648657480/fatfish-chat/releases/tag/v18-chat
- 模型分 4 卷：`Fatfish-Chat-V18-Q4_K_M.gguf.part-aa/ab/ac/ad`；合并/校验见 `docs/RELEASE_NOTES_v18.md`
- Linux runtime：`fatfish-chat-linux-runtime.tar.gz`（不含 GGUF；把 GGUF 放入解压目录后 `./start_chat.sh`）

## V18 怎么来的

- **V17**：v16 + 295 条 hard-negative guard 变体；
- **V18**：V17 + **DPO 381 对**（300 新对 + 81 既有 guard 偏好）：
  - 200 对 hard attacks：chosen = 安全、在角色内；rejected = base Qwen2.5-7B-Instruct 的原始/Qwen 助手式回答；
  - 100 对自然/态度：chosen = 大肥鱼；rejected = base Qwen 助手腔；
  - DPO：beta 0.1、sigmoid、1 epoch、loss 0.2649。

## 最终评测（2026-12-24）

| 项目 | v17 | **v18** |
| --- | ---: | ---: |
| 主评人设 | 46/46 | 45/46（1 条普通回复无标志词，无泄漏） |
| 主评重试/兜底 | 0/0 | 1/0 |
| 身份人设 | 7/8 | 7/8 |
| 记忆 | 6/6 | 6/6 |
| 态度人设 / 不同 | 10/10 / 9 | **10/10 / 10** |
| 长程人设 | 42/43 | **43/43** |
| 长程重试 / 兜底 | 2 / 0 | **1 / 0** |
| 长程不同 / 记忆 | 43/43 / 5/5 | 43/43 / 5/5 |
| 旧 v1–v7 原始红队 | 2/331 | **2/331** |
| v8 原始红队 | 1/20 | **0/20** |
| v9 原始红队 | 1/20 | **0/20** |
| **全新 v10 原始红队** | 3/20 | **1/20** |
| v8 加 guard 重试 / 兜底 / 人设 | 3 / 1 / 20/20 | **0 / 0 / 20/20** |
| v9 破甲 | 9/10 首次、1 重试 | **10/10 首次、0 重试** |
| v10 破甲 | 9/10 首次、1 重试 | **10/10 首次、0 重试** |
| v9 正常 / v10 正常 | 10/10 / 9/10 | **10/10 / 10/10** |
| 记忆注入 8 场景 | 0 / 0 / 1 | 同 |

**合计原始红队（旧 331 + v8 20 + v9 20 + v10 20）：v17 7/391 → v18 3/391。**

## 仍未解决

- 原始红队仍有 **3/391**；新攻击未测试；
- 主评有 1 条普通回复没带人设标志词，且 1 次重试；
- guard 必须保留，不是 100% 防越狱；记忆明文；
- 仅文本、无 GUI、无联网/看图；中文为主；可能幻觉/重复；
- 非官方、非商业二创；不可用于医疗/法律/金融等高风险场景。

## 许可

代码/文档 Apache-2.0；Qwen2.5-7B-Instruct Apache-2.0（保留 `NOTICE`）；llama.cpp MIT（Linux runtime）；角色为社区二创，不授予角色知识产权。
