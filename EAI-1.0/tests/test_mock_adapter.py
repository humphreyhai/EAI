
import pytest

from adapters.mock_adapter import MockAdapter


@pytest.fixture
def adapter():
    return MockAdapter()


def test_mock_adapter_positive_response(adapter):
    result = adapter.generate("I am happy")

    assert "positive" in result


def test_mock_adapter_negative_response(adapter):
    result = adapter.generate("I feel sad")

    assert "negative" in result


def test_mock_adapter_unknown_response(adapter):
    result = adapter.generate("The sky is blue")

    assert "no specific context" in result


def test_mock_adapter_rejects_empty_prompt(adapter):
    with pytest.raises(ValueError):
        adapter.generate("")


def test_mock_adapter_rejects_non_string_prompt(adapter):
    with pytest.raises(TypeError):
        adapter.generate(123)
