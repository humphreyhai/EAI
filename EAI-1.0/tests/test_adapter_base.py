
import pytest

from adapters.base import BaseModelAdapter


def test_base_adapter_cannot_be_instantiated():
    with pytest.raises(TypeError):
        BaseModelAdapter()


def test_adapter_subclass_must_implement_generate():

    class IncompleteAdapter(BaseModelAdapter):
        pass

    with pytest.raises(TypeError):
        IncompleteAdapter()


def test_adapter_subclass_can_implement_generate():

    class DemoAdapter(BaseModelAdapter):
        def generate(self, prompt: str) -> str:
            return "Demo response"

    adapter = DemoAdapter()

    assert adapter.generate("Hello") == "Demo response"
