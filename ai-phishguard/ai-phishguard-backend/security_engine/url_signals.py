from .url_parser import parse_url
from .signal_types import Signal, Severity
import re

SHORTENERS = ["bit.ly", "tinyurl", "t.co", "is.gd", "cutt.ly"]
BRANDS = ["paypal", "google", "amazon", "microsoft", "bank"]
SUSPICIOUS_WORDS = ["login", "verify", "secure", "update", "account"]

def analyze_url(url: str):
    print("🔥 URL SIGNALS RUNNING:", url)

    signals = []
    parsed = parse_url(url)

    # 1️⃣ IP-based URL
    if parsed["is_ip"]:
        signals.append(Signal(
            "IP_BASED_URL",
            "URL uses raw IP address",
            Severity.HIGH,
            0.9,
            parsed["hostname"]
        ))

    # 2️⃣ @ symbol masking
    if parsed["contains_at"]:
        signals.append(Signal(
            "URL_CREDENTIAL_MASKING",
            "@ symbol hides real destination",
            Severity.CRITICAL,
            0.95,
            parsed["decoded"]
        ))

    # 3️⃣ URL shortener
    for s in SHORTENERS:
        if s in parsed["hostname"]:
            signals.append(Signal(
                "URL_SHORTENER",
                "Shortened URL hides destination",
                Severity.HIGH,
                0.85,
                s
            ))

    # 4️⃣ Excessive subdomains
    if parsed["subdomain_count"] >= 3:
        signals.append(Signal(
            "DEEP_SUBDOMAIN",
            "Excessive subdomains detected",
            Severity.MEDIUM,
            0.75,
            parsed["hostname"]
        ))

    # 5️⃣ Suspicious keywords in domain
    for word in SUSPICIOUS_WORDS:
        if word in parsed["hostname"].lower():
            signals.append(Signal(
                "SUSPICIOUS_DOMAIN_KEYWORD",
                f"Suspicious keyword '{word}' found in domain",
                Severity.MEDIUM,
                0.6,
                word
            ))

    # 6️⃣ Brand impersonation (brand not root domain)
    for brand in BRANDS:
        if brand in parsed["hostname"].lower() and not parsed["hostname"].endswith(f"{brand}.com"):
            signals.append(Signal(
                "BRAND_IMPERSONATION",
                f"Brand '{brand}' used in suspicious domain",
                Severity.CRITICAL,
                0.95,
                parsed["hostname"]
            ))

    # 7️⃣ Suspicious login paths
    if re.search(r"(login|verify|secure|update)", parsed["path"], re.I):
        signals.append(Signal(
            "LOGIN_PATH",
            "Suspicious authentication path",
            Severity.MEDIUM,
            0.7,
            parsed["path"]
        ))

    # 8️⃣ Encoded URL detection
    if "%" in parsed["raw"]:
        signals.append(Signal(
            "URL_ENCODING",
            "Encoded characters used to obfuscate URL",
            Severity.MEDIUM,
            0.7,
            parsed["raw"]
        ))

    # 9️⃣ Long URL
    if len(url) > 75:
        signals.append(Signal(
            "LONG_URL",
            "Unusually long URL (possible obfuscation)",
            Severity.MEDIUM,
            0.65,
            len(url)
        ))

    return signals
