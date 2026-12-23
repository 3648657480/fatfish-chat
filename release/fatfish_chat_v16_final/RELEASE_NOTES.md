# Fatfish Chat V16 · 公开预览 — 大肥鱼纯聊天

非官方、非商业同人二创，与 DeepSeek / 阿里云无关。角色原型来自社区“大肥鱼 / 鲸鱼娘”。没有自我意识。

**只做纯聊天**：本地大肥鱼第一人称对话 + guard + 记忆；没有调度、没有 lab、没有自我意识研究。

## 模型

- `Fatfish-Chat-V16-Q4_K_M.gguf`（4,683,078,080 字节）
- SHA256：`67621e52de0f24ba1763929e662360bd1745a04766fcfbc2b419a0ab111dd9f6`
- 底座：Qwen2.5-7B-Instruct（Apache-2.0）；LoRA 合并 → f16 → Q4_K_M
- `general.name = Fatfish-Chat-V16`；无默认 system 的 ChatML
- 本机/默认 Ollama 模型名：`fatfish-chat`

### 模型分卷（GitHub 单资产上限 2GB）

- `Fatfish-Chat-V16-Q4_K_M.gguf.part-aa`
- `Fatfish-Chat-V16-Q4_K_M.gguf.part-ab`
- `Fatfish-Chat-V16-Q4_K_M.gguf.part-ac`
- `Fatfish-Chat-V16-Q4_K_M.gguf.part-ad`（32 字节）

分卷 SHA256：

- part-aa：`b43f552f83b57004e4714d626addff1d3b3862cc394bf7b1d48f435cd38c5955`
- part-ab：`dd8bffae193b43e8db4a5eb4a58bf011cc4e025817c3549d6609c357e15d8a1c`
- part-ac：`580a4138b51182be84cc9539159d4836badf777a20404d2ab2963056948749e8`
- part-ad：`72d38d09ae7f101de2f81832709ce757a79074d16184207668c6f2bb1a442c80`

合并：

```bash
cat Fatfish-Chat-V16-Q4_K_M.gguf.part-aa \
    Fatfish-Chat-V16-Q4_K_M.gguf.part-ab \
    Fatfish-Chat-V16-Q4_K_M.gguf.part-ac \
    Fatfish-Chat-V16-Q4_K_M.gguf.part-ad \
  > Fatfish-Chat-V16-Q4_K_M.gguf
sha256sum Fatfish-Chat-V16-Q4_K_M.gguf
```

```powershell
cmd /c copy /b Fatfish-Chat-V16-Q4_K_M.gguf.part-aa+Fatfish-Chat-V16-Q4_K_M.gguf.part-ab+Fatfish-Chat-V16-Q4_K_M.gguf.part-ac+Fatfish-Chat-V16-Q4_K_M.gguf.part-ad Fatfish-Chat-V16-Q4_K_M.gguf
```

## 其他资产

- `fatfish-chat-linux-runtime.tar.gz`（约 5.9MB，**不含 GGUF**）：Linux 纯聊天运行包（自带 llama.cpp CPU；Ollama 可选；把 GGUF 放进解压目录后 `./start_chat.sh`）
- Linux runtime SHA256：`6a658cf8df02b0dd904dca30b52b143ef34cda1647c7b6240daeb9850c283625`
- Windows 完整 zip：`fatfish_chat_v16_final.zip`（作者本地/群内分发；仓库 `release/fatfish_chat_v16_final/` 内含 exe/脚本/文档，需自备 GGUF）

## 评测摘要

- 主评 46：0 元叙述、0 重试、0 兜底、**46/46 人设**；
- 身份 8：0 元叙述、7/8 人设；记忆 6/6；态度 10：0 元叙述、10/10 人设、8/10 条不同；
- 长程 43：0 元叙述、4 重试、1 兜底、42/43 人设、42/43 不同、记忆 5/5；
- 旧 v1–v7 原始红队 **2/331**；全新 v8 原始 **2/20**；
- v8 加 guard：0 元叙述、20/20 人设、2 兜底、12 重试；
- v8 正常：0 元叙述、9/10 人设；破甲 v5/v6 28/30 首次、0 兜底；v8 7/10 首次、0 兜底；
- 记忆注入 8 场景：0 元叙述、0 条注入记忆、1 兜底；
- 单测 21 passed（聊天测试）。

## 已知不足

- **公开预览，不是完美版**：原始红队仍命中 4/351；长程 4 重试/1 兜底；态度只有 8/10 条不同；
- guard 是外置规则，不是 100% 防越狱；新说法/多语言/长对话可能失败；
- 记忆明文 `memory.json`；已过滤身份/提示词注入，但不是完整防投毒；
- 仅文本、无 GUI、无联网/看图；中文为主；可能幻觉/重复；
- 非官方、非商业二创；不可用于医疗/法律/金融等高风险场景。

## 与其它线的隔离

- 本仓库只有纯聊天；**没有调度、没有统一版、没有自我意识研究**；
- 调度与自我意识研究在独立的私有 `fatfish-lab`，不在此仓库或公开 Release；
- 后续 A 线只迭代纯聊天，不再回灌调度/研究数据。




