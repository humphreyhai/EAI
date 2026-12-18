
import pytest

import adapters.factory as factory
from adapters.mock_adapter import MockAdapter


def test_none_provider_returns_none(monkeypatch):
    monkeypatch.setattr(
        factory,
        "MODEL_PROVIDER",
        "none"
    )

    adapter = factory.create_adapter()

    assert adapter is None


def test_unsupported_provider_raises_error(monkeypatch):
    monkeypatch.setattr(
        factory,
        "MODEL_PROVIDER",
        "unsupported"
    )

    with pytest.raises(ValueError):
        factory.create_adapter()


def test_mock_provider_returns_mock_adapter(monkeypatch):
    monkeypatch.setattr(
        factory,
        "MODEL_PROVIDER",
        "mock"
    )

    adapter = factory.create_adapter()

    assert isinstance(adapter, MockAdapter)
