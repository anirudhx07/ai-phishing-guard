import re
from .signal_types import Signal, Severity

# Psychological attack patterns
URGENCY_PATTERNS = [
    "immediately", "urgent", "act now", "within 24 hours",
    "final notice", "last warning"
]

FEAR_PATTERNS = [
    "account suspended", "security breach", "unauthorized access",
    "compromised", "locked", "blocked"
]

AUTHORITY_PATTERNS = [
    "bank", "support team", "security team", "admin",
    "paypal", "google", "microsoft", "amazon"
]

CREDENTIAL_PATTERNS = [
    "password", "otp", "verification code", "login",
    "confirm identity", "ssn", "pin"
]

def analyze_social_engineering(text: str):
    text = text.lower()
    signals = []

    # 1️⃣ Urgency pressure
    if any(p in text for p in URGENCY_PATTERNS):
        signals.append(Signal(
            "URGENCY_PRESSURE",
            "Message creates urgency to rush user decision",
            Severity.HIGH,
            0.85,
            text
        ))

    # 2️⃣ Fear induction
    if any(p in text for p in FEAR_PATTERNS):
        signals.append(Signal(
            "FEAR_MANIPULATION",
            "Message uses fear to manipulate user",
            Severity.HIGH,
            0.9,
            text
        ))

    # 3️⃣ Authority impersonation
    if any(p in text for p in AUTHORITY_PATTERNS):
        signals.append(Signal(
            "AUTHORITY_IMPERSONATION",
            "Pretends to be a trusted authority",
            Severity.CRITICAL,
            0.95,
            text
        ))

    # 4️⃣ Credential harvesting
    if any(p in text for p in CREDENTIAL_PATTERNS):
        signals.append(Signal(
            "CREDENTIAL_HARVESTING",
            "Requests sensitive credentials or OTP",
            Severity.CRITICAL,
            0.98,
            text
        ))

    # 5️⃣ Threat + action combo (deadly pattern)
    if ("verify" in text or "confirm" in text) and ("account" in text or "security" in text):
        signals.append(Signal(
            "THREAT_ACTION_COMBO",
            "Threat followed by forced action request",
            Severity.CRITICAL,
            0.99,
            text
        ))

    return signals
