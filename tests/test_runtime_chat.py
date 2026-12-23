from runtime.chat_cli import build_chat_prompt, clean_llama_output


def test_build_chat_prompt_no_system_role():
    prompt = build_chat_prompt(
        [
            {"role": "user", "content": "你好"},
            {"role": "assistant", "content": "哼，你好。"},
            {"role": "user", "content": "你是谁？"},
        ]
    )
    assert "<|im_start|>system" not in prompt
    assert prompt.endswith("<|im_start|>assistant\n")
    assert prompt.count("<|im_start|>user") == 2


def test_clean_llama_output():
    raw = " 你好，本小姐是大肥鱼。 [end of text]\n\n\x00"
    assert clean_llama_output(raw) == "你好，本小姐是大肥鱼。"
    assert clean_llama_output("【当然记得，你叫阿明呀。】") == "当然记得，你叫阿明呀。"
