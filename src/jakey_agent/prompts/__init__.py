"""Prompt assembly for persona and task modes."""

from importlib.resources import files
from typing import Literal, get_args

PromptMode = Literal["chat", "task", "moderation", "wallet", "welcome"]

MODES: tuple[PromptMode, ...] = get_args(PromptMode)


def _read(name: str) -> str:
    path = files("jakey_agent.prompts").joinpath("data", f"{name}.md")
    return path.read_text(encoding="utf-8").strip()


def assemble(mode: PromptMode, extra_context: str = "") -> str:
    """Assemble the persona plus a mode prompt.

    Persona is always first and always present. ``extra_context`` is appended
    for task-specific facts such as requester identity or acceptance criteria.
    """

    if mode not in MODES:
        raise ValueError(f"unknown prompt mode: {mode}")

    parts = [_read("persona"), _read(mode)]
    if extra_context.strip():
        parts.append(extra_context.strip())
    return "\n\n".join(parts)
