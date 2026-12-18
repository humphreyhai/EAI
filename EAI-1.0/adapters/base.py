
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
            prompt: 输入提示文本

        Returns:
            模型生成的文本
        """
        raise NotImplementedError
