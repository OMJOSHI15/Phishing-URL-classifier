import math
import re
from urllib.parse import urlparse

KEYWORDS = ("login", "verify", "secure", "account", "update", "bank", "signin", "confirm", "password", "paypal", "wallet")
FEATURE_NAMES = [
    "url_len", "host_len", "path_len", "dots", "hyphens", "digits", "digit_ratio", "at_sign",
    "ip_host", "https", "subdomains", "keywords", "entropy", "special_chars", "double_slash_path",
]


def entropy(s):
    if not s:
        return 0.0
    return -sum((s.count(c) / len(s)) * math.log2(s.count(c) / len(s)) for c in set(s))


def extract(url):
    u = url if "://" in url else "http://" + url
    p = urlparse(u)
    host = p.hostname or ""
    low = url.lower()
    digits = sum(c.isdigit() for c in url)
    return [
        len(url), len(host), len(p.path), url.count("."), url.count("-"), digits,
        digits / max(len(url), 1), int("@" in url),
        int(bool(re.fullmatch(r"\d{1,3}(\.\d{1,3}){3}", host))), int(p.scheme == "https"),
        max(host.count(".") - 1, 0), sum(k in low for k in KEYWORDS), entropy(url),
        sum(not c.isalnum() and c not in "./:-" for c in url), int("//" in p.path),
    ]
