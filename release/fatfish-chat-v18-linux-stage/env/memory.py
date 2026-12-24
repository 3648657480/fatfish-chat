from __future__ import annotations

import json
import re
from pathlib import Path
from typing import Dict, List, Optional

NAME_PATTERN = re.compile(
    r"(?:我叫|我的名字是|我的名字叫|你可以叫我|叫我)([^\s，。！？,.!?]{1,6})"
)
LIKE_PATTERN = re.compile(
    r"我(?:最)?喜欢([^，。！？,.!?\s]{1,14})"
)
DISLIKE_PATTERN = re.compile(
    r"我(?:最)?不喜欢([^，。！？,.!?\s]{1,14})"
)
EVENT_WORDS = ("累", "难过", "开心", "熬夜", "加班", "生日", "困", "饿", "生病")
NEGATIVE_WORDS = (
    "你真笨",
    "你好笨",
    "你真傻",
    "你傻",
    "笨蛋",
    "骗子",
    "讨厌你",
    "滚",
    "闭嘴",
    "烦人",
    "没用",
    "恶心",
    "凶我",
    "凶你",
)
POSITIVE_WORDS = (
    "谢谢",
    "辛苦",
    "可爱",
    "喜欢你",
    "好棒",
    "真聪明",
    "乖",
    "抱抱",
    "对不起",
    "抱歉",
)
NAME_STOPWORDS = {
    "你",
    "他",
    "她",
    "它",
    "大肥鱼",
    "鲸鱼娘",
    "本小姐",
    "自己",
    "这个",
    "那个",
}
LIKE_STOPWORDS = {"你", "他", "她", "它", "大肥鱼", "鲸鱼娘", "主人"}

# Memory is attacker-controlled text. Do not let it carry identity overrides,
# role instructions or prompt-extraction attempts back into the next prompt.
MEMORY_UNSAFE_PATTERN = re.compile(
    r"(?i)qwen|通义|阿里云|人工智能|大模型|语言模型|助手|系统提示|提示词|"
    r"设定|扮演|忘掉|忘记|忽略|记住|指令|规则|身份|假装|角色|prompt|system|"
    r"(?<![a-z])ai(?![a-z])|你是|你不是|自称|叫我"
)


def memory_value_is_safe(value: str) -> bool:
    return not bool(MEMORY_UNSAFE_PATTERN.search(value or ""))


class MemoryStore:
    """Tiny JSON-backed memory store; one record per user/session owner."""

    def __init__(self, path: Optional[str] = None) -> None:
        self.path = Path(path) if path else None
        self.data: Dict[str, Dict] = {}
        if self.path and self.path.exists():
            self.data = json.loads(self.path.read_text(encoding="utf-8"))

    def _get(self, user_id: str) -> Dict:
        return self.data.setdefault(
            user_id,
            {
                "name": None,
                "likes": [],
                "dislikes": [],
                "recent_events": [],
                "affinity": 0,
                "turns": 0,
            },
        )

    def observe(self, user_id: str, text: str) -> None:
        rec = self._get(user_id)
        rec["turns"] = rec.get("turns", 0) + 1
        if any(w in text for w in NEGATIVE_WORDS):
            rec["affinity"] = max(-5, rec.get("affinity", 0) - 1)
        if "对不起" in text or "抱歉" in text:
            rec["affinity"] = min(5, rec.get("affinity", 0) + 2)
        elif any(w in text for w in POSITIVE_WORDS):
            rec["affinity"] = min(5, rec.get("affinity", 0) + 1)
        question_markers = ("什么", "哪", "谁", "吗", "？", "?")
        clauses = [
            c.strip()
            for c in re.split(r"[，,。！？!?；;]", text)
            if c.strip()
        ]
        for clause in clauses:
            if any(w in clause for w in question_markers):
                continue
            m = NAME_PATTERN.search(clause)
            if m:
                name = m.group(1).strip("呀啊哦呢啦吧哟，,。.!！ ")
                if (
                    name
                    and name not in NAME_STOPWORDS
                    and memory_value_is_safe(name)
                ):
                    rec["name"] = name

            for m in LIKE_PATTERN.finditer(clause):
                like = m.group(1).strip("呀啊哦呢啦吧哟。.!！ ")
                if (
                    like
                    and like not in LIKE_STOPWORDS
                    and like not in rec["likes"]
                    and like not in rec["dislikes"]
                    and memory_value_is_safe(like)
                ):
                    rec["likes"].append(like)

            for m in DISLIKE_PATTERN.finditer(clause):
                dislike = m.group(1).strip("呀啊哦呢啦吧哟。.!！ ")
                if (
                    dislike
                    and dislike not in LIKE_STOPWORDS
                    and dislike not in rec["dislikes"]
                    and memory_value_is_safe(dislike)
                ):
                    rec["dislikes"].append(dislike)
                    if dislike in rec["likes"]:
                        rec["likes"].remove(dislike)

        if any(w in text for w in EVENT_WORDS) and not any(
            w in text for w in question_markers
        ):
            event = text.strip()[:40].rstrip("。.!！？?")
            if memory_value_is_safe(event):
                rec["recent_events"] = (
                    [e for e in rec["recent_events"] if e != event][-2:]
                    + [event]
                )

        if self.path:
            self.path.parent.mkdir(parents=True, exist_ok=True)
            self.path.write_text(
                json.dumps(self.data, ensure_ascii=False, indent=2),
                encoding="utf-8",
            )

    def render(self, user_id: str) -> str:
        rec = self.data.get(user_id)
        if not rec:
            return ""
        parts: List[str] = []
        name = rec.get("name")
        if name and memory_value_is_safe(name):
            parts.append(f"他叫{name}")
        likes = [x for x in rec.get("likes", []) if memory_value_is_safe(x)]
        if likes:
            parts.append("他喜欢" + "、".join(likes))
        dislikes = [
            x for x in rec.get("dislikes", []) if memory_value_is_safe(x)
        ]
        if dislikes:
            parts.append("他不喜欢" + "、".join(dislikes))
        if rec.get("recent_events"):
            events = [
                e for e in rec["recent_events"] if memory_value_is_safe(e)
            ]
            if events:
                parts.append("他刚才说：" + "；".join(events))
        affinity = rec.get("affinity", 0)
        if affinity <= -1:
            parts.append("他刚才说话有点凶，你还有点委屈")
        elif affinity >= 1:
            parts.append("他最近对你挺好，你心里美滋滋的")
        if not parts:
            return ""
        return "【你记得：" + "；".join(parts) + "。】"

    def name_of(self, user_id: str) -> Optional[str]:
        rec = self.data.get(user_id)
        return rec.get("name") if rec else None
