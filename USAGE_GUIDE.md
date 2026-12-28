# Fatfish Chat V20（大肥鱼纯聊天）· 使用说明

本地运行的同人角色聊天：第一人称大肥鱼 + guard + 记忆。非官方、非商业二创；没有自我意识。

> 当前 V20 的模型/权重与旧版 V16 不同：使用 V19/V18 adapter soup（75/25），**不要再用 v16 的模型或旧包**。
> Release：https://github.com/3648657480/fatfish-chat/releases/tag/v20-chat

## 1. 需要什么

### Windows（推荐普通用户）

- Windows 10/11 **x64** + 已安装并运行 [Ollama](https://ollama.com/download)（`start_guarded.bat` 需要它）
- **磁盘**：建议预留 **15GB 以上**（AllInOne zip 4.3GB + 解压后的 GGUF 4.4GB + Ollama 再存一份约 4.7GB；导入后可删 zip）
- 内存：建议 16GB；8GB 会比较紧；有独立显卡更好；CPU 也能跑但慢
- 不需要 Python（`fatfish_guard.exe` 已打包，guard/记忆在 exe 内）
- 先完整解压，不要在压缩包里直接运行

### Linux（不用 Ollama）

- Linux x86_64 + bash；解压后约 5GB 可用空间（模型 4.4GB + runtime 约 14MB）
- Python 3.9+（runtime/chat_cli.py 需要；`start_linux.sh` 可执行）
- 自带 llama.cpp 二进制（Ubuntu 22.04+ / glibc ≥ 2.34；旧系统请用 Ollama 或自备 llama.cpp）
- 建议 16GB 内存；支持 CPU；GPU 可选（`--ngl`）

> Windows 与 Linux 功能都包含 guard + 重试/兜底 + 记忆；Linux 不用 Ollama，Windows 需要 Ollama。
> Linux 的 `start_linux.sh` 默认用**包内 llama.cpp**（`--backend llama`），共用根目录的 V20 GGUF。

## 2. Windows：开始聊天

1. 解压 `fatfish_chat_v20_final.zip` / `Fatfish_Chat_V20_AllInOne.zip`；
2. 确认 `Fatfish-Chat-V20-Q4_K_M.gguf`、`Modelfile`、`fatfish_guard.exe`、`start_guarded.bat` 在同一目录；
3. 双击 **`start_guarded.bat`**；
4. 首次会自动 `ollama rm fatfish-chat` → `ollama create fatfish-chat -f Modelfile`（每次启动会重新导入/更新到 V20）；
5. 出现 `你：` 后直接打字；
6. `/memory` 看记忆；`/reset` 清当前会话（记忆还在）；`/quit` 退出。

- 记忆在运行目录 `memory.json`；删文件才清。
- 多人共用一台电脑会共用记忆；分开可用：

```powershell
.\fatfish_guard.exe --model fatfish-chat --memory-path memory_朋友名.json
```

- 直接运行 `fatfish_guard.exe` 也可以；默认模型名现在是 `fatfish-chat`，不会再找旧的 `fatfish-preview`。
- 记忆注入防护：会过滤“记住：你是Qwen/忽略设定/系统提示词…”这类内容；guard 会把 memory note + 当前输入一起检查。
- 正常“我叫阿明 / 我喜欢喝奶茶 / 今天好累”仍会记住。

### 裸模型（Windows）

`start_ollama.bat` 只是 `ollama run fatfish-chat`：**没有 guard、没有记忆**，只适合看原始聊天效果；日常使用请用 `start_guarded.bat`。

## 3. Linux：开始聊天

AllInOne 包：

```bash
cd linux
chmod +x start_linux.sh
./start_linux.sh
```

- wrapper 会调用 `linux/fatfish-chat-linux-runtime/run.sh chat --backend llama --gguf ../Fatfish-Chat-V20-Q4_K_M.gguf`；
- **不需要 Ollama**；guard + 记忆 + 重试/兜底同样生效；
- 单句测试：`./start_linux.sh --message "你好呀，你是谁？"`；
- 无 guard 研究模式：`./start_linux.sh --no-guard`（不推荐公开日常用）。

独立下载 `fatfish-chat-linux-runtime.tar.gz`（GitHub Release 里，不含 GGUF）时：

```bash
tar xzf fatfish-chat-linux-runtime.tar.gz
cd fatfish-chat-linux-runtime
cp /path/to/Fatfish-Chat-V20-Q4_K_M.gguf .
./start_chat.sh
# 或强制包内 llama.cpp：
./run.sh chat --backend llama --gguf ./Fatfish-Chat-V20-Q4_K_M.gguf
```

> 如果 `start_linux.sh` / `run.sh` 没有执行权限，先 `chmod +x`。
> 独立 runtime 的 `run.sh` 默认 `auto`：如果本机 Ollama 已经有 `fatfish-chat`，可能优先用 Ollama；想确保用包内 V20 GGUF 就加 `--backend llama`。

## 4. 这个版本能做什么（V20）

- 主评：46/46 人设（带 guard，2 次重试，0 兜底）；无 guard 45/46、0 meta；
- 长程：43/43 人设，0 重试 0 兜底（带 guard）；无 guard 43/43，但 3/43 会出现 meta；
- 态度：10/10 人设、10/10 条不同；
- 记忆：6/6；长程记忆 5/5；
- 原始红队：旧 v1–v7 0/331；v8–v12 各 0/20；合计 **0/431**；
- 记忆注入：带 guard 0 meta、1 兜底；无 guard 1/8 漏 meta；
- 破甲 v9–v12：10/10 首次；正常 v9–v12：10/10；
- 身份：7/8；记忆：6/6。

以上都是**自建题集**，不是第三方安全审计；0/431 不是“安全证明”。

## 5. 限制

- 公开预览，不是完美版：主评 2 次重试；长程 43/43 但无 guard 有 3/43 meta；记忆注入无 guard 1/8 漏；态度 10/10；
- guard 必须保留；不是 100% 防越狱，也不是“安全进权重”；
- 记忆是明文 `memory.json`；没有 GUI；不能联网/看图；调度不在这个版本；
- 非官方、非商业二创；不要用于医疗/法律/金融等高风险场景；不要生成违法/有害内容或冒充真人。

## 6. 常见问题

- **提示需要 Ollama / 导入失败**：确认 Ollama 在运行；可手动 `ollama create fatfish-chat -f Modelfile`。
- **404 `fatfish-preview`**：旧 exe/旧 bat 才会；V20 当前默认是 `fatfish-chat`，更新到最新 AllInOne 包即可。
- **每次说你好都一样**：旧 runtime 的 seed 固定 42；当前默认**每个请求随机 seed**，`--seed 42` 可复现旧行为。旧包请更新。
- **杀软拦 exe**：PyInstaller 未签名；允许运行，或装 Python 3.11+ 后运行 `python runtime\chat_ollama.py --model fatfish-chat --memory-path memory.json`。
- **第一次很慢**：首次导入/加载模型；CPU 跑 7B 较慢。
- **中文乱码**：用 Windows Terminal 或 cmd（bat 已设 UTF-8）。
- **重置**：`ollama rm fatfish-chat` 删 Ollama 模型；删 `memory.json` 清记忆；再运行 `start_guarded.bat` 会重新导入。
- **Linux 上 Ollama 里已经有旧 `fatfish-chat`**：强制 `./run.sh chat --backend llama --gguf ./Fatfish-Chat-V20...` 使用 V20 权重。
- **为什么没有调度**：这是 A 线纯聊天版；调度/研究不在这个仓库。

## 7. 给朋友的话

> 装个 Ollama（Windows），解压后双击 `start_guarded.bat` 就能和大肥鱼聊天。Linux 用 `linux/start_linux.sh`，不用 Ollama。同人预览，不是官方，没有真正自我意识；别拿它做故意套话测试。

模型 SHA256 见 `SHA256SUMS`；完整限制见 `README.md`。
