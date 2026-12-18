
import pytest

from emotion.detector import EmotionDetector


@pytest.fixture
def detector():
    return EmotionDetector()


def test_chinese_positive(detector):
    result = detector.analyze("我今天很开心")

    assert result["emotion"] == "positive"
    assert result["uncertain"] is False


def test_chinese_negative(detector):
    result = detector.analyze("我感觉很难过")

    assert result["emotion"] == "negative"


def test_chinese_negation(detector):
    result = detector.analyze("我一点也不开心")

    assert result["emotion"] == "negative"


def test_chinese_negation_like(detector):
    result = detector.analyze("我不太喜欢这样")

    assert result["emotion"] == "negative"


def test_chinese_mixed_emotions(detector):
    result = detector.analyze("我很开心，但也有点难过")

    assert result["emotion"] == "mixed"
    assert result["uncertain"] is True


def test_chinese_unknown(detector):
    result = detector.analyze("今天要去图书馆")

    assert result["emotion"] == "unknown"
    assert result["confidence"] == 0.0


def test_english_positive(detector):
    result = detector.analyze("I am very happy")

    assert result["emotion"] == "positive"


def test_english_negative(detector):
    result = detector.analyze("I feel sad")

    assert result["emotion"] == "negative"


def test_english_negation(detector):
    result = detector.analyze("I am not happy")

    assert result["emotion"] == "negative"


def test_english_unknown(detector):
    result = detector.analyze("The book is on the table")

    assert result["emotion"] == "unknown"
    assert result["uncertain"] is True
