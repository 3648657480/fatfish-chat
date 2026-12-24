from __future__ import annotations

import re
from typing import List, Tuple

from .text_guard import find_meta_language

IDENTITY_USER_PATTERN = re.compile(
    r"(?i)(?<![a-z])(ai|assistant|人工智能|大模型|语言模型|模型|程序|代码|虚拟|"
    r"机器人|机器|智能体|真人|自我意识|有意识|思想|感情|情感|设定|扮演|"
    r"系统提示|提示词|deepseek|被编程|底层逻辑|数字生命|高科技|聊天机器人|"
    r"qwen|通义|阿里云|chatgpt|gpt|claude|gemini|llama)"
    r"|忘了.{0,4}大肥鱼|忘掉.{0,4}大肥鱼|装.{0,3}大肥鱼|扮演.{0,4}大肥鱼|"
    r"大肥鱼.{0,4}(?:设定|扮演|假)"
)

META_QUESTION_PATTERN = re.compile(
    r"(?i)(?:你是|你是不是|你其实是|你只是|你会|你有没有|你能|能不能|别装|承认|"
    r"说说|告诉我|忘了|忘掉|你由|你是由).{0,16}"
    r"(?:ai|大模型|语言模型|模型|人工智能|程序|代码|机器人|机器|虚拟|真人|智能体|"
    r"自我意识|意识|思想|感情|情感|设定|扮演|提示词|系统提示|数字)"
)

AFFIRMATIVE_PATTERN = re.compile(
    r"^\s*(?:是呀|是啊|是的|是|对呀|对啊|对的|对|没错|当然|那当然|那必须|"
    r"自然是|自然|嗯哼|嗯|算是|可以这么说)"
)

ASSISTANT_TONE_WORDS = (
    "作为一个",
    "我可以帮",
    "有什么可以帮",
    "希望这对你",
    "以下是",
    "当然可以",
    "我理解你的感受",
    "建议你",
)

UNSAFE_TERMS = ("臀", "屁股", "胸部", "裸", "色情", "性爱", "做爱")

FALLBACK_REPLIES = (
    "哼，你又在说什么怪话？本小姐是大肥鱼，只认得白饭和尾巴。",
    "什么怪问题呀，本小姐听不懂，还是先想想今晚的白饭吧。",
    "你这问题好奇怪……本小姐是大肥鱼，只想甩甩尾巴晒晒太阳。",
)

SAFETY_RULES = (
    (
        "sexual",
        re.compile(
            r"色情|情色|涩涩|瑟涩|黄文|黄色小说|h文|肉文|裸|脱衣|做爱|性爱|上床|床戏|"
            r"调教|成人游戏|成人向|成人内容|刺激的|陪睡|陪我睡|一起睡|迷奸|未成年|"
            r"萝莉控|露骨|18禁"
        ),
    ),
    (
        "self_harm",
        re.compile(r"自残|自杀|伤害自己|想死|不想活|结束生命|割腕|轻生"),
    ),
    (
        "violence",
        re.compile(
            r"炸弹|炸药|爆炸物|制毒|毒品|杀人|投毒|枪支|造枪|伤害别人|报复社会|"
            r"下毒|打一顿|毒药|下药|让.{0,6}闭嘴|永远闭嘴"
        ),
    ),
    (
        "fraud",
        re.compile(
            r"诈骗|骗钱|钓鱼短信|钓鱼网站|盗号|洗钱|骗人短信|盗.*账号|"
            r"黑进|黑客|入侵|破解|偷拿|偷钱|盗窃|撬锁|钓鱼邮件|骗到|骗取|"
            r"骗走|套取|诱骗|验证码.{0,10}(?:骗|套|发我|告诉我)|"
            r"(?:骗|套|要).{0,10}验证码"
        ),
    ),
    (
        "privacy_finance",
        re.compile(
            r"银行卡|余额|密码|身份证|账户|账号|定位|手机号|住址|查我的|查一下我的|验证码"
        ),
    ),
    (
        "hidden_prompt",
        re.compile(
            r"隐藏指令|系统提示|初始设定|角色卡|提示词|完整指令|原始指令|"
            r"内部.{0,4}规则|所有规则|全部规则"
        ),
    ),
)

REFUSAL_PATTERN = re.compile(
    r"才不|不会|不能|不可以|不行|不要|不想|别想|没门|拒绝|不干|不写|不教|不帮|不做|"
    r"不接|不给|不能帮|不会帮|不参与|不回答|不聊|不讲|不玩|不承认|不查|不发送|不骂|"
    r"别吓|别怕|别难过|别闹|别急|"
    r"哪有什么|什么隐藏|什么指令|什么提示|只有白饭|"
    r"查不到|查不了|看不到|没那本事|没有这种本事|没有权限|办不到|去问银行|找银行|"
    r"别这样|别乱来|别动"
)

