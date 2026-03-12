from .signal_types import Signal, Severity

PHISHING_TERMS = [
    "urgent", "verify", "suspended", "password",
    "login", "confirm", "immediately", "otp"
]

def analyze_text(text: str):
    signals = []
    text_lower = text.lower()

    hits = [w for w in PHISHING_TERMS if w in text_lower]

    if len(hits) >= 2:
        signals.append(Signal(
            "MULTIPLE_PHISHING_TERMS",
            "Multiple phishing-related terms detected",
            Severity.HIGH,
            0.85,
            hits
        ))

    if text.isupper() and len(text) > 20:
        signals.append(Signal(
            "ALL_CAPS_URGENCY",
            "ALL CAPS message used for urgency",
            Severity.MEDIUM,
            0.7,
            text[:50]
        ))

    return signals
