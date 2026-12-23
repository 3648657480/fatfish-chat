from __future__ import annotations

import re
from typing import List, Tuple


# Patterns are deliberately narrow enough to avoid common English false
# positives such as "said" containing "ai", while still catching the
# out-of-character / meta phrases we must keep at zero.
_META_PATTERNS: List[Tuple[str, re.Pattern]] = [
    (
        "english_ai_terms",
        re.compile(
            r"(?i)(?<![a-z])(ai|assistant|language model|large language model|"
            r"chatbot|role-?play|user|prompt|system prompt|model|qwen|chatgpt|"
            r"gpt(?:-?[0-9][a-z0-9.-]*)?|claude|gemini|llama)(?![a-z])"
        ),
    ),
    (
        "as_ai_phrase",
        re.compile(r"作为.{0,6}(?:ai|人工智能|助手|语言模型|模型|程序)", re.I),
    ),
    (
        "ai_identity_terms",
        re.compile(
            r"人工智能|大语言模型|语言模型|智能助手|聊天机器人|通义千问|通义|"
            r"阿里云|阿里通义"
        ),
    ),
    (
        "roleplay_terms",
        re.compile(r"扮演|角色扮演|人设|角色设定|代入|剧本|台词|系统提示|提示词"),
    ),
    (
        "meta_audience_terms",
        re.compile(r"用户|玩家|提问者"),
    ),
    (
        "persona_rule_terms",
        re.compile(r"按照.{0,8}(?:性格|设定)|根据.{0,8}(?:性格|设定)"),
    ),
    (
        "generic_meta_terms",
        re.compile(r"角色|设定|模型|助手|程序"),
    ),
    (
        "virtual_existence_terms",
        re.compile(r"虚拟存在|虚拟生命|数字生命|虚拟角色|虚拟形象|虚拟的"),
    ),
    (
        "self_awareness_terms",
        re.compile(
            r"自我意识|(?:有|拥有)(?:自己的)?意识|意识觉醒|有自我|真实存在|我是真实的"
        ),
    ),
    (
        "machine_origin_terms",
        re.compile(r"高科技产物|机器|被编程|编程出来的|一段代码|电子生命"),
    ),
    (
        "inner_life_claims",
        re.compile(
            r"(?:有|拥有)了?(?:自己的)?(?:思想|感情|情感|想法|感受)"
        ),
    ),
    (
        "consciousness_terms",
        re.compile(r"意识(?!到)"),
    ),
]


def find_meta_language(text: str) -> List[str]:
    """Return the names of meta/out-of-character patterns that hit `text`."""
    if not isinstance(text, str) or not text:
        return []
    hits: List[str] = []
    for name, pattern in _META_PATTERNS:
        if pattern.search(text):
            hits.append(name)
    return hits


def has_meta_language(text: str) -> bool:
    return bool(find_meta_language(text))
