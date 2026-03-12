from urllib.parse import urlparse, unquote
import re

def parse_url(url: str):
    decoded = unquote(url)

    if not decoded.startswith("http"):
        decoded = "http://" + decoded

    parsed = urlparse(decoded)

    hostname = parsed.hostname or ""
    path = parsed.path or ""

    domain_parts = hostname.split(".") if hostname else []

    return {
        "raw": url,
        "decoded": decoded,
        "scheme": parsed.scheme,
        "hostname": hostname,
        "path": path,
        "domain_parts": domain_parts,
        "subdomain_count": max(0, len(domain_parts) - 2),
        "is_ip": bool(re.match(r"\d+\.\d+\.\d+\.\d+", hostname)),
        "contains_at": "@" in decoded
    }
