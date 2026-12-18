
"""
EAI-1.0
Adapter Factory

根据配置创建对应的模型适配器。
"""

from config.settings import MODEL_PROVIDER


def create_adapter():

    provider = MODEL_PROVIDER.lower().strip()

    if provider == "none":
        return None

    if provider == "mock":
        from adapters.mock_adapter import MockAdapter
        return MockAdapter()

    raise ValueError(
        f"暂不支持的模型供应商：{provider}"
    )
