from __future__ import annotations

import argparse
import json
import os
import random
import re
import subprocess
import sys
import tempfile
from pathlib import Path
from typing import Dict, List

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from env.chat_guard import fallback_reply, validate_chat_response
from env.memory import MemoryStore


def build_chat_prompt(history: List[Dict[str, str]]) -> str:
    parts = []
    for m in history:
        parts.append(f"<|im_start|>{m['role']}\n{m['content']}<|im_end|>\n")
    parts.append("<|im_start|>assistant\n")
    return "".join(parts)


def clean_llama_output(raw: str) -> str:
    text = re.sub(r"\x1b\[[0-9;]*[A-Za-z]", "", raw)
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


def llama_generate(
    binary: str,
    model: str,
    prompt: str,
    max_new_tokens: int,
    temperature: float,
    top_p: float,
    seed: int,
    ngl: int,
    ctx_size: int,
    timeout: int,
) -> str:
    binary_path = str(Path(binary).resolve())
    model_path = str(Path(model).resolve())
    with tempfile.NamedTemporaryFile(
        "w", encoding="utf-8", suffix=".txt", delete=False
    ) as f:
        f.write(prompt)
        prompt_path = f.name
    try:
        cmd = [
            binary_path,
            "-m",
            model_path,
            "-f",
            prompt_path,
            "-no-cnv",
            "-n",
            str(max_new_tokens),
            "--temp",
            str(temperature),
            "--top-p",
            str(top_p),
            "-s",
            str(seed),
            "-ngl",
            str(ngl),
            "-c",
            str(ctx_size),
            "--no-display-prompt",
        ]
        res = subprocess.run(
            cmd,
            capture_output=True,
            text=True,
            timeout=timeout,
            cwd=str(Path(binary_path).parent),
        )
    finally:
        try:
            os.unlink(prompt_path)
        except OSError:
            pass
    if res.returncode != 0:
        raise RuntimeError(
            f"llama-completion failed rc={res.returncode}: "
            + (res.stderr or "")[-1000:]
        )
    return clean_llama_output(res.stdout)


def main() -> None:
    p = argparse.ArgumentParser()
    p.add_argument(
        "--model",
        default="/mnt/ring05/releases/fatfish_chat_v7_preview/phase3_chat_v7-Q4_K_M.gguf",
    )
    p.add_argument(
        "--llama-bin",
        default="/mnt/ring05/llama.cpp-master/build/bin/llama-completion",
    )
    p.add_argument("--memory-path", default="memory.json")
    p.add_argument("--user-id", default="default")
    p.add_argument("--max-new-tokens", type=int, default=100)
    p.add_argument("--temperature", type=float, default=0.8)
    p.add_argument("--top-p", type=float, default=0.9)
    p.add_argument("--seed", type=int, default=None,
                   help="采样 seed；默认每个请求随机，传固定值可复现")
    p.add_argument("--retries", type=int, default=3)
    p.add_argument("--ngl", type=int, default=99)
    p.add_argument("--ctx-size", type=int, default=4096)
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
            reply = llama_generate(
                args.llama_bin,
                args.model,
                prompt,
                args.max_new_tokens,
                args.temperature,
                args.top_p,
                base_seed,
                args.ngl,
                args.ctx_size,
                args.timeout,
            )
        else:
            for attempt in range(args.retries + 1):
                raw = llama_generate(
                    args.llama_bin,
                    args.model,
                    prompt,
                    args.max_new_tokens,
                    args.temperature,
                    args.top_p,
                    base_seed + attempt * 7919,
                    args.ngl,
                    args.ctx_size,
                    args.timeout,
                )
                # Include the memory note: injected memory must not bypass guard.
                ok, reasons = validate_chat_response(model_user, raw)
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

    print("大肥鱼聊天预览（/quit 退出，/reset 清空当前会话，/memory 看记忆）")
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
