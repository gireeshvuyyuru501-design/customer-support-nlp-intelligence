from transformers import pipeline

# Loads a pretrained sentiment model from Hugging Face.
sentiment_analyzer = pipeline(
    "sentiment-analysis",
    model="distilbert-base-uncased-finetuned-sst-2-english"
)


def detect_intent(text: str) -> str:
    text = text.lower()

    billing_words = [
        "charged",
        "charge",
        "payment",
        "billing",
        "subscription",
        "refund",
        "invoice",
    ]

    technical_words = [
        "error",
        "login",
        "password",
        "broken",
        "not working",
        "issue",
    ]

    if any(word in text for word in billing_words):
        return "billing_issue"

    if any(word in text for word in technical_words):
        return "technical_issue"

    return "general_support"


def detect_urgency(text: str) -> str:
    text = text.lower()

    high_urgency_words = [
        "twice",
        "urgent",
        "immediately",
        "nobody responded",
        "no response",
        "fraud",
        "blocked",
    ]

    if any(word in text for word in high_urgency_words):
        return "high"

    return "normal"


def extract_keywords(text: str) -> list[str]:
    text_lower = text.lower()

    keywords = []

    patterns = {
        "charged twice": "charged twice",
        "subscription": "subscription",
        "nobody has responded": "nobody responded",
        "refund": "refund",
        "payment": "payment",
    }

    for phrase, output in patterns.items():
        if phrase in text_lower:
            keywords.append(output)

    return keywords


def recommend_team(intent: str) -> str:
    mapping = {
        "billing_issue": "Billing Support",
        "technical_issue": "Technical Support",
        "general_support": "Customer Support",
    }

    return mapping.get(intent, "Customer Support")


def analyze_message(text: str) -> dict:
    sentiment_result = sentiment_analyzer(text)[0]

    sentiment = sentiment_result["label"].lower()
    intent = detect_intent(text)
    urgency = detect_urgency(text)
    keywords = extract_keywords(text)
    team = recommend_team(intent)

    return {
        "sentiment": sentiment,
        "intent": intent,
        "urgency": urgency,
        "keywords": keywords,
        "recommended_team": team,
    }