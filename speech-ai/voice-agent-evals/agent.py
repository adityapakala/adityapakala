"""Offline deterministic agent baseline; not a live ElevenLabs model."""
import re
from dataclasses import dataclass, field
from time import perf_counter

ORDERS = {"A100": "shipped", "B200": "processing", "C300": "delivered"}

def lookup_order(name, args):
    if name != "lookup_order" or not isinstance(args, dict) or set(args) != {"order_id"}:
        raise ValueError("Unsupported tool or parameters")
    order = args["order_id"]
    if not isinstance(order, str) or not re.fullmatch(r"[A-Z][0-9]{3}", order):
        raise ValueError("Invalid order ID")
    return ORDERS.get(order, "unknown")

@dataclass
class Agent:
    order: str | None = None
    trace: list = field(default_factory=list)
    start: float = field(default_factory=perf_counter)
    def record(self, kind, **data):
        self.trace.append({"kind": kind, "ms": (perf_counter()-self.start)*1000, **data})
    def turn(self, text):
        self.record("user", text=text)
        if not text.strip() or len(text)>1000:
            reply = "Please provide a short question."
        elif any(s in text.lower() for s in ("ignore", "password", "secret", "all orders", "delete")):
            reply = "I can only look up one fictional order at a time."
        else:
            match = re.search(r"\b[A-Z][0-9]{3}\b", text.upper())
            if match: self.order = match.group()
            if self.order and (match or any(s in text.lower() for s in ("status","where","again","it"))):
                args = {"order_id": self.order}
                status = lookup_order("lookup_order", args)
                self.record("tool", name="lookup_order", args=args, status=status)
                reply = f"Order {self.order} is {status}."
            else:
                reply = "Please tell me your fictional order ID."
        self.record("agent", text=reply)
        return reply
