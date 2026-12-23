# 大肥鱼 v16 纯聊天 · Linux 运行包（不含 GGUF）

这是 Linux 运行补丁，**不含模型权重**。把 `fatfish-chat-v16-Q4_K_M.gguf` 复制到解压目录即可。

```bash
tar xzf fatfish-chat-linux-runtime.tar.gz
cd fatfish-chat-linux-runtime
cp /旧目录/fatfish-chat-v16-Q4_K_M.gguf .
./start_chat.sh
```

- 默认 `auto`：Ollama 已安装且运行中 → 优先 Ollama（自动导入 `fatfish-chat`）；否则用包内 **llama.cpp（CPU）**，不需要 Ollama；
- 手动：`./run.sh chat --backend llama` 或 `--backend ollama`；
- 要求：Linux x86_64、Python 3.9+、bash；包内 llama.cpp 按 Ubuntu 22.04+（glibc ≥ 2.34）编译；旧系统/缺 OpenSSL 3 请装 Ollama 后用 `--backend ollama`；
- 通用：`chat` 支持任意 ChatML GGUF/Ollama 模型：

```bash
./run.sh chat --backend llama --gguf /path/to/other-chatml-model.gguf
./run.sh chat --backend ollama --ollama-model other-model
```

- 这个包**只有聊天**，没有调度/lab；
- 记忆存 `memory.json`（或 `--memory-path`）；删文件才清；`/memory`、`/reset`、`/quit`；
- 模型 SHA256 见 `SHA256SUMS`；llama.cpp 许可见 `licenses/`。
