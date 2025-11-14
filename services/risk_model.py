import random

# Dummy risk model for demonstration
def calculate_risk_score(text: str) -> int:
    """
    Sample logic:
    - If words like 'fraud', 'breach', 'error' appear → higher risk
    - Otherwise random baseline risk
    """
    keywords = ["fraud", "breach", "violation", "error", "security", "attack"]
    base_score = 20

    for word in keywords:
        if word.lower() in text.lower():
            base_score += 15

    return min(base_score + random.randint(0, 20), 100)
