def calculate_risk_score(delay_probability, cost_probability):

    risk_score = (
        delay_probability * 0.6 +
        cost_probability * 0.4
    )

    return round(risk_score, 2)


def classify_risk(score):

    if score <= 30:
        return "Low"

    elif score <= 60:
        return "Medium"

    elif score <= 80:
        return "High"

    return "Critical"