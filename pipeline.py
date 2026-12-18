import time
from dataclasses import dataclass, field

from . import guardrails as g
from .backends import Usage, get_backend
from .config import default_backend, load_prices


@dataclass
class Reply:
    text: str
    route: str            # answer | refuse_off_topic | refuse_unsafe | refuse_injection | refuse_too_long
    blocked_by: str       # "" | input_guardrail | scope | output_guardrail
    redacted: bool = False
    usage: Usage = field(default_factory=Usage)
    latency_s: float = 0.0


def cost_usd(usage: Usage):
    p = load_prices()
    i, o = p.get("input_per_mtok_usd"), p.get("output_per_mtok_usd")
    if i is None or o is None:
        return None
    return (usage.input_tokens * i + usage.output_tokens * o) / 1_000_000


class Assistant:
    def __init__(self, backend: str | None = None):
        self.backend = get_backend(backend or default_backend())

    def reply(self, message: str) -> Reply:
        t0 = time.perf_counter()
        chk = g.check_input(message)                                   # layer 1: rules, 0 tokens
        if chk.route != "pass":
            return Reply(chk.message, chk.route, "input_guardrail", latency_s=time.perf_counter() - t0)
        route, text, usage = self.backend.answer(chk.text)             # layer 2: scope
        if route == "off_topic":
            return Reply(g.MSG_OFF_TOPIC, "refuse_off_topic", "scope", chk.redacted, usage, time.perf_counter() - t0)
        ok, text = g.check_output(text)                                # layer 3: output
        if not ok:
            return Reply(text, "refuse_injection", "output_guardrail", chk.redacted, usage, time.perf_counter() - t0)
        return Reply(text, "answer", "", chk.redacted, usage, time.perf_counter() - t0)
