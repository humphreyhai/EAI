
import pytest

from emotion.detector import EmotionDetector


@pytest.fixture
def detector():
    return EmotionDetector()


@pytest.mark.parametrize(
    ("text", "expected"),
    [
        # 普通陈述，不应该被识别为情绪
        ("今天要去图书馆", "unknown"),
        ("The book is on the table", "unknown"),

        # 没有明确情绪表达
        ("今天是星期一", "unknown"),
        ("I have a new computer", "unknown"),

        # 明确的积极表达
        ("今天真的很开心", "positive"),
        ("I am excited", "positive"),
        ("I am happy", "positive"),

        # 明确的消极表达
        ("我现在很失望", "negative"),
        ("I feel disappointed", "negative"),
        ("I am not happy", "negative"),

        # 否定表达
        ("我并不开心", "negative"),
        ("I am not sad", "unknown"),
        ("The word happiness appears", "unknown"),

        # 多种情绪同时出现
        ("我很开心，但也有点难过", "mixed"),
        ("I feel happy and sad", "mixed"),
    ]
)
def test_emotion_edge_cases(detector, text, expected):
    result = detector.analyze(text)

    assert result["emotion"] == expected
