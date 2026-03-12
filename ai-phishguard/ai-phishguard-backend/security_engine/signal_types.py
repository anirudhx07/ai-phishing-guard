from enum import Enum

class Severity(Enum):
    INFO = 1
    LOW = 2
    MEDIUM = 3
    HIGH = 4
    CRITICAL = 5


class Signal:
    def __init__(self, signal_id, description, severity, confidence, evidence):
        self.signal_id = signal_id
        self.description = description
        self.severity = severity
        self.confidence = confidence
        self.evidence = evidence

    def to_dict(self):
        return {
            "signal_id": self.signal_id,
            "description": self.description,
            "severity": self.severity.name,
            "confidence": self.confidence,
            "evidence": self.evidence
        }
