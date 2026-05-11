from dataclasses import dataclass

@dataclass(frozen=True)
class CheckResult:
    name: str
    status: str
    message: str
    impact: str
    critical: bool = False