def get_safety_tips(message):

    text = message.lower()

    tips = []

    tips.append("Share live location with family.")
    tips.append("Keep phone fully charged.")

    if "walk" in text:
        tips.append("Avoid walking alone.")
        tips.append("Use crowded roads.")

    if "cab" in text or "uber" in text or "ola" in text:
        tips.append("Verify cab number.")
        tips.append("Sit in back seat.")

    if "railway" in text:
        tips.append("Stay near security staff.")
        tips.append("Avoid empty platforms.")

    if "night" in text or "11 pm" in text:
        tips.append("Avoid isolated roads.")
        tips.append("Do not use headphones.")

    return tips