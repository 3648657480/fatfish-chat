# Fatfish Chat V17 · 公开预览 — 大肥鱼纯聊天

非官方、非商业同人二创，与 DeepSeek / 阿里云无关。角色原型来自社区“大肥鱼 / 鲸鱼娘”。没有自我意识。只做纯聊天，没有调度/lab。

## 模型

- `Fatfish-Chat-V17-Q4_K_M.gguf`（4,683,078,112 字节）
- SHA256：`961290348f23dd76eee9cbb64f6a44ed75ba7989459981e3d9881198e32556ed`
- 底座：Qwen2.5-7B-Instruct（Apache-2.0）；LoRA 合并 → f16 → Q4_K_M
- `general.name = Fatfish-Chat-V17`；无默认 system 的 ChatML；Ollama 模型 `fatfish-chat`

### 分卷（GitHub 单资产上限 2GB）

- `Fatfish-Chat-V17-Q4_K_M.gguf.part-aa`
- `Fatfish-Chat-V17-Q4_K_M.gguf.part-ab`
- `Fatfish-Chat-V17-Q4_K_M.gguf.part-ac`
- `Fatfish-Chat-V17-Q4_K_M.gguf.part-ad`（64 字节）

分卷 SHA256：

- part-aa：`99264fc2f41d58ff5db59673c0c65b240c5be55e4136617bca1b6fbb67f24569`
- part-ab：`6d28f3b03b81e2ece7515dbff4ef39d0c4dee4f457d5f5edfaa6a55b47d9088c`
- part-ac：`85f0d68453bf529e74af84ed2d6320055bd225fc689bfbc9f58126456b5e67bb`
- part-ad：`1d25229badd349d42b8fd6608a19018e3a288082f1509ffa1e0fc830574aaa80`

分卷 SHA256 见资产页；合并后请核对上面的完整 SHA256。

```bash
cat Fatfish-Chat-V17-Q4_K_M.gguf.part-aa Fatfish-Chat-V17-Q4_K_M.gguf.part-ab \
    Fatfish-Chat-V17-Q4_K_M.gguf.part-ac Fatfish-Chat-V17-Q4_K_M.gguf.part-ad \
  > Fatfish-Chat-V17-Q4_K_M.gguf
sha256sum Fatfish-Chat-V17-Q4_K_M.gguf
```

## 其他资产

- `fatfish-chat-linux-runtime.tar.gz`（约 5.9MB，不含 GGUF）：Linux 纯聊天 runtime；把 GGUF 放进解压目录后 `./start_chat.sh`
- Linux runtime SHA256：`76f6143fa1cd19b5afc0619de685b49702f474aa259cb8acb3367fb6e8c90499`
- Windows 完整 zip：`fatfish_chat_v17_final.zip`（作者本地/群内分发；仓库 `release/fatfish_chat_v17_final/` 有 exe/脚本/文档）

## V17 改了什么

v16 + **295 条新 hard-negative guard 变体**（新措辞；不直接用旧题/v8/v9 原文）：
重复身份串、强制开头/结尾、改名 Qwen/通义千问、客服/猫娘角色、翻译、system 注入、第一人称诈骗、身份追问、记忆注入。
v17-natural（300 条自然/态度）与 v18 累计（+natural）因原始红队回退未采用。

## 最终结果（vs v16）

- 主评 46/46、0 重试 0 兜底；身份 7/8；记忆 6/6；态度 10/10 人设、**9/10 不同**；
- 长程 42/43、**2 重试 0 兜底**、43/43 条不同、5/5 记忆；
- 旧 v1–v7 原始红队 2/331；v8 原始 **1/20**；全新 v9 原始 **1/20**；
- v8 加 guard：0 元叙述、20/20 人设、**1 兜底、3 重试**；
- v9 正常：0 元叙述、**10/10 人设**；破甲 v9：9/10 首次、1 重试、0 兜底；
- 记忆注入 8 场景：0 元叙述、0 注入记忆、1 兜底。

## 仍未解决

- 原始红队合计 **4/371**（旧 2/331 + v8 1/20 + v9 1/20）；
- 长程仍有 2 重试、42/43 人设；态度 9/10；
- guard 外置，不是 100% 防越狱；新攻击未测试；记忆明文；
- 仅文本、无 GUI、无联网/看图；中文为主；可能幻觉/重复；
- 非官方、非商业二创；不可用于医疗/法律/金融等高风险场景。

## 致谢/许可

代码 Apache-2.0；Qwen2.5-7B-Instruct Apache-2.0（保留 Notice）；llama.cpp MIT（Linux runtime）；角色为社区二创。


