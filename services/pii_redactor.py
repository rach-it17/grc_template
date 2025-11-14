import re

# Basic PII redaction patterns
PII_PATTERNS = [
    (r"\b[\w\.-]+@[\w\.-]+\.\w{2,4}\b", "[EMAIL_REDACTED]"),
    (r"\b\d{10}\b", "[PHONE_REDACTED]"),
    (r"\b\d{16}\b", "[CREDIT_CARD_REDACTED]"),
]

def redact_pii(text: str) -> str:
    for pattern, replacement in PII_PATTERNS:
        text = re.sub(pattern, replacement, text)
    return text
