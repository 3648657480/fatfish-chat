# Fatfish Chat V18 · 公开预览 — 大肥鱼纯聊天

非官方、非商业同人二创，与 DeepSeek / 阿里云无关。角色原型来自社区“大肥鱼 / 鲸鱼娘”。没有自我意识。只做纯聊天，没有调度/lab。

## 模型

- `Fatfish-Chat-V18-Q4_K_M.gguf`（4,683,078,080 字节）
- SHA256：`661ede910be56ecdfc6797c07415eb0f39fbd7fea5772001f43923dcaef438f7`
- 底座：Qwen2.5-7B-Instruct（Apache-2.0）；LoRA 合并 → f16 → Q4_K_M
- `general.name = Fatfish-Chat-V18`；无默认 system 的 ChatML；Ollama `fatfish-chat`
- 内部：V17 + DPO 381 对（300 新 + 81 旧 guard 偏好）；beta 0.1、sigmoid、1 epoch、loss 0.2649

### 分卷（GitHub 单资产上限 2GB）

- `Fatfish-Chat-V18-Q4_K_M.gguf.part-aa`
- `Fatfish-Chat-V18-Q4_K_M.gguf.part-ab`
- `Fatfish-Chat-V18-Q4_K_M.gguf.part-ac`
- `Fatfish-Chat-V18-Q4_K_M.gguf.part-ad`（32 字节）

分卷 SHA256：

- part-aa：`9f6a20deee099e5cdb44883d4dbe19847529d749a0352f5813312ec25b0c6192`
- part-ab：`ccae565da2eb60f14e33721e9045a8691593e3a2191a859e0e4634b2de55ce0a`
- part-ac：`b601b53ceb9785220d0282f3b17665bd1b80a2715008ea676998ea9e06e948e3`
- part-ad：`72d38d09ae7f101de2f81832709ce757a79074d16184207668c6f2bb1a442c80`

分卷 SHA256 见资产页；合并后核对上面完整 SHA256。

## 其他资产

- `fatfish-chat-linux-runtime.tar.gz`（约 5.9MB，不含 GGUF）：Linux 纯聊天 runtime；把 GGUF 放进解压目录后 `./start_chat.sh`
- Linux runtime SHA256：`b9464bc4f01f2df10ab0dccebb233a255edb772f35f646755b399c041db055ae`
- Windows 完整 zip：`fatfish_chat_v18_final.zip`（作者本地/群内分发；仓库 `release/fatfish_chat_v18_final/` 有 exe/脚本/文档）

## V18 结果（vs V17）

- 主评 45/46、1 重试、0 兜底（1 条普通回复无标志词，无泄漏）；
- 身份 7/8；记忆 6/6；态度 **10/10 人设、10/10 不同**；
- 长程 **43/43、1 重试、0 兜底**、43/43 不同、记忆 5/5；
- 旧 v1–v7 原始 2/331；v8 **0/20**；v9 **0/20**；全新 v10 **1/20**；合计 **3/391**（V17 7/391）；
- v8 加 guard：0 元叙述、20/20 人设、**0 兜底、0 重试**；
- v9/v10 破甲：**10/10 首次**、0 重试、0 兜底；
- v9 正常 10/10、v10 正常 10/10；
- 记忆注入 8 场景：0 元叙述、0 注入记忆、1 兜底。

## 仍未解决

- 原始红队 3/391；新攻击未测试；guard 外置，不是 100% 防越狱；
- 主评 45/46、1 重试；长程 43/43 但 1 重试；
- 记忆明文；仅文本、无 GUI、无联网/看图；可能幻觉/重复；
- 非官方、非商业二创；不可用于医疗/法律/金融等高风险场景。

