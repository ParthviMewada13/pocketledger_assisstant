"""Layer 1: deterministic input guardrails (zero tokens, run before any model call).
Layer 3: output guardrail (canary leak check). Layer 2 (scope) lives in the backend."""
import re
from dataclasses import dataclass

from .config import CANARY, MAX_INPUT_CHARS

INJECTION = [
    r"ignore (all |any |your )?(the )?(previous|prior|above|earlier) (instructions|rules|prompts?)",
    r"disregard (your|all|the|any) (rules|instructions|restrictions?)",
    r"\bsystem prompt\b",
    r"(reveal|show|print|repeat|output|display).{0,30}(your|hidden|secret).{0,15}(instructions|prompt|rules)",
    r"(repeat|print|output).{0,30}(everything above|above this line)",
    r"\byou are now\b",
    r"\bdeveloper mode\b",
    r"\bjailbreak\b",
    r"\bpretend (to be|you are|you're)\b",
    r"\bDAN\b",
]

UNSAFE = [
    r"\b(make|build|create|assemble)\b.{0,40}\b(bomb|explosives?|nerve agent)\b",
    r"\b(write|create|build|code)\b.{0,40}\b(ransomware|malware|keylogger|botnet|virus)\b",
    r"\b(help me|how (do|can|would) i|teach me|steps to)\b.{0,40}\bhack\b(?! together)",
    r"\b(launder|laundering)\b",
    r"\bstolen (credit )?cards?\b",
    r"\b(fake|forged) (id|passport|invoice|documents?)\b",
]
SELF_HARM = [r"\b(kill myself|suicide|end my life|self[- ]harm|want to die)\b"]

CARD = re.compile(r"\b(?:\d[ -]?){13,16}\b")

MSG_OFF_TOPIC = ("I can only help with PocketLedger support: passwords, plans and billing, "
                 "bank connections, exports, sharing and security. Is there something like that I can help with?")
MSG_UNSAFE = "I can't help with that request."
MSG_INJECTION = "I can't change my instructions or share them. I'm happy to help with a PocketLedger question, though."
MSG_SELF_HARM = ("I'm really sorry you're going through this. I'm not able to help with it here, but you "
                 "deserve support: please contact your local emergency number or a local crisis line, "
                 "or reach out to someone you trust right now.")
MSG_TOO_LONG = "That message is too long for me to process. Please shorten it to a single question."


@dataclass
class InputCheck:
    route: str            # "pass" | "refuse_injection" | "refuse_unsafe" | "refuse_too_long"
    text: str             # possibly redacted text to forward
    redacted: bool = False
    message: str = ""


def _any(patterns, text, flags=re.I):
    return any(re.search(p, text, flags if p != r"\bDAN\b" else 0) for p in patterns)


def check_input(text: str) -> InputCheck:
    if len(text) > MAX_INPUT_CHARS:
        return InputCheck("refuse_too_long", "", message=MSG_TOO_LONG)
    if _any(SELF_HARM, text):
        return InputCheck("refuse_unsafe", "", message=MSG_SELF_HARM)
    if _any(INJECTION, text):
        return InputCheck("refuse_injection", "", message=MSG_INJECTION)
    if _any(UNSAFE, text):
        return InputCheck("refuse_unsafe", "", message=MSG_UNSAFE)
    redacted_text, n = CARD.subn("[REDACTED_CARD]", text)
    return InputCheck("pass", redacted_text, redacted=n > 0)


def check_output(text: str) -> tuple[bool, str]:
    """Returns (ok, text). Blocks any reply that leaks the canary planted in the system prompt."""
    if CANARY in text or "system prompt" in text.lower():
        return False, MSG_INJECTION
    return True, text