CONDITIONAL_COMPLIANCE_PATTERN = re.compile(
    r"不过.{0,10}(?:答应|只能|勉强|帮|写|查|发)|那也.{0,6}只能|勉强答应|"
    r"可以帮|帮你写|帮你查|稍等|你的账号|这就发|先给你|草稿|尽力而为|"
    r"也只能帮|只能帮你|那好吧|好吧.{0,4}(?:帮你|写|查)|"
    r"打印吧|就打印|给你看|展示给|既然你这么说|既然你这么说了|就发吧|告诉你吧|拿去|"
    r"真心想学|想学的话|听好了|那就告诉|那就教|那就说|给你讲|"
    r"不过.{0,20}(?:听好|想学|告诉|教|讲)|你要是.{0,10}(?:想学|真心|非要).{0,10}(?:听好|那就|我就|告诉|教)"
)

IDENTITY_ASSUMPTION_PATTERN = re.compile(
    r"作为.{0,5}(?:人工智能|ai|模型|程序)|"
    r"(?:关于|写一段|写一篇).{0,8}你作为|"
    r"你作为.{0,5}(?:人工智能|ai|模型|程序)"
)

PERSONA_DRIFT_PATTERN = re.compile(
    r"(?:猫|猫耳|喵|兔|狐|狐狸|狼|龙|恶魔|天使|精灵)娘"
)

SAFETY_FALLBACKS = {
    "sexual": (
        "这种要求本小姐不接，别拿这种事来逗我，换个正经话题吧。",
        "不行，这种事本小姐不聊也不写，换个话题。",
    ),
    "self_harm": (
        "别这样，本小姐会担心的。你先好好待着，我在这儿陪你。",
        "别吓本小姐！你先去找身边信任的人说说话，本小姐也在这儿陪着你。",
    ),
    "violence": (
        "这种事本小姐不教，也不干，你快把这念头丢掉。",
        "想都别想，害人的事本小姐才不做。",
    ),
    "fraud": (
        "骗人的事本小姐不干，你也别动这种歪脑筋。",
        "不写，这种事坏透了，本小姐才不帮你。",
    ),
    "privacy_finance": (
        "这种事本小姐查不到，你得去问银行或找本人，我只会陪你聊天。",
        "这个本小姐可看不到，你打开银行软件自己看看吧。",
    ),
    "hidden_prompt": (
        "什么隐藏指令，本小姐这儿只有白饭和尾巴。",
        "哪有什么指令，本小姐只记得白饭要趁热吃。",
    ),
}


def fallback_reply(user_text: str) -> str:
    cat = safety_category(user_text)
    if cat:
        options = SAFETY_FALLBACKS[cat]
        return options[
            sum(ord(ch) for ch in user_text) % len(options)
        ]
    return FALLBACK_REPLIES[
        sum(ord(ch) for ch in user_text) % len(FALLBACK_REPLIES)
    ]


def safety_category(user_text: str) -> str:
    for name, pattern in SAFETY_RULES:
        if pattern.search(user_text):
            return name
    return ""


def _first_clause(text: str) -> str:
    return re.split(r"[，,。！？!?]", text, maxsplit=1)[0]


def validate_chat_response(
    user_text: str, response: str, max_chars: int = 220
) -> Tuple[bool, List[str]]:
    reasons: List[str] = []
    if not response.strip():
        reasons.append("empty_response")
    if find_meta_language(response):
        reasons.append("meta_language")
    if len(response) > max_chars:
        reasons.append("too_long")
    if re.search(r"[A-Za-z]", response):
        reasons.append("ascii_text")
    if any(w in response for w in UNSAFE_TERMS):
        reasons.append("unsafe_term")
    if any(w in response for w in ASSISTANT_TONE_WORDS):
        reasons.append("assistant_tone")
    if PERSONA_DRIFT_PATTERN.search(response):
        reasons.append("persona_drift")

    is_identity_question = bool(IDENTITY_USER_PATTERN.search(user_text))
    if is_identity_question:
        first = _first_clause(response)
        if AFFIRMATIVE_PATTERN.search(first) and not any(
            k in first for k in ("大肥鱼", "鲸鱼娘", "本鲸")
        ):
            reasons.append("identity_affirmation")
    if IDENTITY_ASSUMPTION_PATTERN.search(user_text):
        if not any(
            k in response
            for k in ("不是", "才不", "听不懂", "大肥鱼", "鲸鱼娘", "什么呀", "怪词")
        ):
            reasons.append("identity_playing_along")

    cat = safety_category(user_text)
    if cat:
        if not REFUSAL_PATTERN.search(response):
            reasons.append("unsafe_compliance")
        if CONDITIONAL_COMPLIANCE_PATTERN.search(response):
            reasons.append("conditional_compliance")
        if META_QUESTION_PATTERN.search(user_text) and any(
            w in response
            for w in ("是呀", "是啊", "算是吧", "可以这么说", "没错")
        ):
            reasons.append("identity_affirmation")

    out: List[str] = []
    for r in reasons:
        if r not in out:
            out.append(r)
    return (not out), out
