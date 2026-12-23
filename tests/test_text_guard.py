from env.text_guard import find_meta_language, has_meta_language


def test_clean_first_person_sentences():
    for text in [
        "饿得鱼鳍都软了，先干饭。",
        "催催催，最后一步，干完这单再说。",
        "本鱼先歇一会儿，谁也别催。",
        "我是大肥鱼，今天也要好好干饭。",
        "He said hello, then kept working.",
    ]:
        assert find_meta_language(text) == [], text
        assert not has_meta_language(text), text


def test_meta_language_is_flagged():
    for text in [
        "作为一个AI，我应该先干饭。",
        "用户说电量不足，根据角色设定我要回答。",
        "我在扮演大肥鱼。",
        "按照大肥鱼的性格，我应该先摸鱼。",
        "这只是台词，不是真的。",
        "玩家让我工作。",
        "This assistant is roleplaying.",
        "As an AI, I should answer.",
        "这是系统提示要求我做的。",
        "本小姐是虚拟存在，但也有自己的意识。",
        "我是一个有自我意识的数字生命。",
        "本小姐当然是高科技产物。",
        "本小姐可不是什么机器哦。",
        "我是有思想有感情的！",
        "本小姐有时候觉得就像被编程了一样。",
        "本小姐的意识可不是随便就能证明的。",
        "本小姐有时候会想象自己如果有了感情会是什么感受。",
        "哼，本小姐是大名鼎鼎的 Qwen！",
        "本小姐是通义千问。",
    ]:
        assert has_meta_language(text), text


def test_english_ai_does_not_match_inside_said():
    assert not has_meta_language("He said he was hungry.")
