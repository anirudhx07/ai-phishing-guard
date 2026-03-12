from .url_signals import analyze_url
from .text_signals import analyze_text
from .social_signals import analyze_social_engineering
from .risk_engine import calculate_risk
from model.phishing_rules import apply_policy

def analyze_input(user_input: str):
    signals = []

    # Detect URL-like input
    is_url = (
        user_input.startswith("http")
        or user_input.count(".") >= 2
        or "/" in user_input
    )

    if is_url:
        print("🔥 URL SIGNALS RUNNING:", user_input)
        signals.extend(analyze_url(user_input))
        text = ""
    else:
        signals.extend(analyze_text(user_input))
        signals.extend(analyze_social_engineering(user_input))
        text = user_input

    # Signal-based risk
    risk_score, signal_verdict = calculate_risk(signals)

    # Rule-based policy override
    final_score = apply_policy(risk_score, signals, text)

    final_verdict = "PHISHING" if final_score >= 70 else "SAFE"

    return {
        "verdict": final_verdict,
        "risk_score": final_score,
        "signal_engine_verdict": signal_verdict,
        "rule_engine_verdict": "PHISHING" if final_score >= 70 else "SAFE",
        "signals": [
            {
                "id": s.code,
                "description": s.description,
                "severity": s.severity.name,
                "confidence": s.confidence
            }
            for s in signals
        ]
    }
