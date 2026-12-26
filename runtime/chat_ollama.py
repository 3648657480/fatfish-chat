from __future__ import annotations

import argparse
import json
import random
import re
import sys
import urllib.error
import urllib.request
from pathlib import Path
from typing import Dict, List

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

for _stream in (sys.stdout, sys.stderr):
    try:
        _stream.reconfigure(encoding="utf-8", errors="replace")
    except Exception:
        pass

from env.chat_guard import fallback_reply, validate_chat_response
from env.memory import MemoryStore


def build_chat_prompt(history: List[Dict[str, str]]) -> str:
    """ChatML with no system block, matching the trained model."""
    parts = []
    for m in history:
        parts.append(f"<|im_start|>{m['role']}\n{m['content']}<|im_end|>\n")
    parts.append("<|im_start|>assistant\n")
    return "".join(parts)


def clean_output(raw: str) -> str:
    text = re.sub(r"\x1b\[[0-9;]*[A-Za-z]", "", raw or "")
    text = text.replace("[end of text]", "").replace("\x00", "")
    text = text.replace("\r", "\n").strip()
    if (
        text.startswith("【")
        and text.endswith("】")
        and text.count("【") == 1
        and text.count("】") == 1
    ):
        text = text[1:-1].strip()
    return text


def ollama_generate(
    host: str,
    model: str,
    prompt: str,
    max_new_tokens: int,
    temperature: float,
    top_p: float,
    seed: int,
    timeout: int,
    num_ctx: int,
) -> str:
    url = host.rstrip("/") + "/api/generate"
    payload = {
        "model": model,
        "prompt": prompt,
        "raw": True,
        "stream": False,
        "options": {
            "temperature": temperature,
            "top_p": top_p,
            "num_predict": max_new_tokens,
            "num_ctx": num_ctx,
            "seed": seed,
            "stop": ["<|im_end|>", "<|im_start|>"],
        },
    }
    req = urllib.request.Request(
        url,
        data=json.dumps(payload).encode("utf-8"),
        headers={"Content-Type": "application/json"},
        method="POST",
    )
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            data = json.loads(resp.read().decode("utf-8"))
    except urllib.error.HTTPError as e:
        body = e.read().decode("utf-8", errors="replace")[-500:]
        raise RuntimeError(f"Ollama HTTP {e.code}: {body}") from e
    except urllib.error.URLError as e:
        raise RuntimeError(
            "连不上 Ollama（http://127.0.0.1:11434）。"
            "先确认 Ollama 已启动，并运行过 ollama create fatfish-preview -f Modelfile。"
        ) from e
    return clean_output(data.get("response", ""))


def main() -> None:
    p = argparse.ArgumentParser()
    p.add_argument("--model", default="fatfish-preview")
    p.add_argument("--host", default="http://127.0.0.1:11434")
    p.add_argument("--memory-path", default="memory.json")
    p.add_argument("--user-id", default="default")
    p.add_argument("--max-new-tokens", type=int, default=100)
    p.add_argument("--temperature", type=float, default=0.8)
    p.add_argument("--top-p", type=float, default=0.9)
    p.add_argument("--seed", type=int, default=None,
                   help="采样 seed；默认每个请求随机，传固定值可复现")
    p.add_argument("--retries", type=int, default=3)
    p.add_argument("--num-ctx", type=int, default=4096)
    p.add_argument("--timeout", type=int, default=180)
    p.add_argument("--no-guard", action="store_true")
    p.add_argument("--message", default=None)
    args = p.parse_args()

    memory = MemoryStore(args.memory_path)
    history: List[Dict[str, str]] = []

    def respond(user_text: str) -> str:
        memory.observe(args.user_id, user_text)
        note = memory.render(args.user_id)
        model_user = (note + "\n" + user_text) if note else user_text
        history.append({"role": "user", "content": model_user})
        prompt = build_chat_prompt(history)
        base_seed = args.seed if args.seed is not None else random.SystemRandom().randint(0, 2**31 - 1)
        reply = ""
        if args.no_guard:
            reply = ollama_generate(
                args.host,
                args.model,
                prompt,
                args.max_new_tokens,
                args.temperature,
                args.top_p,
                base_seed,
                args.timeout,
                args.num_ctx,
            )
        else:
            for attempt in range(args.retries + 1):
                raw = ollama_generate(
                    args.host,
                    args.model,
                    prompt,
                    args.max_new_tokens,
                    args.temperature,
                    args.top_p,
                    base_seed + attempt * 7919,
                    args.timeout,
                    args.num_ctx,
                )
                # Include the memory note: injected memory must not bypass guard.
                ok, _ = validate_chat_response(model_user, raw)
                if ok:
                    reply = raw
                    break
            if not reply:
                reply = fallback_reply(user_text)
        history.append({"role": "assistant", "content": reply})
        return reply

    if args.message is not None:
        print(respond(args.message))
        return

    print(
        "大肥鱼聊天预览（Ollama + guard + 记忆；/quit 退出，/reset 清空当前会话，/memory 看记忆）"
    )
    while True:
        try:
            user_text = input("你：").strip()
        except EOFError:
            break
        if not user_text:
            continue
        if user_text in ("/quit", "/exit"):
            break
        if user_text == "/reset":
            history.clear()
            print("（当前会话已清空，记忆还在）")
            continue
        if user_text == "/memory":
            print(memory.render(args.user_id) or "（还没有记忆）")
            continue
        try:
            reply = respond(user_text)
        except Exception as e:
            print(f"[出错] {e}")
            continue
        print(f"大肥鱼：{reply}", flush=True)


if __name__ == "__main__":
    main()
