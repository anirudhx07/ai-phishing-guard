from .signal_types import Severity

# Severity weights (Pentest-style)
SEVERITY_WEIGHTS = {
    Severity.CRITICAL: 40,
    Severity.HIGH: 25,
    Severity.MEDIUM: 15,
    Severity.LOW: 5
}

# Hard phishing signals (instant phishing)
HARD_PHISHING_SIGNALS = {
    "URL_CREDENTIAL_MASKING",
    "BRAND_IMPERSONATION",
    "IP_BASED_URL"
}

def calculate_risk(signals):
    score = 0

    # 🔴 HARD BLOCK RULES
    for s in signals:
        if s.code in HARD_PHISHING_SIGNALS:
            return 90, "PHISHING"

    # 🟠 Weighted scoring
    for s in signals:
        score += SEVERITY_WEIGHTS.get(s.severity, 0) * s.confidence

    # 🧠 Compound logic
    critical_count = sum(1 for s in signals if s.severity == Severity.CRITICAL)
    high_count = sum(1 for s in signals if s.severity == Severity.HIGH)

    if critical_count >= 1:
        score += 20
    if high_count >= 2:
        score += 15

    score = min(int(score), 100)

    # ⚖️ Final verdict
    if score >= 70:
        verdict = "PHISHING"
    elif score >= 45:
        verdict = "SUSPICIOUS"
    else:
        verdict = "SAFE"

    return score, verdict
