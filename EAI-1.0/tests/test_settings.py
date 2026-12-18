
from config.settings import (
    DEFAULT_STATE_VALUE,
    STATE_NAMES,
    STATE_UPDATE_ALPHA,
    MAX_STATE_CHANGE,
    MIN_STATE_VALUE,
    MAX_STATE_VALUE,
    MIN_EMOTION_CONFIDENCE,
    ENABLE_MONTHLY_RESET,
)


def test_state_names():
    assert set(STATE_NAMES) == {
        "positivity",
        "activity",
        "input_confidence",
        "uncertainty",
        "engagement",
    }

    assert len(STATE_NAMES) == 5


def test_default_state_value():
    assert DEFAULT_STATE_VALUE == 0.5


def test_state_update_alpha():
    assert STATE_UPDATE_ALPHA == 0.25


def test_max_state_change():
    assert MAX_STATE_CHANGE == 0.1


def test_state_value_range():
    assert MIN_STATE_VALUE == 0.0
    assert MAX_STATE_VALUE == 1.0


def test_min_emotion_confidence():
    assert MIN_EMOTION_CONFIDENCE == 0.70


def test_monthly_reset_enabled():
    assert ENABLE_MONTHLY_RESET is True
