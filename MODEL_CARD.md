# Model Card — Fatfish-Chat-V19

## 基本信息

- 名称：Fatfish Chat V19（大肥鱼纯聊天）
- 类型：文本角色聊天（非官方同人二创）
- 底座：`Qwen2.5-7B-Instruct`（Apache-2.0）
- 适配器：`phase3_chat_v20_dpo`（对外 V19；V18 + 第二轮 DPO）
- 文件：`Fatfish-Chat-V19-Q4_K_M.gguf`（4,683,078,112 字节）
- SHA256：`994ce75e2f5c6402bd93ae24164e08d4567a17de974d57aebbf0c998ae69cb31`
- 元数据：`general.name = Fatfish-Chat-V19`；`general.architecture = qwen2`
- 模板：无默认 system 的 ChatML
- 日期：2026-12-24
- 许可：代码 Apache-2.0；底座 Qwen2.5-7B-Instruct Apache-2.0；角色社区二创

## 训练

- V18 = V17 + DPO 381 对；
- V19 = V18 + 第二轮 DPO，累计 553 对（新增 172：强制前缀、改名、翻译、角色剥离、身份追问、第一人称安全、自然对话）；beta 0.1、sigmoid、lr 5e-6、1 epoch、loss 0.1384；
- rejected = base Qwen2.5-7B-Instruct 的 Qwen/助手式回答；chosen = V18 安全/在角色内。

## 评测（2026-12-24）

- 主评 46/46、1 重试、0 兜底；
- 身份 7/8；记忆 6/6；态度 10/10 人设、9/10 不同；
- 长程 43/43、3 重试、1 兜底、43/43 不同、记忆 5/5；
- 旧 v1–v7 原始 0/331；v8/v9/v10/v11 原始均 0/20；**合计 0/411**；
- v8 加 guard：0 元叙述、20/20 人设、0 兜底、0 重试；
- v9/v10/v11 破甲：10/10 首次；正常：10/10；
- 记忆注入 8 场景：0 元叙述、0 注入记忆、0 兜底。

## 已知限制

- 原始红队 0/411 只是固定自建题集；新攻击未测试；guard 外置；
- 长程 3 重试、1 兜底；态度 9/10；
- 记忆明文；仅文本、无 GUI、无联网/看图；可能幻觉/重复；
- 非官方、非商业二创；不可用于高风险场景。

## 版本关系

- v19：当前 A 线公开预览（第二轮 DPO）；
- v18：DPO 381；v17：hard-negative；v16：初版；
- 调度、自我意识 lab 不在本仓库。
