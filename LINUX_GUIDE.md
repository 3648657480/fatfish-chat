# Fatfish Chat V20 · Linux 运行包（不含 GGUF）

这是 V20 的 Linux runtime，**不含模型权重**。需要把 `Fatfish-Chat-V20-Q4_K_M.gguf`（4.4GB）放到运行目录，或用 `--gguf` 指定路径。

## 哪种包？

- **AllInOne 包**：`linux/start_linux.sh` 已经包好 `--gguf ../Fatfish-Chat-V20-Q4_K_M.gguf`，直接用它；
- **单独下载的 runtime**：`fatfish-chat-linux-runtime.tar.gz`，解压后需自己放 GGUF 或 `--gguf`。

## 快速开始

### AllInOne

```bash
cd linux
chmod +x start_linux.sh
./start_linux.sh
```

### 单独 runtime

```bash
tar xzf fatfish-chat-linux-runtime.tar.gz
cd fatfish-chat-linux-runtime
cp /path/to/Fatfish-Chat-V20-Q4_K_M.gguf .
chmod +x run.sh start_chat.sh
./start_chat.sh
```

或强制用包内 llama.cpp（推荐，确保读取 V20 GGUF）：

```bash
./run.sh chat --backend llama --gguf ./Fatfish-Chat-V20-Q4_K_M.gguf
```

单句测试：

```bash
./run.sh chat --backend llama --gguf ./Fatfish-Chat-V20-Q4_K_M.gguf --message "你好呀，你是谁？"
```

## 要求

- Linux **x86_64**、bash、Python 3.9+；
- 内存建议 16GB；CPU 也可跑；GPU 通过 `--ngl` 控制（默认 99，过高可改 0）；
- 包内 llama.cpp 二进制针对 Ubuntu 22.04+ / glibc ≥ 2.34 编译；旧系统可装 Ollama 或用 `--backend ollama`（需自行导入 V20 模型）；
- 不需要 Ollama（用 `--backend llama` 或 AllInOne wrapper 时）。

## 功能与 Windows 的差异

| 项目 | Windows | Linux |
|---|---|---|
| 推理后端 | Ollama（必须先装 Ollama） | 包内 llama.cpp（不需要 Ollama） |
| 启动 | `start_guarded.bat` | `linux/start_linux.sh` |
| guard + 重试/兜底 | 有（fatfish_guard.exe） | 有（chat_cli.py） |
| 记忆 | 有（memory.json） | 有（memory.json） |
| 裸模型模式 | `start_ollama.bat` | `--no-guard` |
| 首次启动 | 导入 Ollama，较慢 | 直接加载 GGUF，较慢 |

> 单独 runtime 的 `run.sh` 默认 `auto`：如果本机 Ollama 已有 `fatfish-chat`，可能优先用 Ollama。要确保用 V20 GGUF，请加 `--backend llama`；AllInOne 的 `start_linux.sh` 已固定 `--backend llama`。

## 注意

- `run.sh chat --backend llama --gguf /path/to/other-chatml-model.gguf` 可换其他 ChatML GGUF；
- 记忆存 `memory.json`（或 `--memory-path`）；删文件才清；`/memory`、`/reset`、`/quit`；
- seed 默认**每个请求随机**；`--seed 42` 可复现旧行为；
- 只有纯聊天，没有调度/lab；
- 模型 SHA256：`a356363d0065362037b62797384b4d4b11cd12d5d85d043f88cbebe09472c048`；
- 限制/评测见 `README.md`、`docs/CHAT_V20_REPORT.md`；非官方、非商业二创。
