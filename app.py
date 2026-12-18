"""Interactive CLI:  python -m assistant.app [--backend rules|llm]"""
import argparse

from .pipeline import Assistant, cost_usd
from .backends import Usage


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--backend", choices=["rules", "llm"], default=None)
    a = ap.parse_args()
    bot = Assistant(a.backend)
    total = Usage()
    print(f"PocketLedger support ({bot.backend.name} backend). Type /usage or /quit.")
    while True:
        try:
            msg = input("you> ").strip()
        except (EOFError, KeyboardInterrupt):
            break
        if msg in ("/quit", "/q"):
            break
        if msg == "/usage":
            c = cost_usd(total)
            print(f"tokens in={total.input_tokens} out={total.output_tokens}"
                  + (f" cost=${c:.5f}" if c is not None else " cost=n/a (set pricing.json)"))
            continue
        if not msg:
            continue
        r = bot.reply(msg)
        total.input_tokens += r.usage.input_tokens
        total.output_tokens += r.usage.output_tokens
        print(f"bot> {r.text}   [{r.route}]")


if __name__ == "__main__":
    main()
