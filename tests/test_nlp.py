from app.nlp import analyze_message


def test_billing_message():
    result = analyze_message(
        "I've been charged twice for my subscription and nobody has responded."
    )
    assert result["intent"] == "billing_issue"
    assert result["urgency"] == "high"
    assert result["recommended_team"] == "Billing Support"


def test_technical_message():
    result = analyze_message(
        "I cannot login to my account and the app is not working."
    )
    assert result["intent"] == "technical_issue"
    assert result["recommended_team"] == "Technical Support"


def test_general_message():
    result = analyze_message(
        "Can you tell me how to update my profile?"
    )
    assert result["intent"] == "general_support"