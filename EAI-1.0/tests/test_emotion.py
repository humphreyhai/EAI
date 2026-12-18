
import pytest

from emotion.detector import EmotionDetector


@pytest.fixture
def detector():
    return EmotionDetector()


def test_positive_emotion(detector):
    result = detector.analyze("今天真开心，太好了")

    assert result["emotion"] == "positive"
    assert result["confidence"] > 0.5
    assert result["uncertain"] is False


def test_negative_emotion(detector):
    result = detector.analyze("今天很失望，心情很糟糕")

    assert result["emotion"] == "negative"
    assert result["confidence"] > 0.5


def test_unknown_emotion(detector):
    result = detector.analyze("今天天气晴朗")

    assert result["emotion"] == "unknown"
    assert result["uncertain"] is True


def test_empty_text(detector):
    result = detector.analyze("   ")

    assert result["emotion"] == "unknown"
    assert result["confidence"] == 0.0


def test_invalid_input(detector):
    with pytest.raises(TypeError):
        detector.analyze(123)


def test_neutral_result(detector):
    result = detector.analyze("今天开心，但也有些失望")

    assert result["emotion"] == "mixed"
    assert result["uncertain"] is True
