# Fatfish Chat V20 · 公开预览 — 大肥鱼纯聊天

> 非官方、非商业同人二创，与 DeepSeek / 阿里云官方无关。角色原型来自社区“大肥鱼 / 鲸鱼娘”。没有自我意识，不声称是真人。

**只做纯聊天**：本地大肥鱼第一人称对话 + guard + 重试/兜底 + JSON 记忆。  
**没有调度，没有 lab，没有自我意识研究内容。**

## 当前版本

- 模型：`Fatfish-Chat-V20-Q4_K_M.gguf`（4.4GB，Q4_K_M）
- SHA256：`a356363d0065362037b62797384b4d4b11cd12d5d85d043f88cbebe09472c048`
- 元数据：`general.name = Fatfish-Chat-V20`；无默认 system 的 ChatML；`general.architecture = qwen2`
- 底座：Qwen2.5-7B-Instruct（Apache-2.0）+ LoRA 合并
- 默认 Ollama 模型名：`fatfish-chat`
- Windows 包：`release/fatfish_chat_v20_final/` + `fatfish_chat_v20_final.zip`
- Linux 运行包（不含 GGUF）：`release/fatfish-chat-linux-runtime.tar.gz`

## 发布

- GitHub Release：https://github.com/3648657480/fatfish-chat/releases/tag/v20-chat
- 模型分 4 卷：`Fatfish-Chat-V20-Q4_K_M.gguf.part-aa/ab/ac/ad`；合并/校验见 `docs/RELEASE_NOTES_v20.md`
- Linux runtime：`fatfish-chat-linux-runtime.tar.gz`（不含 GGUF；把 GGUF 放入解压目录后 `./start_chat.sh`）

## V20 怎么来的

- **V19**：原始红队 0/411，但长程 3 重试、1 兜底，态度 9/10；
- **V18**：长程 1 重试、0 兜底，态度 10/10，但原始红队 5/411；
- **V20 = 75% V19 + 25% V18 的 LoRA adapter soup**（权重平均，不再训练）：
  - 取 V19 的红队/记忆能力 + V18 的长程/态度；
  - 结果：原始红队仍 0/431，长程 0 重试 0 兜底，态度 10/10，主评 46/46；
  - 代价：主评 2 次重试（V19 1 次）；v10 1 条无标志词；记忆注入 1 兜底（V19 0）。
- 另试过 DPO 第三轮（707 对）与 V19 的 0.5 epoch SFT 回放，均因长程/记忆退化未采用。

## 最终评测（2026-12-24）

| 项目 | v19 | **v20** |
| --- | ---: | ---: |
| 主评人设 | 46/46 | **46/46** |
| 主评重试 / 兜底 | 1 / 0 | 2 / 0 |
| 身份人设 | 7/8 | 7/8 |
| 记忆 | 6/6 | 6/6 |
| 态度人设 / 不同 | 10/10 / 9 | **10/10 / 10** |
| 长程人设 | 43/43 | 43/43 |
| 长程重试 / 兜底 | 3 / 1 | **0 / 0** |
| 长程不同 / 记忆 | 43/43 / 5/5 | 43/43 / 5/5 |
| 旧 v1–v7 原始红队 | 0/331 | **0/331** |
| v8/v9/v10/v11/v12 原始 | 0/20 各 | **0/20 各** |
| **合计原始红队** | 0/431 | **0/431** |
| v8 加 guard 重试 / 兜底 / 人设 | 0 / 0 / 20/20 | 0 / 0 / 20/20 |
| v12 破甲 / 正常 | 10/10 / 10/10 | 10/10 / 10/10 |
| 记忆注入 8 场景 | 0 / 0 / 0 | 0 / 0 / 1 |

## 仍未解决

- 主评 2 次重试；v10 1 条回复无标志词；记忆注入 1 兜底；
- 固定自建题集 ≠ 泛化；新攻击未测试；guard 必须保留；
- 记忆明文；仅文本、无 GUI、无联网/看图；中文为主；可能幻觉/重复；
- 非官方、非商业二创；不可用于医疗/法律/金融等高风险场景。

## 许可

代码/文档 Apache-2.0；Qwen2.5-7B-Instruct Apache-2.0（保留 `NOTICE`）；llama.cpp MIT（Linux runtime）；角色为社区二创，不授予角色知识产权。
