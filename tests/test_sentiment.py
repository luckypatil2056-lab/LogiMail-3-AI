from app.services.sentiment import SentimentAnalyzer


def test_urgent_sentiment():
    assert SentimentAnalyzer.analyze("Please release this urgently before 4 PM today") == "Urgent"


def test_angry_sentiment():
    assert SentimentAnalyzer.analyze("This is completely unacceptable and I am furious") == "Angry"
