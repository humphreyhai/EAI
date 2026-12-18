
import pytest

from core.emotion_mapper import EmotionMapper


@pytest.fixture
def mapper():
    return EmotionMapper()


def test_positive_mapping(mapper):
    result = mapper.map_emotion({
        "emotion": "positive",
        "confidence": 0.85,
        "uncertain": False
    })

    assert result["should_update"] is True
    assert result["targets"]["positivity"] == 0.7


def test_negative_mapping(mapper):
    result = mapper.map_emotion({
        "emotion": "negative",
        "confidence": 0.90,
        "uncertain": False
    })

    assert result["should_update"] is True
    assert result["targets"]["positivity"] == 0.3


def test_low_confidence_rejected(mapper):
    result = mapper.map_emotion({
        "emotion": "positive",
        "confidence": 0.50,
        "uncertain": False
    })

    assert result["should_update"] is False
    assert result["reason"] == "low_confidence"


def test_uncertain_rejected(mapper):
    result = mapper.map_emotion({
        "emotion": "unknown",
        "confidence": 0.0,
        "uncertain": True
    })

    assert result["should_update"] is False


def test_neutral_mapping(mapper):
    result = mapper.map_emotion({
        "emotion": "neutral",
        "confidence": 0.85,
        "uncertain": False
    })

    assert result["should_update"] is True
    assert result["targets"]["positivity"] == 0.5


def test_invalid_confidence(mapper):
    with pytest.raises(ValueError):
        mapper.map_emotion({
            "emotion": "positive",
            "confidence": 1.5,
            "uncertain": False
        })

def test_mixed_emotion_does_not_update(mapper):
    result = mapper.map_emotion({
        "emotion": "mixed",
        "confidence": 0.6,
        "uncertain": True
    })

    assert result["should_update"] is False
    assert result["targets"] == {}
    assert result["reason"] == "mixed_emotion"


def test_unknown_emotion_does_not_update(mapper):
    result = mapper.map_emotion({
        "emotion": "unknown",
        "confidence": 0.0,
        "uncertain": True
    })

    assert result["should_update"] is False
    assert result["targets"] == {}
    assert result["reason"] == "unknown_emotion"
