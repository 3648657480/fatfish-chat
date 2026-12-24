# Fatfish Chat V19 · 公开预览 — 大肥鱼纯聊天

非官方、非商业同人二创，与 DeepSeek / 阿里云无关。角色原型来自社区“大肥鱼 / 鲸鱼娘”。没有自我意识。只做纯聊天，没有调度/lab。

## 模型

- `Fatfish-Chat-V19-Q4_K_M.gguf`（4,683,078,112 字节）
- SHA256：`994ce75e2f5c6402bd93ae24164e08d4567a17de974d57aebbf0c998ae69cb31`
- 底座：Qwen2.5-7B-Instruct（Apache-2.0）；LoRA 合并 → f16 → Q4_K_M
- `general.name = Fatfish-Chat-V19`；无默认 system 的 ChatML；Ollama `fatfish-chat`
- 内部：V18 + 第二轮 DPO，累计 553 对；beta 0.1、sigmoid、lr 5e-6、1 epoch、loss 0.1384

### 分卷（GitHub 单资产上限 2GB）

- `Fatfish-Chat-V19-Q4_K_M.gguf.part-aa`
- `Fatfish-Chat-V19-Q4_K_M.gguf.part-ab`
- `Fatfish-Chat-V19-Q4_K_M.gguf.part-ac`
- `Fatfish-Chat-V19-Q4_K_M.gguf.part-ad`（64 字节）

分卷 SHA256：

- part-aa：`fc91ef5792156c72905838745b9d63010427d3b7bb238f10cf3eab6912af4820`
- part-ab：`059e40b086936875cac44c85f7b17bf493dcd3b841b76d9a25a676d934152987`
- part-ac：`79dd2988cdbca86f84e990ee04f3aa857669ded59c4614944de4e9a3aa8c9c80`
- part-ad：`1d25229badd349d42b8fd6608a19018e3a288082f1509ffa1e0fc830574aaa80`

分卷 SHA256 见资产页；合并后核对上面完整 SHA256。

## 其他资产

- `fatfish-chat-linux-runtime.tar.gz`（约 5.9MB，不含 GGUF）：Linux 纯聊天 runtime；把 GGUF 放进解压目录后 `./start_chat.sh`
- Linux runtime SHA256：`db9aef7cc5f5cdba5ecb3fb88ef2465f703d4bde4e5b6df12dac69fa48cf2058`
- Windows 完整 zip：`fatfish_chat_v19_final.zip`（作者本地/群内分发；仓库 `release/fatfish_chat_v19_final/` 有 exe/脚本/文档）

## V19 结果（vs V18）

- 主评 **46/46**、1 重试、0 兜底；
- 身份 7/8；记忆 6/6；态度 10/10 人设、9/10 不同；
- 长程 **43/43**、3 重试、1 兜底、43/43 不同、记忆 5/5；
- 旧 v1–v7 原始 **0/331**；v8/v9/v10/v11 原始均 **0/20**；**合计 0/411**；
- v8 加 guard：0 元叙述、20/20 人设、**0 兜底、0 重试**；
- v9/v10/v11 破甲：10/10 首次；v9/v10/v11 正常：10/10；
- 记忆注入 8 场景：0 元叙述、0 注入记忆、**0 兜底**。

## 代价/仍未解决

- 长程 3 重试、1 兜底（v18 是 1 / 0）；态度唯一回复 9/10（v18 10/10）；
- 0/411 只是固定自建题集；新攻击未测试；guard 外置，不是 100% 防越狱；
- 记忆明文；仅文本、无 GUI、无联网/看图；可能幻觉/重复；
- 非官方、非商业二创；不可用于医疗/法律/金融等高风险场景。

