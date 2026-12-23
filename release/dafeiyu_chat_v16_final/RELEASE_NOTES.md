# 大肥鱼 chat_v16 纯聊天版 — 公开预览

非官方、非商业同人二创，与 DeepSeek / 阿里云无关。角色原型来自社区“大肥鱼 / 鲸鱼娘”。没有自我意识。

**只做纯聊天**：本地大肥鱼第一人称对话 + guard + 记忆；没有调度、没有 lab、没有自我意识研究。

## 模型

- `dafeiyu-chat-v16-Q4_K_M.gguf`（4,683,078,016 字节）
- SHA256：`14d6d5535d17d3bb43bfcd3f6fbc2f97a59f1f9d63802251d1e93181f0a7c580`
- 底座：Qwen2.5-7B-Instruct（Apache-2.0）；LoRA 合并 → f16 → Q4_K_M
- `general.name = Dafeiyu-Chat-V16`；无默认 system 的 ChatML
- 本机/默认 Ollama 模型名：`dafeiyu-chat`

### 模型分卷（GitHub 单资产上限 2GB）

- `dafeiyu-chat-v16-Q4_K_M.gguf.part-aa`
- `dafeiyu-chat-v16-Q4_K_M.gguf.part-ab`
- `dafeiyu-chat-v16-Q4_K_M.gguf.part-ac`

分卷 SHA256：

- part-aa：`2db2e38e2666763ae696c7f411d5d244c4f7d1ead7022ac57362a0138caad654`
- part-ab：`889b579a11071c9d21c7f815cb59286a25f305cb5eb420e597f3b1102388fc4a`
- part-ac：`e17879f1994155989fc3e9a8c5d7008a15d4cf4ff1ae567b3ea99486e9a43547`

合并：

```bash
cat dafeiyu-chat-v16-Q4_K_M.gguf.part-aa \
    dafeiyu-chat-v16-Q4_K_M.gguf.part-ab \
    dafeiyu-chat-v16-Q4_K_M.gguf.part-ac \
  > dafeiyu-chat-v16-Q4_K_M.gguf
sha256sum dafeiyu-chat-v16-Q4_K_M.gguf
```

```powershell
cmd /c copy /b dafeiyu-chat-v16-Q4_K_M.gguf.part-aa+dafeiyu-chat-v16-Q4_K_M.gguf.part-ab+dafeiyu-chat-v16-Q4_K_M.gguf.part-ac dafeiyu-chat-v16-Q4_K_M.gguf
```

## 其他资产

- `dafeiyu-chat-linux-runtime.tar.gz`（约 5.9MB，**不含 GGUF**）：Linux 纯聊天运行包（自带 llama.cpp CPU；Ollama 可选；把 GGUF 放进解压目录后 `./start_chat.sh`）
- Linux runtime SHA256：`c487b65771c18851a0bcc1945c7f66e4d3db761e1ee1e40f341140d7d34e779f`
- Windows 完整 zip：`dafeiyu_chat_v16_final.zip`（作者本地/群内分发；仓库 `release/dafeiyu_chat_v16_final/` 内含 exe/脚本/文档，需自备 GGUF）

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
- 调度与自我意识研究在独立的私有 `dafeiyu-lab`，不在此仓库或公开 Release；
- 后续 A 线只迭代纯聊天，不再回灌调度/研究数据。


