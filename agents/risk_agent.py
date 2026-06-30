def analyze_risk(message):

    text = message.lower()

    score = 0
    reasons = []

    if "night" in text or "10 pm" in text or "11 pm" in text or "12 am" in text:
        score += 30
        reasons.append("Night Travel")

    if "alone" in text:
        score += 25
        reasons.append("Traveling Alone")

    if "railway" in text or "station" in text:
        score += 15
        reasons.append("Railway Station")

    if "walk" in text or "walking" in text:
        score += 15
        reasons.append("Walking")

    if "rain" in text:
        score += 15
        reasons.append("Bad Weather")

    if score >= 70:
        level = "🔴 HIGH"

    elif score >= 40:
        level = "🟠 MEDIUM"

    else:
        level = "🟢 LOW"

    return {
        "score": score,
        "level": level,
        "reasons": reasons
    }