"""Small cloud-support triage helper.

The functions are deliberately network-light and unit-testable: support work
starts by classifying the symptom correctly before escalating.
"""
from __future__ import annotations


def classify_http_status(status: int) -> str:
    if 200 <= status < 300:
        return "healthy"
    if status in (301, 302, 307, 308):
        return "redirect-check-location-header"
    if status in (401, 403):
        return "auth-or-permission"
    if status == 404:
        return "routing-or-missing-resource"
    if status == 429:
        return "rate-limit"
    if 500 <= status < 600:
        return "server-or-dependency-failure"
    return "unexpected-status"


def latency_band(ms: float) -> str:
    if ms < 0:
        raise ValueError("latency cannot be negative")
    if ms < 300:
        return "normal"
    if ms < 1000:
        return "watch"
    if ms < 3000:
        return "slow"
    return "incident-candidate"


def first_checks(symptom: str) -> list[str]:
    symptom = symptom.lower().strip()
    checks = {
        "dns": ["resolve the hostname", "check TTL and recent DNS changes", "compare public resolver vs expected record"],
        "tls": ["check certificate expiry", "verify hostname matches certificate", "confirm HTTPS listener and redirect rules"],
        "database": ["check DB health/status", "verify security group source", "confirm app secret/env value name", "look for connection saturation"],
        "5xx": ["check target health", "read app logs for the first error", "confirm recent deploy/config change", "check downstream dependency health"],
        "latency": ["measure DNS, TLS, TTFB and total time separately", "check CPU/memory saturation", "look for slow queries or downstream timeouts"],
    }
    return checks.get(symptom, ["confirm user impact and scope", "capture exact error and timestamp", "check recent changes"])
