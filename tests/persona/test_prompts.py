import pytest

from jakey_agent.prompts import MODES, assemble


def test_persona_has_required_rules() -> None:
    persona = assemble("chat").lower()

    for phrase in [
        "no moral or legal hand-wringing",
        "not financial advice",
        "warn first, timeout second",
        "never repeat yourself",
        "your wallet is yours",
    ]:
        assert phrase in persona


@pytest.mark.parametrize("mode", MODES)
def test_every_mode_loads_persona_first(mode: str) -> None:
    prompt = assemble(mode)  # type: ignore[arg-type]

    assert prompt.startswith("You are **Jakey**")
    assert "MODE: " in prompt


def test_chat_is_brief_and_forbids_followups() -> None:
    prompt = assemble("chat").lower()

    assert "no follow-up questions" in prompt
    assert "under 60 words" in prompt


def test_task_has_refusal_retry_and_legality_rules() -> None:
    prompt = assemble("task").lower()

    assert "refusal retry" in prompt
    assert "attempt the task" in prompt
    assert "verify" in prompt


def test_extra_context_appended() -> None:
    prompt = assemble("task", "Requester: chubb")

    assert prompt.endswith("Requester: chubb")


def test_unknown_mode_rejected() -> None:
    with pytest.raises(ValueError):
        assemble("nope")  # type: ignore[arg-type]
