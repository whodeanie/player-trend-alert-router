from dataclasses import dataclass
from typing import List

@dataclass(frozen=True)
class TrendSignal:
    player: str
    metric: str
    effect_size: float
    sample_size: int
    confidence: float
    audiences: List[str]

@dataclass(frozen=True)
class AlertDecision:
    decision: str
    priority: str
    channels: List[str]
    reason: str

def route_alert(signal: TrendSignal) -> AlertDecision:
    if signal.sample_size < 5 or signal.confidence < 0.5:
        return AlertDecision("suppress", "none", [], "insufficient_evidence")
    priority = "high" if abs(signal.effect_size) >= 0.4 and signal.confidence >= 0.8 else "normal"
    channels = ["dashboard"]
    if priority == "high": channels.append("slack")
    if "coach" in signal.audiences and priority == "high": channels.append("email")
    return AlertDecision("route", priority, channels, "signal_clears_policy")
