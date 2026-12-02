SOCIAL_MEDIA = ["linkedin", "facebook", "instagram", "x", "tiktok", "youtube"]

NOISE_WORDS = ["obituary", "passed away", "stats"]

def score_result(item, name, city, employer, result_type):
    text = f"{item.get('title') or ''} {item.get('snippet') or ''}".lower()
    score = 0.0

    if result_type in SOCIAL_MEDIA :
        score += 0.2
    elif result_type == "directory":
        score += 0.15

    if name.lower() in text:
        score += 0.3
    elif all(part in text for part in name.lower().split()):
        score += 0.2

    if city.lower() in text:
        score += 0.25

    if employer and employer.lower() in text:
        score += 0.25

    if any(word in text for word in NOISE_WORDS):
        score -= 0.3

    return round(max(0.0, min(score, 1.0)), 2)