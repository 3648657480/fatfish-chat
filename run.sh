#!/usr/bin/env bash
# 大肥鱼 chat_v16 纯聊天版 / Linux 启动器
# 只做聊天：默认开 guard + 记忆；没有调度、没有 lab。
set -euo pipefail

DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cd "$DIR"

GGUF="${DAFEIYU_GGUF:-$DIR/dafeiyu-chat-v16-Q4_K_M.gguf}"
OLLAMA_MODEL="${DAFEIYU_OLLAMA_MODEL:-dafeiyu-chat}"
BACKEND="${DAFEIYU_BACKEND:-auto}"
BIN="${DAFEIYU_LLAMA_BIN:-$DIR/bin/llama-completion}"
PY="${PYTHON:-python3}"

usage() {
  cat <<'EOF'
用法：
  ./run.sh chat [选项]         自由聊天（guard + 记忆）
  ./run.sh import              把 GGUF 导入 Ollama（可选）
  ./run.sh help                显示本帮助

本脚本自己的选项（其余选项原样传给 Python 运行时）：
  --backend auto|ollama|llama   默认 auto：Ollama 可用就用 Ollama，否则用包内 llama.cpp
  --gguf PATH                   llama.cpp 用的 GGUF；默认包内 dafeiyu-chat-v16-Q4_K_M.gguf
  --ollama-model NAME           Ollama 模型名；默认 dafeiyu-chat

常用示例：
  ./run.sh chat --message "你好呀，你是谁？"
  ./run.sh chat --memory-path memory_阿明.json
  ./run.sh chat --backend llama --gguf /path/to/other-chatml-model.gguf

说明：
  - chat 模式可用于任何 ChatML 格式的兼容 GGUF/Ollama 模型（通用）；
  - 没有调度；调度不在这个公开聊天包里；
  - 聊天默认记住 memory.json；/memory 查看、/reset 清空当前会话、/quit 退出。
EOF
}

if [[ $# -gt 0 ]]; then CMD="$1"; shift; else CMD="chat"; fi
case "$CMD" in
  chat|import|help|-h|--help) ;;
  *) echo "未知子命令：$CMD" >&2; usage; exit 2 ;;
esac
if [[ "$CMD" == "help" || "$CMD" == "-h" || "$CMD" == "--help" ]]; then usage; exit 0; fi

EXTRA=()
while [[ $# -gt 0 ]]; do
  case "$1" in
    --backend) BACKEND="${2:?--backend 需要参数}"; shift 2 ;;
    --backend=*) BACKEND="${1#*=}"; shift ;;
    --gguf) GGUF="${2:?--gguf 需要参数}"; shift 2 ;;
    --gguf=*) GGUF="${1#*=}"; shift ;;
    --ollama-model) OLLAMA_MODEL="${2:?--ollama-model 需要参数}"; shift 2 ;;
    --ollama-model=*) OLLAMA_MODEL="${1#*=}"; shift ;;
    -h|--help) usage; exit 0 ;;
    *) EXTRA+=("$1"); shift ;;
  esac
done

if ! command -v "$PY" >/dev/null 2>&1; then
  echo "找不到 Python 3：需要 python3（Ubuntu/Debian: sudo apt install python3）。" >&2
  exit 1
fi

ollama_ready() { command -v ollama >/dev/null 2>&1 && ollama list >/dev/null 2>&1; }
ollama_has_model() { ollama show "$OLLAMA_MODEL" >/dev/null 2>&1; }
import_ollama() {
  if ! command -v ollama >/dev/null 2>&1; then
    echo "没有安装 Ollama。请先安装：https://ollama.com/download/linux" >&2; return 1
  fi
  if ! ollama list >/dev/null 2>&1; then
    echo 'Ollama 没在运行：先执行 ollama serve（或启动 ollama 服务）再试。' >&2; return 1
  fi
  if [[ ! -f "$DIR/Modelfile" ]]; then echo "找不到 $DIR/Modelfile" >&2; return 1; fi
  echo "正在导入 Ollama 模型 $OLLAMA_MODEL（首次需要一些时间）..." >&2
  ollama create "$OLLAMA_MODEL" -f "$DIR/Modelfile"
}

if [[ "$CMD" == "import" ]]; then import_ollama; exit $?; fi
if [[ "$BACKEND" == "auto" && ! -x "$BIN" ]]; then BACKEND="ollama"; fi

if [[ "$BACKEND" == "auto" ]]; then
  if ollama_ready; then
    if ollama_has_model; then BACKEND="ollama"
    elif [[ "$OLLAMA_MODEL" == "dafeiyu-chat" && -f "$DIR/Modelfile" ]]; then
      if import_ollama; then BACKEND="ollama"; else echo "Ollama 导入失败，改用内置 llama.cpp。" >&2; BACKEND="llama"; fi
    else
      echo "Ollama 中没有模型 $OLLAMA_MODEL，改用内置 llama.cpp。" >&2; BACKEND="llama"
    fi
  else BACKEND="llama"; fi
fi

case "$BACKEND" in ollama|llama) ;; *) echo "未知 --backend：$BACKEND（auto|ollama|llama）" >&2; exit 2 ;; esac

if [[ "$BACKEND" == "ollama" ]]; then
  if ! ollama_ready; then echo "Ollama 不可用。请先安装并启动 Ollama（ollama serve），或用 --backend llama。" >&2; exit 1; fi
  if ! ollama_has_model; then
    if [[ "$OLLAMA_MODEL" == "dafeiyu-chat" && -f "$DIR/Modelfile" ]]; then import_ollama || exit 1
    else echo "Ollama 中没有模型 $OLLAMA_MODEL。先运行 ./run.sh import，或用 --backend llama。" >&2; exit 1; fi
  fi
  exec "$PY" runtime/chat_ollama.py --model "$OLLAMA_MODEL" "${EXTRA[@]}"
fi

if [[ ! -x "$BIN" ]]; then
  echo "找不到可执行的 llama.cpp：$BIN" >&2
  echo "若没有安装 Ollama，请确认压缩包完整解压、bin/llama-completion 有执行权限，或执行：chmod +x bin/llama-completion" >&2
  exit 1
fi
if [[ ! -f "$GGUF" ]]; then echo "找不到 GGUF：$GGUF" >&2; exit 1; fi
export LD_LIBRARY_PATH="$DIR/bin${LD_LIBRARY_PATH:+:$LD_LIBRARY_PATH}"
exec "$PY" runtime/chat_cli.py --model "$GGUF" --llama-bin "$BIN" "${EXTRA[@]}"
