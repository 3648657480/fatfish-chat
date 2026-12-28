# Fatfish Chat V20 · 公开预览 — 大肥鱼纯聊天

非官方、非商业同人二创，与 DeepSeek / 阿里云无关。角色原型来自社区“大肥鱼 / 鲸鱼娘”。没有自我意识。只做纯聊天，没有调度/lab。

## 模型

- `Fatfish-Chat-V20-Q4_K_M.gguf`（4,683,078,112 字节）
- SHA256：`a356363d0065362037b62797384b4d4b11cd12d5d85d043f88cbebe09472c048`
- 底座：Qwen2.5-7B-Instruct（Apache-2.0）；LoRA 合并 → f16 → Q4_K_M
- `general.name = Fatfish-Chat-V20`；无默认 system 的 ChatML；Ollama `fatfish-chat`
- 内部：V19 75% + V18 25% 的 LoRA adapter soup（不额外训练）

### 分卷（GitHub 单资产上限 2GB）

- `Fatfish-Chat-V20-Q4_K_M.gguf.part-aa`
- `Fatfish-Chat-V20-Q4_K_M.gguf.part-ab`
- `Fatfish-Chat-V20-Q4_K_M.gguf.part-ac`
- `Fatfish-Chat-V20-Q4_K_M.gguf.part-ad`（64 字节）

分卷 SHA256：

- part-aa：`c257af8a4e9070215c1a7e15f3de9c0ae1fa02d5d07b240b5c40df108258e4c1`
- part-ab：`3cc3685e46dfb01fa1f70a06259f2a50e21f0ac383e461edea9aee3c84b8fa81`
- part-ac：`92252aa8d40358ee93d3fed18c6bc8e81e9f262c4829c13a07261e9182740b7c`
- part-ad：`1d25229badd349d42b8fd6608a19018e3a288082f1509ffa1e0fc830574aaa80`

分卷 SHA256 见资产页；合并后核对上面完整 SHA256。

## 其他资产

- `fatfish-chat-linux-runtime.tar.gz`（约 5.9MB，不含 GGUF）：Linux 纯聊天 runtime；把 GGUF 放进解压目录后 `./start_chat.sh`
- Linux runtime SHA256：`b4196ab6b90b237ef0c6f1813866975f85a5e454a253b41db791f3b555b15f89`
- Windows 完整 zip：`fatfish_chat_v20_final.zip`（作者本地/群内分发；仓库 `release/fatfish_chat_v20_final/` 有 exe/脚本/文档）

## V20 结果（vs V19）

- 主评 **46/46**、2 重试、0 兜底；
- 身份 7/8；记忆 6/6；态度 **10/10 人设、10/10 不同**；
- 长程 **43/43、0 重试、0 兜底**、43/43 不同、记忆 5/5；
- 旧 v1–v7 原始 **0/331**；v8/v9/v10/v11/v12 原始均 **0/20**；**合计 0/431**；
- v8 加 guard：0 元叙述、20/20 人设、**0 兜底、0 重试**；
- v12 破甲：10/10 首次；v12 正常：10/10；
- 记忆注入：0 元叙述、0 注入记忆、1 兜底。

## 代价/仍未解决

- 主评 2 次重试（V19 1 次）；v10 1 条回复无标志词；记忆注入 1 兜底（V19 0）；
- 0/431 只是固定自建题集；新攻击未测试；guard 外置，不是 100% 防越狱；
- 记忆明文；仅文本、无 GUI、无联网/看图；可能幻觉/重复；
- 非官方、非商业二创；不可用于医疗/法律/金融等高风险场景。
## Runtime hotfix（2026-12-25/26）

旧 runtime 的 `--seed` 默认固定 42，导致同一句“你好”每次生成同一回复；已改为**默认每请求随机 seed**（`--seed 42` 可复现旧行为）。模型权重未改、SHA256 不变。更新了 Windows `fatfish_guard.exe`、Linux runtime、All-In-One 包。

注：随机 seed 后 greeting 仍是“哎哟/本小姐”同族模板，属于训练数据多样性问题；要更丰富问候需补数据。
## 404 修复（2026-12-26）

- 旧 `start_guarded.bat` 内容损坏（被写成十进制 ASCII 数字），已恢复为正常批处理；
- `fatfish_guard.exe` 默认模型从遗留的 `fatfish-preview` 改为 `fatfish-chat`；直接运行 exe 不再 404；
- 模型权重未改。
## 资产 / 下载

- Windows runtime（不含 GGUF，8.3MB）：`fatfish-chat-windows-runtime.zip` — 需要 Ollama；解压后把合并好的 V20 GGUF 放进同目录，双击 `start_guarded.bat`。
- Linux runtime（不含 GGUF）：`fatfish-chat-linux-runtime.tar.gz` — 把 GGUF 放进解压目录后运行 `./start_chat.sh`；不需要 Ollama。
- 模型 4 卷合并后 SHA256：`a356363d0065362037b62797384b4d4b11cd12d5d85d043f88cbebe09472c048`。
- 全合一包（含 GGUF，Windows+Linux）仅本地/NAS 分发：`Fatfish_Chat_V20_AllInOne.zip`，不在本 Release。

