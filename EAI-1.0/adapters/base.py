
"""
EAI-1.0
Model Adapter Base

定义统一的语言模型适配器接口。
不同模型供应商应实现相同的方法。
"""

from abc import ABC, abstractmethod


class BaseModelAdapter(ABC):
    """
    语言模型适配器基础接口。
    """

    @abstractmethod
    def generate(self, prompt: str) -> str:
        """
        根据输入生成文本。

        Args:
            prompt: 非空字符串形式的输入提示。

        Returns:
            模型生成的非空字符串。

        Raises:
            TypeError: 输入类型不正确。
            ValueError: 输入为空。
            RuntimeError: 模型调用失败。
        """
        raise NotImplementedError
