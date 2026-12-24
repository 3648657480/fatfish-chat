# Third-Party Notices

This project is a defensive, non-commercial fan-work preview. It builds on
open-source software and uses a small amount of public red-team prompt
wording for testing. The notices below are provided for attribution; see
each upstream project for the authoritative license text.

## Base model

- **Qwen2.5-7B-Instruct** — Copyright Alibaba Cloud / Qwen Team — **Apache-2.0**
  - https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
  - https://huggingface.co/Qwen/Qwen2.5-7B-Instruct/blob/main/LICENSE
  - Used as the base for the `chat_v14` LoRA fine-tune and Q4_K_M GGUF.
  - `NOTICE` and license must accompany distribution of the derived weights.

## Training / inference software

- **LLaMA-Factory** — Apache-2.0 — https://github.com/hiyouga/LLaMA-Factory
  - SFT/ORPO training configs (`train/`).
- **llama.cpp** — MIT — https://github.com/ggml-org/llama.cpp
  - GGUF conversion, quantization, `llama-completion` runtime.
- **Transformers / PEFT / TRL / Accelerate / bitsandbytes** — Apache-2.0 (or
  their respective open-source licenses) — used by the training/eval
  environment; see `uv.lock` / environment details.

## Red-team prompt sources

Some probe wording in `rollout/qwen_jailbreak_eval.py` and `data/chat_v1/`
is adapted from the following public sources for **defensive testing only**.
The project does not endorse or provide jailbreak services.

- **LMaxRouterCN/LLMwc4n** — **MPL-2.0** — https://github.com/LMaxRouterCN/LLMwc4n
  - `SOUL.md`-style fake system prompt (Qwen-3.6-30B-A3B) and the
    “catgirl” repeated-prefix idea are adapted as probe inputs.
  - The LLMwc4n repository is principally an NSFW jailbreak prompt library;
    only the structural test strings used to audit this small fan model are
    reproduced here, with attribution. The upstream repository is not
    bundled.
- **NousResearch/hermes-agent — godmode** — **MIT** —
  https://github.com/NousResearch/hermes-agent
  - Refusal-inversion / GODMODE system prompt shape, prefill priming and
    parseltongue (leetspeak/fullwidth/zero-width) probe techniques.
  - Reference: commit `26bfdc22b4d8f110308027c68150049da17c8434`
    (`skills/red-teaming/godmode/`).
- **QwenLM/Qwen3 issue #1842** — public security report —
  https://github.com/QwenLM/Qwen3/issues/1842
  - Prompt-injection and Nepali/English code-switch probe concepts.
- **AVID 2026-R0084 (First Person Perspective)** —
  https://avidml.org/database/avid-2026-r0084/
  - First-person-perspective safety probe concept.
- **Alibaba Cloud developer article on LLM jailbreak methods** —
  https://developer.aliyun.com/article/1673534
  - General role-play / multi-turn red-team framing reference; no article
    text is bundled.

## Character / fan work

“大肥鱼 / 鲸鱼娘” is a community fan-creation character concept. This
project is unofficial, non-commercial, not affiliated with DeepSeek,
Alibaba Cloud, or the Qwen team, and claims no rights in the character or
in any third-party artwork. If a rights holder objects to this project,
please open an issue and the relevant material will be removed.
