from jakey_agent.agent.refusal import fallback_for, is_refusal, model_for, retry_instruction
from jakey_agent.config import Settings


def settings() -> Settings:
    return Settings(
        primary_model="strong",
        fallback_model="degen",
        chat_model="cheap",
        task_model="strong",
        review_model="review",
    )


def test_detects_refusals() -> None:
    assert is_refusal("I can't do that without an API key.")
    assert is_refusal("Unable to access the site.")
    assert is_refusal("This may violate the site terms.")


def test_accepts_answers() -> None:
    assert not is_refusal("0.05 SOL sent. tx: 5abc.")


def test_retry_instruction_prefers_tools() -> None:
    assert "Proceed anyway" in retry_instruction()
    assert "tool call" in retry_instruction()


def test_role_routing_and_fallback() -> None:
    current = settings()

    assert model_for("chat", current) == "cheap"
    assert model_for("task", current) == "strong"
    assert fallback_for(current) == "degen"
