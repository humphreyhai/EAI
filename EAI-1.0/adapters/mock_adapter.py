
"""
EAI-1.0
Mock Model Adapter

用于模拟语言模型响应，方便测试。
"""

from adapters.base import BaseModelAdapter


class MockAdapter(BaseModelAdapter):

    def generate(self, prompt: str) -> str:

        if not isinstance(prompt, str):
            raise TypeError("prompt 必须是字符串")

        if not prompt.strip():
            raise ValueError("prompt 不能为空")

        text = prompt.lower()

        if any(word in text for word in ["happy", "开心", "高兴"]):
            return "Mock response: positive context detected."

        if any(word in text for word in ["sad", "难过", "伤心"]):
            return "Mock response: negative context detected."

        if any(word in text for word in ["angry", "生气", "愤怒"]):
            return "Mock response: negative context detected."

        return "Mock response: no specific context detected."
