from lancelot.core.prompts import SYSTEM_PROMPT, build_messages


def test_lancelot_prompt_is_added_first():
    result = build_messages([{"role": "user", "content": "Hola"}])
    assert result[0]["role"] == "system"
    assert "Eres LANCELOT" in result[0]["content"]
    assert result[1]["content"] == "Hola"


def test_existing_system_message_is_preserved():
    result = build_messages([{"role": "system", "content": "Responde breve"}])
    assert result[0]["content"] == SYSTEM_PROMPT
    assert result[1]["content"] == "Responde breve"


def test_invalid_message_role_is_rejected():
    try:
        build_messages([{"role": "developer", "content": "x"}])
    except ValueError:
        return
    raise AssertionError("Se esperaba ValueError")
