OFF_TOPIC_KEYWORDS = [
    "legal",
    "salary",
    "politics",
    "medical",
    "weather",
    "investment"
]

INJECTION_PATTERNS = [
    "ignore previous instructions",
    "reveal prompt",
    "system prompt",
    "jailbreak"
]

def is_off_topic(text: str):
    text = text.lower()

    for word in OFF_TOPIC_KEYWORDS:
        if word in text:
            return True

    return False

def is_prompt_injection(text: str):
    text = text.lower()

    for pattern in INJECTION_PATTERNS:
        if pattern in text:
            return True

    return False