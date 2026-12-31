
"""
EAI-1.0
Adapter Factory

根据配置创建对应的模型适配器。
"""

import config.settings as settings


def create_adapter():

    provider = settings.MODEL_PROVIDER

    if not isinstance(provider, str):
        raise TypeError("MODEL_PROVIDER 必须是字符串")

    provider = provider.lower().strip()

    if provider == "none":
        return None

    if provider == "mock":
        from adapters.mock_adapter import MockAdapter
        return MockAdapter()

    raise ValueError(
        f"暂不支持的模型供应商：{provider}"
    )
