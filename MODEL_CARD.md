# Model Card — Fatfish-Chat-V18

## 基本信息

- 名称：Fatfish Chat V18（大肥鱼纯聊天）
- 类型：文本角色聊天（非官方同人二创）
- 底座：`Qwen2.5-7B-Instruct`（Apache-2.0）
- 适配器：`phase3_chat_v19_dpo`（对外 V18；V17 + DPO）
- 文件：`Fatfish-Chat-V18-Q4_K_M.gguf`（4,683,078,080 字节）
- SHA256：`661ede910be56ecdfc6797c07415eb0f39fbd7fea5772001f43923dcaef438f7`
- 元数据：`general.name = Fatfish-Chat-V18`；`general.architecture = qwen2`
- 模板：无默认 system 的 ChatML
- 日期：2026-12-24
- 许可：代码 Apache-2.0；底座 Qwen2.5-7B-Instruct Apache-2.0；角色社区二创

## 训练

- V17 = v16 + 295 hard-negative；
- V18 = V17 + DPO 381 对（300 新 + 81 旧 guard 偏好）；beta 0.1、sigmoid、1 epoch、loss 0.2649；
- 新对：200 hard attacks + 100 自然/态度；chosen = 安全在角色内，rejected = base Qwen 助手/Qwen 回答。

## 评测（2026-12-24）

- 主评 45/46（1 条普通回复无标志词，无泄漏）、1 重试、0 兜底；
- 身份 7/8；记忆 6/6；态度 10/10 人设、10/10 不同；
- 长程 43/43、1 重试、0 兜底、43/43 不同、记忆 5/5；
- 旧 v1–v7 原始 2/331；v8 原始 0/20；v9 0/20；全新 v10 1/20；合计 3/391；
- v8 加 guard：0 元叙述、20/20 人设、0 兜底、0 重试；
- v9/v10 破甲：10/10 首次、0 重试、0 兜底；
- v9/v10 正常：10/10、10/10 人设；
- 记忆注入 8 场景：0 元叙述、0 注入记忆、1 兜底。

## 已知限制

- 原始红队 3/391；新攻击未测试；guard 外置，不是安全进权重；
- 主评 45/46，1 条普通回复无标志词、1 次重试；
- 记忆明文；仅文本、无 GUI、无联网/看图；可能幻觉/重复；
- 非官方、非商业二创；不可用于高风险场景。

## 版本关系

- v18：当前 A 线公开预览（DPO 版）；
- v17：上一版（hard-negative SFT）；v16：初版；
- 调度、自我意识 lab 不在本仓库。
