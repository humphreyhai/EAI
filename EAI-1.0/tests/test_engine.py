
import pytest
import adapters.factory as factory

from core.engine import EAIEngine
from core.state_manager import StateManager
from storage.database import Database


@pytest.fixture
def engine(tmp_path):
    database = Database(tmp_path / "test_engine.db")
    manager = StateManager(database=database)

    return EAIEngine(state_manager=manager)


def test_engine_processes_positive_text(engine):
    result = engine.process_text("I am happy and excited")

    assert result["emotion"] == "positive"
    assert result["updated"] is True
    assert "state" in result


def test_engine_processes_negative_text(engine):
    result = engine.process_text("I feel sad and worried")

    assert result["emotion"] == "negative"
    assert result["updated"] is True


def test_engine_rejects_empty_text(engine):
    with pytest.raises(ValueError):
        engine.process_text("")


def test_engine_rejects_non_string_input(engine):
    with pytest.raises(TypeError):
        engine.process_text(123)


def test_engine_does_not_return_input_text(engine):
    text = "I am happy and excited"

    result = engine.process_text(text)

    assert text not in result.values()
    assert "text" not in result


def test_engine_keeps_uncertain_state_unchanged(engine):
    before = engine.state_manager.get_state()

    result = engine.process_text("The weather is cloudy")

    after = engine.state_manager.get_state()

    assert result["updated"] is False
    assert before == after


def test_engine_keeps_mixed_emotion_state_unchanged(engine):
    before = engine.state_manager.get_state()

    result = engine.process_text("I am happy but also sad")

    after = engine.state_manager.get_state()

    assert result["emotion"] == "mixed"
    assert result["updated"] is False
    assert before == after


def test_engine_keeps_unknown_emotion_state_unchanged(engine):
    before = engine.state_manager.get_state()

    result = engine.process_text("The table is near the window")

    after = engine.state_manager.get_state()

    assert result["emotion"] == "unknown"
    assert result["updated"] is False
    assert before == after


def test_engine_keeps_low_confidence_state_unchanged(engine):
    from core.emotion_mapper import EmotionMapper

    class LowConfidenceDetector:
        def analyze(self, text):
            return {
                "emotion": "positive",
                "confidence": 0.1,
                "uncertain": False
            }

    test_engine = EAIEngine(
        detector=LowConfidenceDetector(),
        mapper=EmotionMapper(),
        state_manager=engine.state_manager
    )

    before = test_engine.state_manager.get_state()

    result = test_engine.process_text("Test input")

    after = test_engine.state_manager.get_state()

    assert result["emotion"] == "positive"
    assert result["updated"] is False
    assert result["reason"] == "low_confidence"
    assert before == after


def test_engine_accepts_model_adapter(engine):

    class DemoAdapter:
        def generate(self, prompt):
            return "Demo response"

    adapter = DemoAdapter()

    test_engine = EAIEngine(
        state_manager=engine.state_manager,
        model_adapter=adapter
    )

    assert test_engine.model_adapter is adapter

def test_engine_uses_factory_when_adapter_not_provided(
    engine,
    monkeypatch
):
    from adapters.mock_adapter import MockAdapter

    monkeypatch.setattr(
        factory.settings,
        "MODEL_PROVIDER",
        "mock"
    )

    test_engine = EAIEngine(
        state_manager=engine.state_manager
    )

    assert isinstance(test_engine.model_adapter, MockAdapter)


def test_engine_loads_mock_adapter(monkeypatch):
    from adapters.mock_adapter import MockAdapter
    import adapters.factory as adapter_factory

    monkeypatch.setattr(
        factory.settings,
        "MODEL_PROVIDER",
        "mock"
    )

    test_engine = EAIEngine()

    assert isinstance(test_engine.model_adapter, MockAdapter)

def test_engine_rejects_non_boolean_should_update(engine):
    class InvalidMapper:
        def map_emotion(self, emotion_result):
            return {
                "should_update": "false",
                "targets": {},
                "reason": "test"
            }

    test_engine = EAIEngine(
        mapper=InvalidMapper(),
        state_manager=engine.state_manager
    )

    with pytest.raises(TypeError, match="should_update 必须是布尔值"):
        test_engine.process_text("I am happy")